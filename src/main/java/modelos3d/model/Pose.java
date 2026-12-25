package modelos3d.model;

import java.util.List;
import modelos3d.model.BbModel.Animation;
import modelos3d.model.BbModel.Bone;
import modelos3d.model.BbModel.Channel;
import org.joml.Quaternionf;
import org.joml.Vector3f;

/**
 * Pose de un modelo: mezcla animaciones y calcula la transformación de cada hueso en el espacio del
 * modelo (unidades de modelo, mirando a -Z). Se reutiliza entre ticks para no crear objetos.
 */
public final class Pose {

    private static final float RAD = (float) (Math.PI / 180);
    private static final Channel[] CHANNELS = Channel.values();

    private final BbModel model;
    private final float[][][] local;
    private final Vector3f[] positions;
    private final Quaternionf[] rotations;
    private final Vector3f[] scales;
    private final float[] sample = new float[3];

    public Pose(BbModel model) {
        this.model = model;
        int n = model.bones().size();
        local = new float[n][CHANNELS.length][3];
        positions = new Vector3f[n];
        rotations = new Quaternionf[n];
        scales = new Vector3f[n];
        for (int i = 0; i < n; i++) {
            positions[i] = new Vector3f();
            rotations[i] = new Quaternionf();
            scales[i] = new Vector3f();
        }
        reset();
    }

    public void reset() {
        for (float[][] bone : local) {
            for (Channel c : CHANNELS) {
                java.util.Arrays.fill(bone[c.ordinal()], c == Channel.SCALE ? 1 : 0);
            }
        }
    }

    /** Mezcla la animación con lo que haya. Solo cambia los canales que la animación toca. */
    public void blend(Animation animation, float time, float weight) {
        if (animation == null || weight <= 0) {
            return;
        }
        for (int b = 0; b < local.length; b++) {
            for (Channel c : CHANNELS) {
                if (animation.sample(b, c, time, sample)) {
                    float[] v = local[b][c.ordinal()];
                    for (int k = 0; k < 3; k++) {
                        float gap = sample[k] - v[k];
                        if (c == Channel.ROTATION && weight < 1) {
                            gap = (float) Math.IEEEremainder(gap, 360); // tras una vuelta entera no la deshace al revés
                        }
                        v[k] += gap * weight;
                    }
                }
            }
        }
    }

    /** Suma la animación encima de la pose, sin taparla: sirve para sacudidas mientras anda o pega. */
    public void add(Animation animation, float time) {
        for (int b = 0; b < local.length; b++) {
            for (Channel c : CHANNELS) {
                if (animation.sample(b, c, time, sample)) {
                    float[] v = local[b][c.ordinal()];
                    for (int k = 0; k < 3; k++) {
                        v[k] = c == Channel.SCALE ? v[k] * sample[k] : v[k] + sample[k];
                    }
                }
            }
        }
    }

    /** Suma una rotación en grados a un hueso (por ejemplo, para que la cabeza mire al jugador). */
    public void addRotation(int bone, float x, float y) {
        if (bone >= 0) {
            local[bone][0][0] += x;
            local[bone][0][1] += y;
        }
    }

    /** Recorre la jerarquía y deja listas {@link #position}, {@link #rotation} y {@link #scale}. */
    public void compute() {
        List<Bone> bones = model.bones();
        for (int i = 0; i < local.length; i++) {
            Bone bone = bones.get(i);
            float[] rot = local[i][Channel.ROTATION.ordinal()];
            float[] pos = local[i][Channel.POSITION.ordinal()];
            float[] scl = local[i][Channel.SCALE.ordinal()];
            float[] base = bone.rotation();
            float[] pivot = bone.pivot();
            positions[i].set(pivot[0] + pos[0], pivot[1] + pos[1], pivot[2] + pos[2]);
            rotations[i].rotationZYX((base[2] + rot[2]) * RAD, (base[1] + rot[1]) * RAD, (base[0] + rot[0]) * RAD);
            scales[i].set(scl[0], scl[1], scl[2]);
            int p = bone.parent();
            if (p >= 0) {
                float[] pp = bones.get(p).pivot();
                positions[i].sub(pp[0], pp[1], pp[2]).mul(scales[p]).rotate(rotations[p]).add(positions[p]);
                rotations[i].premul(rotations[p]);
                scales[i].mul(scales[p]);
            }
        }
    }

    public Vector3f position(int bone) {
        return positions[bone];
    }

    public Quaternionf rotation(int bone) {
        return rotations[bone];
    }

    public Vector3f scale(int bone) {
        return scales[bone];
    }
}
