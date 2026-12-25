package modelos3d.model;

import static org.junit.jupiter.api.Assertions.assertArrayEquals;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParseException;
import com.google.gson.JsonParser;
import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.io.StringReader;
import java.io.UncheckedIOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.stream.Stream;
import java.util.zip.ZipInputStream;
import modelos3d.model.BbModel.Channel;
import org.bukkit.configuration.file.YamlConfiguration;
import org.joml.Vector3f;
import org.junit.jupiter.api.Test;

class ModelsTest {

    private static final Path RESOURCES = Path.of("src/main/resources");
    private static final List<BbModel> ALL = loadAll();

    private static List<BbModel> loadAll() {
        try (Stream<Path> files = Files.list(RESOURCES.resolve("models"))) {
            return files.sorted().map(p -> {
                try (var r = Files.newBufferedReader(p)) {
                    return BbModelParser.parse(p.getFileName().toString().replace(".bbmodel", ""), r);
                } catch (IOException e) {
                    throw new UncheckedIOException(e);
                }
            }).toList();
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }

    private static Map<String, byte[]> unzip(byte[] data) throws IOException {
        Map<String, byte[]> out = new HashMap<>();
        try (ZipInputStream zip = new ZipInputStream(new ByteArrayInputStream(data))) {
            for (var e = zip.getNextEntry(); e != null; e = zip.getNextEntry()) {
                out.put(e.getName(), zip.readAllBytes());
            }
        }
        return out;
    }

    @Test
    void modelsMatchConfigAndHaveEveryAnimation() {
        YamlConfiguration yml = YamlConfiguration.loadConfiguration(RESOURCES.resolve("mobs.yml").toFile());
        assertEquals(270, ALL.size());
        assertEquals(yml.getKeys(false), Set.copyOf(ALL.stream().map(BbModel::id).toList()));
        for (BbModel m : ALL) {
            for (String a : List.of("idle", "walk", "attack", "special", "death")) {
                assertNotNull(m.animations().get(a), m.id() + " sin " + a);
            }
            assertTrue(m.bones().size() <= 26, m.id() + " tiene demasiados huesos");
            float hit = (float) yml.getDouble(m.id() + ".attack.hit");
            assertTrue(hit > 0 && hit < m.animations().get("attack").length(), m.id() + " golpe fuera de la animación");
            hit = (float) yml.getDouble(m.id() + ".special.hit");
            assertTrue(hit > 0 && hit < m.animations().get("special").length(), m.id() + " especial fuera de la animación");
            if (m.animations().containsKey("attack2")) {
                hit = (float) yml.getDouble(m.id() + ".attack2.hit");
                assertTrue(hit > 0 && hit < m.animations().get("attack2").length(), m.id() + " segundo golpe fuera de la animación");
            }
            String summon = yml.getString(m.id() + ".summon");
            assertTrue(summon == null || yml.contains(summon), m.id() + " invoca a " + summon);
        }
    }

    /** Un bucle que no empieza y acaba igual da un salto visible en cada vuelta. */
    @Test
    void loopsCloseAndEveryAnimationMovesSomething() {
        float[] a = new float[3];
        float[] b = new float[3];
        for (BbModel m : ALL) {
            for (BbModel.Animation an : m.animations().values()) {
                boolean moves = false;
                for (int i = 0; i < m.bones().size(); i++) {
                    for (Channel c : Channel.values()) {
                        if (!an.sample(i, c, 0, a)) {
                            continue;
                        }
                        if (an.loop()) {
                            an.sample(i, c, an.length() - 1e-4f, b);
                            for (int k = 0; k < 3; k++) {
                                float d = Math.abs(a[k] - b[k]);
                                if (c == Channel.ROTATION) {
                                    d = (float) Math.abs(Math.IEEEremainder(d, 360)); // una o varias vueltas enteras cierran igual
                                }
                                assertTrue(d < 0.6, m.id() + "/" + an.name() + "/" + m.bones().get(i).name() + " salta " + d);
                            }
                        }
                        for (float t = 0; t < an.length(); t += 0.05f) {
                            an.sample(i, c, t, b);
                            moves |= Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) + Math.abs(a[2] - b[2]) > 1;
                        }
                    }
                }
                assertTrue(moves, m.id() + "/" + an.name() + " no se mueve");
            }
        }
    }

