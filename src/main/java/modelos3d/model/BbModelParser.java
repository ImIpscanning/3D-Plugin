package modelos3d.model;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParseException;
import com.google.gson.JsonParser;
import java.io.Reader;
import java.util.ArrayList;
import java.util.Base64;
import java.util.Comparator;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import modelos3d.model.BbModel.Animation;
import modelos3d.model.BbModel.Bone;
import modelos3d.model.BbModel.Channel;
import modelos3d.model.BbModel.Cube;
import modelos3d.model.BbModel.Face;
import modelos3d.model.BbModel.Interpolation;
import modelos3d.model.BbModel.Key;
import modelos3d.model.BbModel.Texture;

/** Lee archivos .bbmodel de Blockbench 4 (formatos con huesos y texturas embebidas). */
public final class BbModelParser {

    private static final String PNG_PREFIX = "data:image/png;base64,";
    private static final float EPS = 1e-3f;

    private final String id;
    private final Map<String, JsonObject> elements = new HashMap<>();
    private final Map<String, Integer> boneByUuid = new HashMap<>();
    private final List<Bone> bones = new ArrayList<>();

    private BbModelParser(String id) {
        this.id = id;
    }

    /** @throws JsonParseException si el archivo no es un modelo que se pueda usar; el mensaje dice por qué. */
    public static BbModel parse(String id, Reader reader) {
        JsonObject root = JsonParser.parseReader(reader).getAsJsonObject();
        return new BbModelParser(id).read(root);
    }

    private BbModel read(JsonObject root) {
        String version = root.has("meta") ? string(root.getAsJsonObject("meta"), "format_version", "4") : "4";
        if (!version.startsWith("4")) {
            throw error("formato .bbmodel " + version + " no soportado: guárdalo con Blockbench 4");
        }
        List<Texture> textures = readTextures(root);
        if (textures.isEmpty()) {
            throw error("no tiene texturas");
        }
        for (JsonElement e : array(root, "elements")) {
            JsonObject o = e.getAsJsonObject();
            elements.put(o.get("uuid").getAsString(), o);
        }
        List<Cube> loose = new ArrayList<>();
        for (JsonElement e : array(root, "outliner")) {
            if (e.isJsonObject()) {
                readGroup(e.getAsJsonObject(), -1);
            } else {
                loose.add(null);
            }
        }
        if (!loose.isEmpty()) {
            throw error("hay " + loose.size() + " cubos sueltos: mételos dentro de un grupo (hueso)");
        }
        if (bones.isEmpty()) {
            throw error("no tiene grupos (huesos)");
        }
        Map<String, Animation> animations = new LinkedHashMap<>();
        for (JsonElement e : array(root, "animations")) {
            Animation a = readAnimation(e.getAsJsonObject());
            animations.put(a.name(), a);
        }
        return new BbModel(id, List.copyOf(bones), textures, animations);
    }

    private List<Texture> readTextures(JsonObject root) {
        JsonObject res = root.getAsJsonObject("resolution");
        float w = res.get("width").getAsFloat();
        float h = res.get("height").getAsFloat();
        List<Texture> out = new ArrayList<>();
        for (JsonElement e : array(root, "textures")) {
            JsonObject t = e.getAsJsonObject();
            String source = string(t, "source", "");
            if (!source.startsWith(PNG_PREFIX)) {
                throw error("la textura " + string(t, "name", "?") + " no está embebida en el archivo");
            }
            out.add(new Texture(Base64.getDecoder().decode(source.substring(PNG_PREFIX.length())),
                    number(t, "uv_width", w), number(t, "uv_height", h)));
        }
        return out;
    }

    private void readGroup(JsonObject group, int parent) {
        String name = string(group, "name", "hueso").toLowerCase(Locale.ROOT).replaceAll("[^a-z0-9_]", "_");
        int index = bones.size();
        List<Cube> cubes = new ArrayList<>();
        bones.add(new Bone(unique(name), parent, vector(group, "origin", 0), vector(group, "rotation", 0), cubes));
        boneByUuid.put(group.get("uuid").getAsString(), index);
        for (JsonElement child : array(group, "children")) {
            if (child.isJsonObject()) {
                readGroup(child.getAsJsonObject(), index);
                continue;
            }
            JsonObject element = elements.get(child.getAsString());
            if (element == null || !string(element, "type", "cube").equals("cube") || !bool(element, "export", true)) {
                continue;
            }
            readCube(element, index, cubes);
        }
    }

