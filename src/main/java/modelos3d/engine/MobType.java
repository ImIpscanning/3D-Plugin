package modelos3d.engine;

import java.util.List;
import java.util.Locale;
import modelos3d.model.BbModel;
import modelos3d.model.BbModel.Bone;
import modelos3d.model.PackBuilder;
import org.bukkit.Color;
import org.bukkit.FluidCollisionMode;
import org.bukkit.Location;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.Particle;
import org.bukkit.Registry;
import org.bukkit.Sound;
import org.bukkit.configuration.ConfigurationSection;
import org.bukkit.entity.Bee;
import org.bukkit.entity.IronGolem;
import org.bukkit.entity.Mob;
import org.bukkit.entity.PolarBear;
import org.bukkit.entity.Spider;
import org.bukkit.entity.Vindicator;
import org.bukkit.entity.Wolf;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.ItemMeta;
import org.bukkit.inventory.meta.components.CustomModelDataComponent;
import org.bukkit.util.BoundingBox;
import org.bukkit.util.Vector;

/** Un mob de mobs.yml con su modelo ya preparado. Inmutable y compartido por todas sus copias. */
public final class MobType {

    public enum Effect { MELEE, HEAVY, POISON, PROJECTILE, LEAP, SLAM, SPIN, CHARGE, ROAR, BREATH, SUMMON, BLINK }

    /** {@code hitTick}: tick de la animación en el que se aplica el efecto. */
    public record Action(String animation, int hitTick, Effect effect) { }

    /** Mob vanilla que pone la física. Se elige por la proporción de la hitbox y se ajusta con el atributo de escala. */
    private record Body(Class<? extends Mob> type, double width, double height) { }

    private static final List<Body> BODIES = List.of(
            new Body(Vindicator.class, 0.6, 1.95), new Body(IronGolem.class, 1.4, 2.7), new Body(Wolf.class, 0.6, 0.85),
            new Body(PolarBear.class, 1.4, 1.4), new Body(Spider.class, 1.4, 0.9));
    private static final Body FLYING_BODY = new Body(Bee.class, 0.7, 0.6);
    private static final Color HURT = Color.fromRGB(255, 110, 110);

    /** Pieza visible: hueso, escala que compensa el encogido del pack e items normal y herido. */
    record Part(int bone, float fit, ItemStack item, ItemStack hurtItem) { }

    final String id;
    final String name;
    final String faction;
    final BbModel model;
    final float scale;
    final double health;
    final double damage;
    final double speed;
    final double width;
    final double height;
    final double stride;
    final double groundOffset;
    final boolean flying;
    final boolean boss;
    final boolean hostile;
    final boolean fuse;
    final Action attack;
    /** Otro golpe que se alterna con el primero, o null. */
    final Action attack2;
    /** Ticks de espera entre golpes, contados desde que acaba la animación. */
    final int attackRest;
    /** A qué distancia de su hitbox llega cuerpo a cuerpo. */
    final double reach;
    final double runStride;
    final Action special;
    /** Otra habilidad que comparte la animación de la primera, o null. */
    final Action second;
    final boolean levitate;
    final Material projectile;
    final Particle particle;
    final String summon;
    final Sound ambientSound;
    final Sound hurtSound;
    final Sound deathSound;
    final List<Part> parts;
    final int[] heads;
    final Class<? extends Mob> base;
    final double baseScale;

