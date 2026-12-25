package modelos3d.engine;

import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.io.Reader;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.Collection;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.UUID;
import java.util.logging.Level;
import modelos3d.model.BbModel;
import modelos3d.model.BbModelParser;
import modelos3d.model.PackBuilder;
import org.bukkit.Bukkit;
import org.bukkit.Location;
import org.bukkit.NamespacedKey;
import org.bukkit.World;
import org.bukkit.attribute.Attribute;
import org.bukkit.attribute.AttributeInstance;
import org.bukkit.configuration.ConfigurationSection;
import org.bukkit.configuration.file.YamlConfiguration;
import org.bukkit.entity.Entity;
import org.bukkit.entity.Mob;
import org.bukkit.entity.Player;
import org.bukkit.entity.Vindicator;
import org.bukkit.persistence.PersistentDataType;
import org.bukkit.plugin.java.JavaPlugin;
import org.bukkit.util.Vector;

/** Carga los tipos de mob y lleva la cuenta de los que están vivos. */
public final class MobManager {

    static final NamespacedKey MOB_KEY = ModelMob.key("mob");
    static final NamespacedKey SHOW_KEY = ModelMob.key("exposicion");
    static final NamespacedKey PART_KEY = ModelMob.key("pieza");
    static final NamespacedKey DAMAGE_KEY = ModelMob.key("dano");
    static final NamespacedKey NEW_KEY = ModelMob.key("nuevo");
    static final NamespacedKey HEALTH_KEY = ModelMob.key("vida");
    static final NamespacedKey FUSE_KEY = ModelMob.key("mecha");

    private final JavaPlugin plugin;
    private final Map<String, MobType> types = new LinkedHashMap<>();
    private final Map<UUID, ModelMob> alive = new LinkedHashMap<>();
    private final List<Entity> pending = new ArrayList<>();
    private final List<Entity> gone = new ArrayList<>();
    private PackBuilder.Pack pack;

    public MobManager(JavaPlugin plugin) {
        this.plugin = plugin;
    }

    // ------------------------------------------------------------------ carga

    /** Vuelve a leer mobs.yml y los modelos. Un mob con errores se salta y se avisa; los demás cargan. */
    public void load() {
        types.clear();
        Path data = plugin.getDataPath();
        if (Files.notExists(data.resolve("mobs.yml"))) {
            plugin.saveResource("mobs.yml", false);
        }
        YamlConfiguration yml = YamlConfiguration.loadConfiguration(data.resolve("mobs.yml").toFile());
        PackBuilder builder = new PackBuilder("Mobs 3D");
        for (String id : yml.getKeys(false)) {
            ConfigurationSection section = yml.getConfigurationSection(id);
            try {
                if (section == null || !id.matches("[a-z0-9_]+")) {
                    throw new IllegalArgumentException(id + ": el id solo admite a-z, 0-9 y _");
                }
                BbModel model;
                try (Reader reader = open(data.resolve("models").resolve(id + ".bbmodel"), "models/" + id + ".bbmodel")) {
                    model = BbModelParser.parse(id, reader);
                }
                types.put(id, new MobType(id, section, model));
                builder.add(model);
            } catch (IOException | RuntimeException e) {
                plugin.getLogger().log(Level.WARNING, "No se cargó el mob " + id + ": " + e.getMessage());
            }
        }
        for (MobType type : types.values()) {
            if (type.summon != null && !types.containsKey(type.summon)) {
                plugin.getLogger().warning(type.id + " invoca a «" + type.summon + "», que no existe");
            }
        }
        pack = builder.build();
    }

    /** Un archivo en plugins/Modelos3D/models manda sobre el que viene dentro del jar. */
    private Reader open(Path override, String bundled) throws IOException {
        if (Files.exists(override)) {
            return Files.newBufferedReader(override);
        }
        InputStream in = plugin.getResource(bundled);
        if (in == null) {
            throw new IOException("falta el archivo " + override);
        }
        return new InputStreamReader(in, StandardCharsets.UTF_8);
    }

    public PackBuilder.Pack pack() {
        return pack;
    }