    /** Las opcionales entran y salen del reposo: si no acaban en él, el mob da un tirón. */
    @Test
    void optionalAnimationsStartAndEndAtRest() {
        YamlConfiguration yml = YamlConfiguration.loadConfiguration(RESOURCES.resolve("mobs.yml").toFile());
        Set<String> all = Set.of("idle", "walk", "run", "attack", "attack2", "special", "idle2", "hurt", "spawn", "death");
        for (BbModel m : ALL) {
            if (Set.of("infierno", "end").contains(yml.getString(m.id() + ".faction", ""))) {
                assertEquals(all, m.animations().keySet(), m.id());
            }
            for (String name : List.of("attack2", "idle2", "hurt", "spawn")) {
                BbModel.Animation an = m.animations().get(name);
                if (an == null) {
                    continue;
                }
                assertTrue(!an.loop(), m.id() + "/" + name + " no debe repetirse");
                if (!name.equals("spawn")) {
                    assertRest(m, an, 0);
                }
                assertRest(m, an, an.length());
            }
            BbModel.Animation run = m.animations().get("run");
            assertTrue(run == null || run.loop() && yml.getDouble(m.id() + ".run-stride") > 0, m.id() + " corre mal");
        }
    }

    private static void assertRest(BbModel m, BbModel.Animation an, float time) {
        float[] v = new float[3];
        for (int i = 0; i < m.bones().size(); i++) {
            for (Channel c : Channel.values()) {
                if (!an.sample(i, c, time, v)) {
                    continue;
                }
                for (float k : v) {
                    double off = c == Channel.SCALE ? k - 1 : c == Channel.ROTATION ? Math.IEEEremainder(k, 360) : k;
                    assertEquals(0, off, 0.01, m.id() + "/" + an.name() + "/" + m.bones().get(i).name() + " en " + time);
                }
            }
        }
    }

    @Test
    void packRespectsClientLimitsAndReferencesExist() throws IOException {
        PackBuilder builder = new PackBuilder("test");
        ALL.forEach(builder::add);
        Map<String, byte[]> files = unzip(builder.build().data());
        int items = 0;
        for (Map.Entry<String, byte[]> f : files.entrySet()) {
            assertTrue(f.getKey().matches("[a-z0-9_./-]+"), f.getKey());
            if (!f.getKey().endsWith(".json")) {
                continue;
            }
            JsonObject json = JsonParser.parseString(new String(f.getValue(), StandardCharsets.UTF_8)).getAsJsonObject();
            if (f.getKey().startsWith("assets/modelos3d/items/")) {
                items++;
                String model = json.getAsJsonObject("model").get("model").getAsString().replace("modelos3d:", "assets/modelos3d/models/") + ".json";
                assertTrue(files.containsKey(model), model);
                continue;
            }
            for (JsonElement t : json.getAsJsonObject("textures").asMap().values()) {
                assertTrue(files.containsKey(t.getAsString().replace("modelos3d:", "assets/modelos3d/textures/") + ".png"));
            }
            for (JsonElement el : json.getAsJsonArray("elements")) {
                JsonObject e = el.getAsJsonObject();
                for (int i = 0; i < 3; i++) {
                    double from = e.getAsJsonArray("from").get(i).getAsDouble();
                    double to = e.getAsJsonArray("to").get(i).getAsDouble();
                    assertTrue(from >= -16 && to <= 32 && from < to, f.getKey() + " " + e);
                }
                if (e.has("rotation")) {
                    assertTrue(Set.of(-45d, -22.5, 0d, 22.5, 45d).contains(e.getAsJsonObject("rotation").get("angle").getAsDouble()));
                }
                for (JsonElement face : e.getAsJsonObject("faces").asMap().values()) {
                    JsonArray uv = face.getAsJsonObject().getAsJsonArray("uv");
                    uv.forEach(v -> assertTrue(v.getAsDouble() >= 0 && v.getAsDouble() <= 16));
                }
            }
        }
        assertEquals(ALL.stream().flatMap(m -> m.bones().stream()).filter(b -> !b.cubes().isEmpty()).count(), items);
    }

    @Test
    void packHashIsStable() {
        String a = new PackBuilder("x").add(ALL.get(0)).add(ALL.get(1)).build().sha1();
        String b = new PackBuilder("x").add(ALL.get(1)).add(ALL.get(0)).build().sha1();
        assertEquals(a, b);
        assertEquals(40, a.length());
    }

    private static final String PNG = "data:image/png;base64,iVBORw0KGgo=";

