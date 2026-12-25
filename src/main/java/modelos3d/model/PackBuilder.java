package modelos3d.model;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.UncheckedIOException;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.HexFormat;
import java.util.Map;
import java.util.TreeMap;
import java.util.zip.CRC32;
import java.util.zip.ZipEntry;
import java.util.zip.ZipOutputStream;
import modelos3d.model.BbModel.Bone;
import modelos3d.model.BbModel.Cube;
import modelos3d.model.BbModel.Face;
import modelos3d.model.BbModel.Texture;

/** Convierte los modelos en un resource pack: un item por hueso. El mismo contenido da siempre el mismo SHA-1. */
public final class PackBuilder {

    public static final String NAMESPACE = "modelos3d";
    /** Formato de resource pack de Minecraft 1.21.4. */
    private static final int PACK_FORMAT = 46;
    /** Un modelo de item llega de -16 a 32, es decir, 24 unidades desde el centro (8, 8, 8). */
    private static final float LIMIT = 24;

    private final Map<String, byte[]> files = new TreeMap<>();

    public PackBuilder(String description) {
        JsonObject pack = new JsonObject();
        pack.addProperty("pack_format", PACK_FORMAT);
        pack.addProperty("description", description);
        JsonObject root = new JsonObject();
        root.add("pack", pack);
        put("pack.mcmeta", root);
    }

    /** Clave del item que muestra un hueso, sin el namespace. */
    public static String itemKey(BbModel model, Bone bone) {
        return model.id() + "/" + bone.name();
    }

    /** Cuánto hay que encoger el hueso para que quepa en un modelo de item; la display lo vuelve a agrandar. */
    public static float fit(Bone bone) {
        float max = 0;
        for (Cube c : bone.cubes()) {
            for (int i = 0; i < 3; i++) {
                max = Math.max(max, Math.abs(c.from()[i] - bone.pivot()[i]));
                max = Math.max(max, Math.abs(c.to()[i] - bone.pivot()[i]));
            }
        }
        return Math.max(1, max / LIMIT);
    }

    public PackBuilder add(BbModel model) {
        String base = "assets/" + NAMESPACE + "/";
        for (int i = 0; i < model.textures().size(); i++) {
            files.put(base + "textures/item/" + model.id() + "_" + i + ".png", model.textures().get(i).png());
        }
        for (Bone bone : model.bones()) {
            if (bone.cubes().isEmpty()) {
                continue;
            }
            String key = itemKey(model, bone);
            put(base + "models/item/" + key + ".json", boneModel(model, bone));
            JsonObject tint = new JsonObject();
            tint.addProperty("type", "minecraft:custom_model_data");
            tint.addProperty("index", 0);
            tint.addProperty("default", 0xFFFFFF);
            JsonArray tints = new JsonArray();
            tints.add(tint);
            JsonObject item = new JsonObject();
            item.addProperty("type", "minecraft:model");
            item.addProperty("model", NAMESPACE + ":item/" + key);
            item.add("tints", tints);
            JsonObject definition = new JsonObject();
            definition.add("model", item);
            put(base + "items/" + key + ".json", definition);
        }
        return this;
    }

    private static JsonObject boneModel(BbModel model, Bone bone) {
        float fit = fit(bone);
        JsonObject textures = new JsonObject();
        for (int i = 0; i < model.textures().size(); i++) {
            textures.addProperty(String.valueOf(i), NAMESPACE + ":item/" + model.id() + "_" + i);
        }
        textures.addProperty("particle", NAMESPACE + ":item/" + model.id() + "_0");
        JsonArray elements = new JsonArray();
        for (Cube cube : bone.cubes()) {
            JsonObject e = new JsonObject();
            e.add("from", point(cube.from(), bone.pivot(), fit));
            e.add("to", point(cube.to(), bone.pivot(), fit));
            if (cube.axis() != 0) {
                JsonObject r = new JsonObject();
                r.add("origin", point(cube.origin(), bone.pivot(), fit));
                r.addProperty("axis", String.valueOf(cube.axis()));
                r.addProperty("angle", Math.round(cube.angle() / 22.5f) * 22.5f);
                e.add("rotation", r);
            }
            if (cube.light() > 0) {
                e.addProperty("light_emission", cube.light());
            }
            JsonObject faces = new JsonObject();
            for (Map.Entry<String, Face> entry : cube.faces().entrySet()) {
                Face face = entry.getValue();
                Texture t = model.textures().get(face.texture());
                JsonArray uv = new JsonArray();
                uv.add(round(face.uv()[0] * 16 / t.uvWidth()));
                uv.add(round(face.uv()[1] * 16 / t.uvHeight()));
                uv.add(round(face.uv()[2] * 16 / t.uvWidth()));
                uv.add(round(face.uv()[3] * 16 / t.uvHeight()));
                JsonObject f = new JsonObject();
                f.add("uv", uv);
                f.addProperty("texture", "#" + face.texture());
                f.addProperty("tintindex", 0);
                if (face.rotation() != 0) {
                    f.addProperty("rotation", face.rotation());
                }
                faces.add(entry.getKey(), f);
            }
            e.add("faces", faces);
            elements.add(e);
        }
        JsonObject out = new JsonObject();
        out.add("textures", textures);
        out.add("elements", elements);
        return out;
    }

    private static JsonArray point(float[] v, float[] pivot, float fit) {
        JsonArray a = new JsonArray();
        for (int i = 0; i < 3; i++) {
            a.add(Math.clamp(round((v[i] - pivot[i]) / fit + 8), -16, 32));
        }
        return a;
    }

    private static double round(float v) {
        return Math.round(v * 10000d) / 10000d;
    }

    private void put(String path, JsonObject json) {
        files.put(path, json.toString().getBytes(StandardCharsets.UTF_8));
    }

    public Pack build() {
        ByteArrayOutputStream bytes = new ByteArrayOutputStream();
        try (ZipOutputStream zip = new ZipOutputStream(bytes)) {
            for (Map.Entry<String, byte[]> file : files.entrySet()) {
                ZipEntry entry = new ZipEntry(file.getKey());
                entry.setTimeLocal(java.time.LocalDateTime.of(2000, 1, 1, 0, 0));
                if (file.getKey().endsWith(".png")) {
                    CRC32 crc = new CRC32();
                    crc.update(file.getValue());
                    entry.setMethod(ZipEntry.STORED);
                    entry.setSize(file.getValue().length);
                    entry.setCrc(crc.getValue());
                }
                zip.putNextEntry(entry);
                zip.write(file.getValue());
                zip.closeEntry();
            }
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
        byte[] data = bytes.toByteArray();
        try {
            return new Pack(data, HexFormat.of().formatHex(MessageDigest.getInstance("SHA-1").digest(data)));
        } catch (NoSuchAlgorithmException e) {
            throw new IllegalStateException(e);
        }
    }

    public record Pack(byte[] data, String sha1) { }
}
