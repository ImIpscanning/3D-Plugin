package modelos3d.engine;

import java.util.ArrayList;
import java.util.List;
import modelos3d.model.BbModel.Animation;
import modelos3d.model.Pose;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Location;
import org.bukkit.entity.Display;
import org.bukkit.entity.Entity;
import org.bukkit.entity.ItemDisplay;
import org.bukkit.entity.Mob;
import org.bukkit.entity.TextDisplay;
import org.bukkit.persistence.PersistentDataType;
import org.bukkit.util.Transformation;
import org.joml.Quaternionf;
import org.joml.Vector3f;

/** Los huesos visibles de un mob: una ItemDisplay por hueso, montada sobre el mob vanilla invisible. */
final class ModelInstance {

    private static final float TICK = 0.05f;
    /** El cliente dibuja los items de una display girados media vuelta; esto lo compensa. */
    private static final Quaternionf HALF_TURN = new Quaternionf().rotationY((float) Math.PI);

    private final MobType type;
    private final Mob base;
    private final Pose pose;
    private final int interpolation;
    private final List<ItemDisplay> displays = new ArrayList<>();
    private final Vector3f[] lastPosition;
    private final Quaternionf[] lastRotation;
    private final Vector3f[] lastScale;
    private final TextDisplay label;

    private final Animation idle;
    private final Animation walk;
    private final Animation run;
    private final Animation flinch;
    private final Animation spawn;
    private float idleTime;
    private float walkTime;
    private float walkWeight;
    private float runTime;
    private float runWeight;
    private float flinchTime = Float.MAX_VALUE;
    private int duration;
    private Animation action;
    private float actionTime;
    private float actionWeight;
    private boolean holdAction;

    private float yaw;
    private float headYaw;
    private float headPitch;
    private double mountHeight = Double.NaN;
    private boolean hurt;
    private double drop;

    ModelInstance(MobType type, Mob base, int interpolation, boolean showName) {
        this.type = type;
        this.base = base;
        this.interpolation = interpolation;
        pose = new Pose(type.model);
        idle = type.model.animations().get("idle");
        walk = type.model.animations().get("walk");
        run = type.model.animations().get("run");
        flinch = type.model.animations().get("hurt");
        spawn = type.model.animations().get("spawn");
        duration = interpolation;
        int n = type.parts.size();
        lastPosition = new Vector3f[n];
        lastRotation = new Quaternionf[n];
        lastScale = new Vector3f[n];
        yaw = base.getYaw();
        // Desfase para que un grupo del mismo mob no respire al unísono.
        idleTime = (float) (Math.random() * (idle == null ? 1 : idle.length()));
        Location at = base.getLocation();
        at.setYaw(0);
        at.setPitch(0);
        for (MobType.Part part : type.parts) {
            boolean first = displays.isEmpty();
            ItemDisplay display = base.getWorld().spawn(at, ItemDisplay.class, d -> {
                prepare(d);
                d.setItemStack(part.item());
                d.setItemDisplayTransform(ItemDisplay.ItemDisplayTransform.NONE);
                d.setTransformation(new Transformation(new Vector3f(), new Quaternionf(), new Vector3f(), new Quaternionf()));
                d.setInterpolationDuration(interpolation);
                if (first) {
                    d.setShadowRadius((float) Math.min(2.5, type.width * 0.75));
                    d.setShadowStrength(0.8f);
                }
            });
            displays.add(display);
            base.addPassenger(display);
        }
        label = showName ? base.getWorld().spawn(at, TextDisplay.class, d -> {
            prepare(d);
            d.text(Component.text(type.name, type.boss ? NamedTextColor.GOLD : NamedTextColor.WHITE));
            d.setBillboard(Display.Billboard.CENTER);
            d.setViewRange(type.boss ? 0.6f : 0.25f);
            d.setTransformation(new Transformation(new Vector3f(), new Quaternionf(), new Vector3f(), new Quaternionf()));
        }) : null;
        if (label != null) {
            base.addPassenger(label);
        }
    }

    private static void prepare(Display d) {
        d.setPersistent(false);
        d.setTeleportDuration(0);
        d.getPersistentDataContainer().set(MobManager.PART_KEY, PersistentDataType.BYTE, (byte) 1);
    }

    /**
     * Empieza una animación de acción. Con {@code hold} se queda en el último fotograma.
     *
     * @return si el modelo la tiene
     */
    boolean play(String name, boolean hold) {
        Animation next = type.model.animations().get(name);
        if (next == null) {
            return false;
        }
        action = next;
        actionTime = 0;
        holdAction = hold;
        if (next == spawn) {
            actionWeight = 1; // empieza bajo tierra: mezclada con el reposo, asomaría un instante de pie
        }
        return true;
    }

    /** Corta un gesto de reposo cuando hay algo mejor que hacer. */
    void stop(String name) {
        if (action != null && action == type.model.animations().get(name)) {
            actionTime = Math.max(actionTime, action.length() - 0.1f);
        }
    }

    /** Sacudida al recibir un golpe. Se suma a lo que esté haciendo. */
    void flinch() {
        if (flinch != null && flinchTime > flinch.length() * 0.6f) {
            flinchTime = 0;
        }
    }