    public Set<String> ids() {
        return types.keySet();
    }

    /** Los ids de cada familia, en el orden de mobs.yml. */
    public Map<String, List<String>> families() {
        Map<String, List<String>> out = new LinkedHashMap<>();
        types.values().forEach(t -> out.computeIfAbsent(t.faction, k -> new ArrayList<>()).add(t.id));
        return out;
    }

    // ------------------------------------------------------------------ ajustes

    int interval() {
        return Math.max(1, plugin.getConfig().getInt("animation.interval", 2));
    }

    int interpolation() {
        return Math.clamp(plugin.getConfig().getInt("animation.interpolation", 3), 1, 20);
    }

    boolean showNames() {
        return plugin.getConfig().getBoolean("mobs.show-names", true);
    }

    double followRange() {
        return plugin.getConfig().getDouble("mobs.follow-range", 24);
    }

    Collection<? extends Player> onlinePlayers() {
        return Bukkit.getOnlinePlayers();
    }

    // ------------------------------------------------------------------ mobs

    /** @param showcase null para un mob normal, o la animación que repite en modo exposición. */
    /** Ancho de la hitbox en bloques. */
    public double width(String id) {
        return types.get(id).width;
    }

    /** El sitio más cercano a {@code wanted} donde cabe entero y con suelo debajo; se acerca a {@code from} si hace falta. */
    public Location place(String id, Location from, Location wanted) {
        MobType type = types.get(id);
        Vector step = from.toVector().subtract(wanted.toVector()).multiply(0.125);
        for (int i = 0; i <= 8; i++) {
            Location column = wanted.clone().add(step.clone().multiply(i));
            for (int n = 0; n <= 8; n++) {
                Location at = column.clone().add(0, n % 2 == 0 ? -n / 2 : n / 2 + 1, 0); // 0, 1, -1, 2, -2…
                if (type.fits(at) && MobType.floorBelow(at, 2)) {
                    return at;
                }
            }
        }
        return from.clone();
    }

    public ModelMob spawn(String id, Location at, String showcase) {
        MobType type = types.get(id);
        if (type == null) {
            return null;
        }
        Location where = at.clone();
        if (type.flying) {
            where.add(0, type.groundOffset, 0);
        }
        Mob base = where.getWorld().spawn(where, type.base, m -> {
            m.getPersistentDataContainer().set(MOB_KEY, PersistentDataType.STRING, id);
            if (showcase != null) {
                m.getPersistentDataContainer().set(SHOW_KEY, PersistentDataType.STRING, showcase);
            } else {
                m.getPersistentDataContainer().set(NEW_KEY, PersistentDataType.BYTE, (byte) 1);
            }
            dress(m, type);
            attribute(m, Attribute.MAX_HEALTH, type.health);
            m.setHealth(type.health);
        });
        if (base.isValid()) {
            attach(base);
        }
        return alive.get(base.getUniqueId());
    }

    /** Convierte al mob vanilla en un cuerpo invisible, mudo y sin ideas propias. */
    private static void dress(Mob m, MobType type) {
        m.setInvisible(true);
        m.setSilent(true);
        m.setPersistent(true);
        m.setRemoveWhenFarAway(false);
        m.setCanPickupItems(false);
        m.setCollidable(true);
        if (m.getEquipment() != null) {
            m.getEquipment().clear();
        }
        if (m instanceof Vindicator v) {
            v.setCanJoinRaid(false);
            v.setPatrolLeader(false);
        }
        attribute(m, Attribute.SCALE, type.baseScale);
        attribute(m, Attribute.MOVEMENT_SPEED, type.speed);
        attribute(m, Attribute.FLYING_SPEED, type.speed * 1.6);
        attribute(m, Attribute.FOLLOW_RANGE, 40);
        attribute(m, Attribute.STEP_HEIGHT, type.height > 2.2 ? 1.1 : 0.6);
        attribute(m, Attribute.KNOCKBACK_RESISTANCE, type.boss ? 0.8 : Math.clamp(type.health / 250, 0, 0.6));
    }