    private static String model(String cubeRotation, String keyframe) {
        return """
            {"meta":{"format_version":"4.10"},"resolution":{"width":32,"height":32},
             "textures":[{"name":"t","source":"%s","uv_width":32,"uv_height":32}],
             "elements":[{"uuid":"c","type":"cube","from":[0,0,0],"to":[2,2,2],"origin":[1,1,1],"rotation":%s,
               "faces":{"north":{"uv":[0,0,2,2],"texture":0},"up":{"uv":[0,0,2,2],"texture":null}}}],
             "outliner":[{"uuid":"a","name":"Cuerpo","origin":[0,10,0],"rotation":[0,0,0],"children":[
               {"uuid":"b","name":"brazo","origin":[0,10,0],"rotation":[0,0,0],"children":["c",
                 {"uuid":"d","name":"mano","origin":[0,4,0],"children":[]}]}]}],
             "animations":[{"name":"idle","length":1,"loop":"once","animators":{"b":{"keyframes":[%s]}}}]}
            """.formatted(PNG, cubeRotation, keyframe);
    }

    /** En Blockbench una rotación X de -90 levanta hacia delante (-Z) un brazo que cuelga. */
    @Test
    void childFollowsParentWithBlockbenchSigns() {
        BbModel m = BbModelParser.parse("t", new StringReader(model("[0,0,0]",
                "{\"channel\":\"rotation\",\"time\":0,\"data_points\":[{\"x\":\"-90\",\"y\":0,\"z\":0}]}")));
        Pose pose = new Pose(m);
        pose.blend(m.animations().get("idle"), 0, 1);
        pose.compute();
        Vector3f hand = pose.position(m.boneIndex("mano"));
        assertArrayEquals(new float[] {0, 10, -6}, new float[] {hand.x, hand.y, hand.z}, 1e-4f);
        pose.reset();
        pose.compute();
        assertEquals(4, pose.position(m.boneIndex("mano")).y, 1e-4f);
    }

    /** La sacudida se suma a la postura; una acción, en cambio, la sustituye. */
    @Test
    void additiveAnimationKeepsThePoseUnderneath() {
        BbModel m = BbModelParser.parse("t", new StringReader(model("[0,0,0]",
                "{\"channel\":\"rotation\",\"time\":0,\"data_points\":[{\"x\":\"-90\",\"y\":0,\"z\":0}]}")));
        BbModel.Animation quarter = m.animations().get("idle");
        Pose pose = new Pose(m);
        pose.blend(quarter, 0, 1);
        pose.add(quarter, 0);
        pose.compute();
        assertEquals(16, pose.position(m.boneIndex("mano")).y, 1e-4f); // dos cuartos de vuelta: apunta arriba
        pose.reset();
        pose.blend(quarter, 0, 1);
        pose.blend(quarter, 0, 1);
        pose.compute();
        assertEquals(10, pose.position(m.boneIndex("mano")).y, 1e-4f);
    }

    @Test
    void unsupportedCubeRotationBecomesItsOwnBone() {
        BbModel simple = BbModelParser.parse("t", new StringReader(model("[0,22.5,0]", "")));
        assertEquals(3, simple.bones().size());
        assertEquals('y', simple.bones().get(1).cubes().get(0).axis());
        assertEquals(Set.of("north"), simple.bones().get(1).cubes().get(0).faces().keySet());
        BbModel odd = BbModelParser.parse("t", new StringReader(model("[10,30,0]", "")));
        assertEquals(4, odd.bones().size());
        assertTrue(odd.bones().get(1).cubes().isEmpty());
        BbModel.Bone extra = odd.bones().get(odd.boneIndex("brazo_giro"));
        assertArrayEquals(new float[] {10, 30, 0}, extra.rotation());
        assertEquals(1, extra.parent());
    }

    @Test
    void rejectsWhatItCannotRead() {
        JsonParseException molang = assertThrows(JsonParseException.class, () -> BbModelParser.parse("t", new StringReader(model("[0,0,0]",
                "{\"channel\":\"rotation\",\"time\":0,\"data_points\":[{\"x\":\"math.sin(1)\"}]}"))));
        assertTrue(molang.getMessage().contains("math.sin"));
        String v5 = model("[0,0,0]", "").replace("4.10", "5.0");
        assertThrows(JsonParseException.class, () -> BbModelParser.parse("t", new StringReader(v5)));
    }
}