    /** En plena acción hacen falta el doble de poses por segundo que en reposo. */
    boolean busy() {
        return action != null || flinching();
    }

    private boolean flinching() {
        return flinch != null && flinchTime < flinch.length();
    }

    /** Baja el modelo esta distancia a lo largo de la animación actual (negativo: lo sube). */
    void dropBy(double distance) {
        drop = distance;
    }

    void setYaw(float yaw) {
        this.yaw = yaw;
    }

    float yaw() {
        return yaw;
    }

    /** Giro de la cabeza respecto al cuerpo, en grados de Minecraft. */
    void look(float yawOffset, float pitch) {
        headYaw += (Math.clamp(yawOffset, -60, 60) - headYaw) * 0.35f;
        headPitch += (Math.clamp(pitch, -35, 35) - headPitch) * 0.35f;
    }

    /** Avanza los relojes un tick. {@code speed}: bloques recorridos en este tick; {@code chasing}: va tras alguien. */
    void advance(double speed, boolean chasing) {
        idleTime += TICK;
        walkWeight += ((float) Math.clamp(speed / 0.05, 0, 1) - walkWeight) * 0.3f;
        if (walk != null) {
            float pace = (float) Math.min(speed / type.stride * walk.length(), TICK * 2.4);
            walkTime += type.flying ? Math.max(TICK, pace) : pace;
        }
        if (run != null) {
            runWeight += ((chasing ? walkWeight : 0) - runWeight) * 0.25f;
            float pace = (float) Math.min(speed / type.runStride * run.length(), TICK * 2.4);
            runTime += type.flying ? Math.max(TICK, pace) : pace;
        }
        if (flinching()) {
            flinchTime += TICK;
        }
        if (action != null) {
            actionTime += TICK;
            boolean over = !holdAction && actionTime >= action.length() - 0.1f;
            actionWeight = Math.clamp(actionWeight + (over ? -0.4f : 0.5f), 0, 1);
            if (over && actionWeight <= 0) {
                action = null;
            }
        }
    }

    /** Calcula la pose y manda a los clientes solo los huesos que han cambiado. */
    void render() {
        if (Double.isNaN(mountHeight)) {
            // La altura a la que van montadas depende del mob base; se mide una vez en vez de suponerla.
            if (displays.isEmpty() || displays.getFirst().getTicksLived() < 2 || displays.getFirst().getVehicle() != base) {
                return;
            }
            mountHeight = displays.getFirst().getY() - base.getY();
        }
        pose.reset();
        pose.blend(idle, idleTime, 1);
        pose.blend(walk, walkTime, walkWeight);
        pose.blend(run, runTime, runWeight);
        for (int head : type.heads) {
            pose.addRotation(head, -headPitch * (1 - actionWeight), -headYaw * (1 - actionWeight));
        }
        pose.blend(action, actionTime, actionWeight);
        if (flinching()) {
            pose.add(flinch, flinchTime);
        }
        pose.compute();

        int wanted = busy() ? Math.max(1, interpolation / 2) : interpolation;
        if (wanted != duration) {
            duration = wanted;
            displays.forEach(d -> d.setInterpolationDuration(wanted));
        }

        float unit = type.scale / 16;
        Quaternionf body = new Quaternionf().rotationY((float) Math.toRadians(180 - yaw));
        float lift = (float) (-mountHeight - type.groundOffset - drop * Math.min(1, actionTime / 0.6f));
        for (int i = 0; i < displays.size(); i++) {
            MobType.Part part = type.parts.get(i);
            Vector3f position = pose.position(part.bone()).mul(unit, new Vector3f()).rotate(body).add(0, lift, 0);
            Quaternionf rotation = body.mul(pose.rotation(part.bone()), new Quaternionf()).normalize();
            Vector3f scale = pose.scale(part.bone()).mul(type.scale * part.fit(), new Vector3f());
            if (lastPosition[i] != null && lastPosition[i].distanceSquared(position) < 1e-6f
                    && Math.abs(lastRotation[i].dot(rotation)) > 0.999998f && lastScale[i].distanceSquared(scale) < 1e-6f) {
                continue;
            }
            lastPosition[i] = position;
            lastRotation[i] = rotation;
            lastScale[i] = scale;
            ItemDisplay display = displays.get(i);
            display.setInterpolationDelay(0);
            display.setTransformation(new Transformation(position, rotation, scale, HALF_TURN));
        }
        boolean emerging = action == spawn && spawn != null && actionTime < spawn.length() * 0.6f;
        if (label != null && !emerging && label.getTransformation().getScale().x == 0) {
            label.setTransformation(new Transformation(new Vector3f(0, (float) (type.height + 0.35 - mountHeight), 0),
                    new Quaternionf(), new Vector3f(type.boss ? 1.3f : 0.8f), new Quaternionf()));
        }
    }

    void setHurt(boolean hurt) {
        if (this.hurt == hurt) {
            return;
        }
        this.hurt = hurt;
        for (int i = 0; i < displays.size(); i++) {
            displays.get(i).setItemStack(hurt ? type.parts.get(i).hurtItem() : type.parts.get(i).item());
        }
    }

    void remove() {
        displays.forEach(Entity::remove);
        if (label != null) {
            label.remove();
        }
    }
}