    MobType(String id, ConfigurationSection c, BbModel model) {
        this.id = id;
        this.model = model;
        name = c.getString("name", id);
        faction = c.getString("faction", "otros");
        scale = (float) positive(c, "scale", 1);
        health = positive(c, "health", 20);
        damage = c.getDouble("damage", 3);
        speed = positive(c, "speed", 0.25);
        List<Double> hitbox = c.getDoubleList("hitbox");
        width = hitbox.size() == 2 ? hitbox.get(0) : 0.6;
        height = hitbox.size() == 2 ? hitbox.get(1) : 1.8;
        stride = positive(c, "stride", 1);
        groundOffset = c.getDouble("ground-offset", 0);
        flying = c.getBoolean("flying");
        boss = c.getBoolean("boss");
        hostile = c.getBoolean("hostile", true);
        fuse = c.getBoolean("fuse");
        attack = action(c, "attack", "attack");
        attack2 = c.contains("attack2") ? action(c, "attack2", "attack2") : null;
        attackRest = Math.max(1, c.getInt("attack-rest", usualRest()));
        reach = c.getDouble("reach", 1.1 + width * 0.35);
        runStride = c.getDouble("run-stride", stride * 1.4);
        special = action(c, "special", "special");
        second = c.contains("special2") ? action(c, "special2", "special") : null;
        levitate = c.getBoolean("levitate");
        projectile = c.contains("projectile") ? Material.matchMaterial(c.getString("projectile", "")) : Material.SNOWBALL;
        if (projectile == null || !projectile.isItem()) {
            throw new IllegalArgumentException(id + ": projectile no es un item válido: " + c.getString("projectile"));
        }
        particle = c.contains("particle") ? Particle.valueOf(c.getString("particle", "").toUpperCase(Locale.ROOT)) : null;
        summon = c.getString("summon");
        String sound = c.getString("sound", "entity.zombie");
        ambientSound = sound(sound + ".ambient");
        hurtSound = sound(sound + ".hurt");
        deathSound = sound(sound + ".death");
        parts = java.util.stream.IntStream.range(0, model.bones().size()).filter(i -> !model.bones().get(i).cubes().isEmpty())
                .mapToObj(this::part).toList();
        heads = java.util.stream.IntStream.of(model.boneIndex("head"), model.boneIndex("head2")).filter(i -> i >= 0).toArray();
        Body body = flying ? FLYING_BODY : BODIES.stream().min(java.util.Comparator.comparingDouble(
                b -> Math.abs(Math.log(b.width / b.height / (width / height))))).orElseThrow();
        base = body.type;
        baseScale = Math.clamp(Math.sqrt(width / body.width * (height / body.height)), 0.2, 12);
    }

    private static double positive(ConfigurationSection c, String key, double def) {
        double v = c.getDouble(key, def);
        if (!(v > 0)) {
            throw new IllegalArgumentException(c.getName() + ": " + key + " tiene que ser mayor que 0");
        }
        return v;
    }

    private Action action(ConfigurationSection c, String key, String animation) {
        if (!model.animations().containsKey(animation)) {
            throw new IllegalArgumentException(id + ": al modelo le falta la animación «" + animation + "»");
        }
        return new Action(animation, Math.max(1, (int) Math.round(c.getDouble(key + ".hit", 0.4) * 20)),
                Effect.valueOf(c.getString(key + ".effect", "melee").toUpperCase(Locale.ROOT)));
    }

    /** No todas las criaturas vanilla tienen los tres sonidos; el que falte simplemente no suena. */
    private static Sound sound(String key) {
        return Registry.SOUNDS.get(NamespacedKey.minecraft(key));
    }

    private Part part(int index) {
        Bone bone = model.bones().get(index);
        NamespacedKey key = new NamespacedKey(PackBuilder.NAMESPACE, PackBuilder.itemKey(model, bone));
        return new Part(index, PackBuilder.fit(bone), item(key, Color.WHITE), item(key, HURT));
    }

    private static ItemStack item(NamespacedKey key, Color tint) {
        ItemStack item = new ItemStack(Material.PAPER);
        ItemMeta meta = item.getItemMeta();
        meta.setItemModel(key);
        CustomModelDataComponent data = meta.getCustomModelDataComponent();
        data.setColors(List.of(tint));
        meta.setCustomModelDataComponent(data);
        item.setItemMeta(meta);
        return item;
    }

    /** El cuerpo entero cabe ahí sin tocar bloques. */
    boolean fits(Location at) {
        double y = at.getY() + (flying ? groundOffset : 0);
        return !at.getWorld().hasCollisionsIn(new BoundingBox(at.getX() - width / 2, y + 0.05, at.getZ() - width / 2,
                at.getX() + width / 2, y + height, at.getZ() + width / 2));
    }

    /** No hay ni un bloque debajo hasta el fondo del mundo. */
    static boolean overVoid(Location at) {
        double depth = at.getY() - at.getWorld().getMinHeight();
        return depth <= 0 || !floorBelow(at, 4)
                && at.getWorld().rayTraceBlocks(at, new Vector(0, -1, 0), depth, FluidCollisionMode.ALWAYS, true) == null;
    }

    /** Hay suelo a {@code depth} bloques o menos: lo contrario es un precipicio o el vacío. */
    static boolean floorBelow(Location at, int depth) {
        for (int y = 0; y <= depth; y++) {
            if (!at.clone().subtract(0, y, 0).getBlock().isPassable()) {
                return true;
            }
        }
        return false;
    }

    /** Duración en ticks de una animación, 0 si el modelo no la tiene. */
    int ticks(String animation) {
        BbModel.Animation a = model.animations().get(animation);
        return a == null ? 0 : Math.round(a.length() * 20);
    }

    /** La espera entre golpes de quien no dice otra cosa. */
    int usualRest() {
        return ranged() ? 30 : 14;
    }

    boolean ranged() {
        return attack.effect == Effect.PROJECTILE;
    }
}