    private static void attribute(Mob m, Attribute key, double value) {
        AttributeInstance a = m.getAttribute(key);
        if (a == null) {
            m.registerAttribute(key);
            a = m.getAttribute(key);
        }
        if (a != null) {
            a.setBaseValue(value);
        }
    }

    /** Anota un mob nuestro que entra al mundo con su chunk. Durante ese evento no se pueden crear entidades. */
    void queue(Entity entity) {
        if (entity.getPersistentDataContainer().has(MOB_KEY)) {
            pending.add(entity);
        }
    }

    /** Anota un mob nuestro que sale del mundo: murió, se borró, cambió de mundo o se descargó su chunk. */
    void queueRemoval(Entity entity) {
        if (alive.containsKey(entity.getUniqueId())) {
            gone.add(entity);
        }
    }

    private void attach(Entity entity) {
        String id = entity.getPersistentDataContainer().get(MOB_KEY, PersistentDataType.STRING);
        if (id == null || !(entity instanceof Mob base) || alive.containsKey(entity.getUniqueId()) || base.isDead()) {
            return;
        }
        MobType type = types.get(id);
        if (type == null) {
            return;
        }
        Bukkit.getMobGoals().removeAllGoals(base);
        dress(base, type);
        // Al cargar, un lobo sin domar vuelve a la vida de lobo: se le devuelve la que tenía.
        Double health = base.getPersistentDataContainer().get(HEALTH_KEY, PersistentDataType.DOUBLE);
        if (health != null && base.getHealth() < health) {
            attribute(base, Attribute.MAX_HEALTH, type.health);
            base.setHealth(Math.min(health, type.health));
        }
        String showcase = base.getPersistentDataContainer().get(SHOW_KEY, PersistentDataType.STRING);
        base.setAware(showcase == null);
        base.setGravity(showcase == null);
        ModelMob mob = new ModelMob(this, type, base, showcase);
        alive.put(base.getUniqueId(), mob);
        // Solo la primera vez: al recargar un chunk o el servidor no vuelve a salir del suelo.
        if (base.getPersistentDataContainer().has(NEW_KEY)) {
            base.getPersistentDataContainer().remove(NEW_KEY);
            mob.arrive();
        }
    }

    private void detach(Entity entity) {
        ModelMob mob = alive.remove(entity.getUniqueId());
        if (mob != null) {
            mob.remove();
        }
    }

    public void attachLoaded() {
        for (World world : Bukkit.getWorlds()) {
            for (Entity e : world.getEntities()) {
                if (e.getPersistentDataContainer().has(PART_KEY)) {
                    e.remove();
                } else {
                    attach(e);
                }
            }
        }
    }

    public void detachAll() {
        alive.values().forEach(ModelMob::remove);
        alive.clear();
    }

    public void tick() {
        gone.forEach(this::detach);
        gone.clear();
        pending.forEach(e -> {
            if (e.isValid()) {
                attach(e);
            }
        });
        pending.clear();
        for (ModelMob mob : new ArrayList<>(alive.values())) {
            mob.tick();
        }
    }

    ModelMob find(Entity entity) {
        return alive.get(entity.getUniqueId());
    }

    boolean isAlive(UUID id) {
        return alive.containsKey(id);
    }

    public List<ModelMob> all() {
        return new ArrayList<>(alive.values());
    }

    /** Borra los mobs a menos de {@code radius} bloques; radio 0 o menor los borra todos. */
    public int clear(Location center, double radius) {
        int n = 0;
        for (ModelMob mob : all()) {
            if (radius > 0 && (mob.base.getWorld() != center.getWorld()
                    || mob.base.getLocation().distanceSquared(center) > radius * radius)) {
                continue;
            }
            detach(mob.base);
            mob.base.remove();
            n++;
        }
        return n;
    }

    public int animateNear(Location center, double radius, String animation) {
        int n = 0;
        for (ModelMob mob : all()) {
            if (mob.base.getWorld() == center.getWorld() && mob.base.getLocation().distanceSquared(center) <= radius * radius
                    && mob.playAnimation(animation)) {
                n++;
            }
        }
        return n;
    }
}
