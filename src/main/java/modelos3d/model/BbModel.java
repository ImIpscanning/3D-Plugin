package modelos3d.model;

import java.util.List;
import java.util.Map;

/**
 * Modelo ya interpretado. Los huesos van en orden padre → hijo y todas las rotaciones están en
 * grados y en sentido matemático (el signo propio de los fotogramas de Blockbench ya se corrigió).
 */
public record BbModel(String id, List<Bone> bones, List<Texture> textures, Map<String, Animation> animations) {

    public enum Channel { ROTATION, POSITION, SCALE }

    public enum Interpolation { LINEAR, SMOOTH, STEP }

    /** {@code parent} es el índice del padre o -1. {@code pivot} es absoluto, en unidades de modelo. */
    public record Bone(String name, int parent, float[] pivot, float[] rotation, List<Cube> cubes) { }

    /** Rotación de un solo eje: {@code axis} 'x', 'y' o 'z', o 0 si el cubo no gira. */
    public record Cube(float[] from, float[] to, char axis, float angle, float[] origin, int light, Map<String, Face> faces) { }

    /** UV en píxeles de la textura {@code texture}. */
    public record Face(float[] uv, int rotation, int texture) { }

    /** {@code uvWidth}/{@code uvHeight}: tamaño del espacio UV, que puede no coincidir con los píxeles. */
    public record Texture(byte[] png, float uvWidth, float uvHeight) { }

    public record Key(float time, float[] value, Interpolation interpolation) { }

    /** {@code tracks[hueso][canal]} es {@code null} si la animación no toca ese canal. */
    public record Animation(String name, float length, boolean loop, Key[][][] tracks) {

        /** Escribe en {@code out} el valor del canal, o devuelve false si la animación no lo toca. */
        public boolean sample(int bone, Channel channel, float time, float[] out) {
            Key[] keys = tracks[bone][channel.ordinal()];
            if (keys == null) {
                return false;
            }
            if (loop && length > 0) {
                time %= length;
            }
            int last = keys.length - 1;
            if (time <= keys[0].time) {
                System.arraycopy(keys[0].value, 0, out, 0, 3);
                return true;
            }
            if (time >= keys[last].time) {
                System.arraycopy(keys[last].value, 0, out, 0, 3);
                return true;
            }
            int i = 0;
            while (keys[i + 1].time <= time) {
                i++;
            }
            Key a = keys[i];
            Key b = keys[i + 1];
            float u = (time - a.time) / (b.time - a.time);
            for (int k = 0; k < 3; k++) {
                out[k] = switch (a.interpolation) {
                    case STEP -> a.value[k];
                    case LINEAR -> a.value[k] + (b.value[k] - a.value[k]) * u;
                    case SMOOTH -> catmullRom(keys[Math.max(0, i - 1)].value[k], a.value[k], b.value[k],
                            keys[Math.min(last, i + 2)].value[k], u);
                };
            }
            return true;
        }

        private static float catmullRom(float p, float a, float b, float q, float u) {
            float v0 = (b - p) / 2;
            float v1 = (q - a) / 2;
            float d = a - b;
            return ((2 * d + v0 + v1) * u + (-3 * d - 2 * v0 - v1)) * u * u + v0 * u + a;
        }
    }

    public int boneIndex(String name) {
        for (int i = 0; i < bones.size(); i++) {
            if (bones.get(i).name.equals(name)) {
                return i;
            }
        }
        return -1;
    }
}