    private void readCube(JsonObject e, int bone, List<Cube> cubes) {
        float inflate = number(e, "inflate", 0);
        float[] from = vector(e, "from", 0);
        float[] to = vector(e, "to", 0);
        for (int i = 0; i < 3; i++) {
            from[i] -= inflate;
            to[i] += inflate;
        }
        float[] origin = vector(e, "origin", 0);
        float[] rotation = vector(e, "rotation", 0);
        Map<String, Face> faces = new LinkedHashMap<>();
        for (Map.Entry<String, JsonElement> f : e.getAsJsonObject("faces").entrySet()) {
            JsonObject face = f.getValue().getAsJsonObject();
            JsonElement texture = face.get("texture");
            if (texture == null || !texture.isJsonPrimitive() || !texture.getAsJsonPrimitive().isNumber()) {
                continue;
            }
            JsonArray uv = face.getAsJsonArray("uv");
            faces.put(f.getKey(), new Face(new float[] {uv.get(0).getAsFloat(), uv.get(1).getAsFloat(),
                    uv.get(2).getAsFloat(), uv.get(3).getAsFloat()}, (int) number(face, "rotation", 0), texture.getAsInt()));
        }
        if (faces.isEmpty()) {
            return;
        }
        int light = Math.clamp((int) number(e, "light_emission", 0), 0, 15);
        int axis = -1;
        boolean simple = true;
        for (int i = 0; i < 3; i++) {
            if (Math.abs(rotation[i]) > EPS) {
                simple &= axis == -1 && Math.abs(rotation[i]) <= 45 + EPS
                        && Math.abs(rotation[i] / 22.5f - Math.round(rotation[i] / 22.5f)) < EPS;
                axis = i;
            }
        }
        if (simple) {
            cubes.add(new Cube(from, to, axis < 0 ? 0 : "xyz".charAt(axis), axis < 0 ? 0 : rotation[axis], origin, light, faces));
        } else {
            // El cliente no admite ese giro en un cubo, pero sí en un hueso: el cubo se lleva el suyo.
            bones.add(new Bone(unique(bones.get(bone).name() + "_giro"), bone, origin, rotation,
                    List.of(new Cube(from, to, (char) 0, 0, origin, light, faces))));
        }
    }

    private Animation readAnimation(JsonObject o) {
        Key[][][] tracks = new Key[bones.size()][Channel.values().length][];
        JsonObject animators = o.has("animators") ? o.getAsJsonObject("animators") : new JsonObject();
        for (Map.Entry<String, JsonElement> entry : animators.entrySet()) {
            Integer bone = boneByUuid.get(entry.getKey());
            if (bone == null) {
                continue;
            }
            Map<Channel, List<Key>> keys = new HashMap<>();
            for (JsonElement k : array(entry.getValue().getAsJsonObject(), "keyframes")) {
                JsonObject kf = k.getAsJsonObject();
                Channel channel = switch (string(kf, "channel", "")) {
                    case "rotation" -> Channel.ROTATION;
                    case "position" -> Channel.POSITION;
                    case "scale" -> Channel.SCALE;
                    default -> null;
                };
                if (channel == null) {
                    continue;
                }
                JsonObject p = kf.getAsJsonArray("data_points").get(0).getAsJsonObject();
                float x = expression(p, "x");
                float y = expression(p, "y");
                float z = expression(p, "z");
                float[] v = switch (channel) {
                    case ROTATION -> new float[] {-x, -y, z};
                    case POSITION -> new float[] {-x, y, z};
                    case SCALE -> new float[] {x, y, z};
                };
                Interpolation interpolation = switch (string(kf, "interpolation", "linear")) {
                    case "step" -> Interpolation.STEP;
                    case "catmullrom" -> Interpolation.SMOOTH;
                    default -> Interpolation.LINEAR;
                };
                keys.computeIfAbsent(channel, c -> new ArrayList<>()).add(new Key(number(kf, "time", 0), v, interpolation));
            }
            keys.forEach((channel, list) -> {
                list.sort(Comparator.comparingDouble(Key::time));
                tracks[bone][channel.ordinal()] = list.toArray(Key[]::new);
            });
        }
        return new Animation(string(o, "name", "animacion"), number(o, "length", 1), string(o, "loop", "once").equals("loop"), tracks);
    }

    /** Blockbench guarda números o textos; las expresiones Molang no se admiten. */
    private float expression(JsonObject point, String axis) {
        JsonElement v = point.get(axis);
        if (v == null || v.getAsString().isBlank()) {
            return 0;
        }
        try {
            return Float.parseFloat(v.getAsString().trim());
        } catch (NumberFormatException ex) {
            throw error("un fotograma usa la expresión «" + v.getAsString() + "»; solo se admiten números");
        }
    }

    private String unique(String name) {
        String candidate = name;
        for (int i = 2; hasBone(candidate); i++) {
            candidate = name + "_" + i;
        }
        return candidate;
    }

    private boolean hasBone(String name) {
        return bones.stream().anyMatch(b -> b.name().equals(name));
    }

    private JsonParseException error(String message) {
        return new JsonParseException(id + ": " + message);
    }

    private static JsonArray array(JsonObject o, String key) {
        return o.has(key) && o.get(key).isJsonArray() ? o.getAsJsonArray(key) : new JsonArray();
    }

    private static String string(JsonObject o, String key, String def) {
        return o.has(key) && o.get(key).isJsonPrimitive() ? o.get(key).getAsString() : def;
    }

    private static float number(JsonObject o, String key, float def) {
        return o.has(key) && o.get(key).isJsonPrimitive() ? o.get(key).getAsFloat() : def;
    }

    private static boolean bool(JsonObject o, String key, boolean def) {
        return o.has(key) && o.get(key).isJsonPrimitive() ? o.get(key).getAsBoolean() : def;
    }

    private static float[] vector(JsonObject o, String key, float def) {
        if (!o.has(key) || !o.get(key).isJsonArray()) {
            return new float[] {def, def, def};
        }
        JsonArray a = o.getAsJsonArray(key);
        return new float[] {a.get(0).getAsFloat(), a.get(1).getAsFloat(), a.get(2).getAsFloat()};
    }
}
