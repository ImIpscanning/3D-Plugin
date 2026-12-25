package modelos3d.engine;

import io.papermc.paper.entity.TeleportFlag;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;
import java.util.concurrent.ThreadLocalRandom;
import modelos3d.engine.MobType.Action;
import net.kyori.adventure.bossbar.BossBar;
import net.kyori.adventure.text.Component;
import org.bukkit.Difficulty;
import org.bukkit.FluidCollisionMode;
import org.bukkit.GameMode;
import org.bukkit.Location;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.Particle;
import org.bukkit.Sound;
import org.bukkit.World;
import org.bukkit.attribute.Attribute;
import org.bukkit.entity.AbstractArrow;
import org.bukkit.entity.Arrow;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.Mob;
import org.bukkit.entity.Player;
import org.bukkit.entity.Projectile;
import org.bukkit.entity.Snowball;
import org.bukkit.entity.Trident;
import org.bukkit.inventory.ItemStack;
import org.bukkit.persistence.PersistentDataType;
import org.bukkit.potion.PotionEffect;
import org.bukkit.potion.PotionEffectType;
import org.bukkit.util.Vector;

/** Un mob vivo: decide qué hacer, mueve al mob base y acompasa las animaciones con lo que pasa de verdad. */
final class ModelMob {

    private static final int MAX_MINIONS = 4;
    private static final List<String> LOOPS = List.of("idle", "walk", "run");
    private static final List<String> SHOWN = List.of("idle", "walk", "attack", "special", "run", "attack2", "idle2");
    /** Lo que dura cada animación en la exposición automática. */
    private static final int SHOW_TICKS = 60;
    private static final double CHARGE_SPEED = 0.62;

    final MobType type;
    final Mob base;
    private final MobManager manager;
    private final ModelInstance model;
    private final BossBar bar;
    private final List<UUID> minions = new ArrayList<>();

    private LivingEntity target;
    private Action action;
    private int actionTick;
    private int actionLength;
    private boolean chargeHit;
    private int attackCooldown = 20;
    private int specialCooldown;
    private int wanderCooldown;
    private int hurtTicks;
    /** Ticks que le quedan de la animación de aparecer; mientras tanto no decide nada. */
    private int arriving;
    private int age;
    /** Último sitio con suelo debajo: ahí vuelve si se asoma al vacío. */
    private Location home;
    private double savedHealth;
    private double lastX;
    private double lastY;
    private double lastZ;
    /** Modo exposición: sin IA, repite esta animación («auto» las va pasando todas). */
    private String showcase;

    ModelMob(MobManager manager, MobType type, Mob base, String showcase) {
        this.manager = manager;
        this.type = type;
        this.base = base;
        this.showcase = showcase;
        model = new ModelInstance(type, base, manager.interpolation(), manager.showNames());
        bar = type.boss && showcase == null
                ? BossBar.bossBar(Component.text(type.name), 1, BossBar.Color.RED, BossBar.Overlay.NOTCHED_10) : null;
        ThreadLocalRandom random = ThreadLocalRandom.current();
        // Las habilidades que necesitan distancia abren la pelea: cuerpo a cuerpo ya no habría hueco para usarlas.
        specialCooldown = switch (type.special.effect()) {
            case LEAP, CHARGE, PROJECTILE, BLINK -> random.nextInt(5, 25);
            default -> random.nextInt(60, 120);
        };
        wanderCooldown = random.nextInt(20, 100);
        age = random.nextInt(100);
        remember();
    }

    // ------------------------------------------------------------------ ciclo

    void tick() {
        age++;
        boolean dead = base.isDead();
        double dx = base.getX() - lastX;
        double dy = base.getY() - lastY;
        double dz = base.getZ() - lastZ;
        double speed = Math.sqrt(dx * dx + dz * dz + (type.flying ? dy * dy : 0));
        remember();
        if (!dead && showcase == null) {
            avoidVoid(dx, dz);
            if (arriving > 0) {
                if (--arriving == 0) {
                    chooseTarget();
                }
            } else {
                think();
                hover();
            }
        } else if (!dead) {
            show();
        }
        if (hurtTicks > 0 && --hurtTicks == 0) {
            model.setHurt(false);
        }
        if (!dead) {
            turn(speed);
        }
        // Un teletransporte no es una zancada.
        if (showcase != null) {
            String now = shown();
            model.advance(now.equals("walk") || now.equals("run") ? type.speed * 0.45 : 0, now.equals("run"));
        } else {
            model.advance(Math.min(speed, 1), target != null);
        }
        int pace = model.busy() ? Math.max(1, manager.interval() / 2) : manager.interval();
        if (age % pace == 0 && !base.getTrackedBy().isEmpty()) {
            model.render();
            if (type.particle != null && !dead && age % 6 == 0) {
                Location at = base.getLocation().add(0, type.height * 0.5, 0);
                base.getWorld().spawnParticle(type.particle, at, 1, type.width * 0.4, type.height * 0.3, type.width * 0.4, 0);
            }
        }
        if (!dead && age % 10 == 0 && base.getHealth() != savedHealth) {
            savedHealth = base.getHealth();
            base.getPersistentDataContainer().set(MobManager.HEALTH_KEY, PersistentDataType.DOUBLE, savedHealth);
        }
        if (bar != null && age % 10 == 0) {
            updateBar();
        }
    }

    private void remember() {
        lastX = base.getX();
        lastY = base.getY();
        lastZ = base.getZ();
    }

    /** El cuerpo mira al objetivo cuando pelea de cerca y hacia donde camina en los demás casos. */
    private void turn(double speed) {
        float wanted = model.yaw();
        if (target != null && (action != null || distance(target) < 5)) {
            wanted = yawTo(target.getLocation());
        } else if (showcase != null) {
            wanted = base.getYaw();
        } else if (speed > 0.01) {
            wanted = base.getBodyYaw();
        }
        float diff = wrap(wanted - model.yaw());
        model.setYaw(wrap(model.yaw() + Math.clamp(diff, -22, 22)));
        if (target != null) {
            Location eye = base.getLocation().add(0, type.height * 0.85, 0);
            Vector to = target.getEyeLocation().subtract(eye).toVector();
            model.look(wrap(yawTo(target.getLocation()) - model.yaw()),
                    (float) -Math.toDegrees(Math.atan2(to.getY(), Math.hypot(to.getX(), to.getZ()))));
        } else {
            model.look(0, 0);
        }
    }

    private void show() {
        String wanted = shown();
        if (LOOPS.contains(wanted)) {
            return;
        }
        boolean hold = wanted.equals("death");
        int length = type.ticks(wanted);
        int every = Math.max(hold ? SHOW_TICKS : SHOW_TICKS / 2, length + 4);
        boolean auto = showcase.equals("auto");
        int clock = auto ? age % SHOW_TICKS : age;
        // En automático solo repite si le da tiempo a acabar antes de que toque la siguiente.
        if (clock % every == 0 && (!auto || clock == 0 || clock + length <= SHOW_TICKS)) {
            model.play(wanted, hold);
        }
    }

    /** La animación que toca en la exposición. En automático pasa por todas las que tenga el modelo. */
    private String shown() {
        if (!showcase.equals("auto")) {
            return showcase;
        }
        List<String> has = SHOWN.stream().filter(type.model.animations()::containsKey).toList();
        return has.get(age / SHOW_TICKS % has.size());
    }

    /** Acaba de nacer: enseña su entrada, si la tiene. */
    void arrive() {
        if (!model.play("spawn", false)) {
            return;
        }
        arriving = type.ticks("spawn");
        sound(type.ambientSound, 1);
        if (type.particle != null) {
            base.getWorld().spawnParticle(type.particle, base.getLocation(), 30, type.width * 0.6, 0.2, type.width * 0.6, 0.02);
        }
    }

    // ------------------------------------------------------------------ decisiones

    private void think() {
        if (action != null) {
            runAction();
            return;
        }
        attackCooldown--;
        specialCooldown--;
        if (age % 10 == 0) {
            chooseTarget();
        }
        if (target == null) {
            wander();
            return;
        }
        model.stop("idle2");
        double distance = distance(target);
        if (specialCooldown <= 0 && base.hasLineOfSight(target) && chooseSpecial(distance) instanceof Action special) {
            begin(special);
            specialCooldown = ThreadLocalRandom.current().nextInt(100, 180);
            return;
        }
        boolean ranged = type.ranged();
        double reach = ranged ? 13 : reach();
        boolean inRange = distance <= reach && (!ranged || base.hasLineOfSight(target));
        if (inRange) {
            base.getPathfinder().stopPathfinding();
            base.lookAt(target);
            if (attackCooldown <= 0) {
                begin(type.attack2 != null && ThreadLocalRandom.current().nextBoolean() ? type.attack2 : type.attack);
                attackCooldown = type.attackRest;
                specialCooldown -= type.usualRest() - type.attackRest; // descansar menos no retrasa la habilidad
            }
        } else if (age % 5 == 0) {
            if (type.flying) {
                // Se queda delante en vez de volar hasta meterse dentro del objetivo.
                Vector gap = base.getLocation().subtract(target.getLocation()).toVector().setY(0);
                if (gap.lengthSquared() > 0.01) {
                    gap.normalize().multiply(standOff());
                }
                Location to = target.getLocation().add(gap).add(0, Math.max(0.6, type.groundOffset), 0);
                if (!to.getBlock().isPassable()) {
                    to = target.getEyeLocation(); // pegado a una pared: ese hueco es roca
                }
                base.getPathfinder().moveTo(to, 1.2);
                // Los cuerpos anchos no siempre encuentran ruta entre rocas: si se atascan a la vista, van directos.
                if (distance < 6 && base.getVelocity().lengthSquared() < 0.01 && base.hasLineOfSight(target)) {
                    base.setVelocity(target.getEyeLocation().subtract(base.getLocation()).toVector().normalize().multiply(0.25));
                }
            } else {
                base.getPathfinder().moveTo(target, 1.0);
            }
        }
    }

    private void chooseTarget() {
        double range = manager.followRange();
        if (target != null && (!attackable(target) || target.getWorld() != base.getWorld()
                || target.getLocation().distanceSquared(base.getLocation()) > range * range * 2)) {
            target = null;
            base.getPathfinder().stopPathfinding();
        }
        if (target != null || !type.hostile || base.getWorld().getDifficulty() == Difficulty.PEACEFUL) {
            return;
        }
        Player best = null;
        double bestDistance = range * range;
        for (Player p : base.getWorld().getPlayers()) {
            double d = p.getLocation().distanceSquared(base.getLocation());
            if (d < bestDistance && attackable(p) && base.hasLineOfSight(p)) {
                best = p;
                bestDistance = d;
            }
        }
        target = best;
        if (best != null) {
            sound(type.ambientSound, 1);
        }
    }

    private static boolean attackable(LivingEntity e) {
        return e.isValid() && !e.isDead() && !e.isInvulnerable()
                && !(e instanceof Player p && (p.getGameMode() == GameMode.CREATIVE || p.getGameMode() == GameMode.SPECTATOR));
    }

    /** Paseando no se tira al vacío. Si lo empuja un jugador, en cambio, se cae como cualquiera. */
    private void avoidVoid(double dx, double dz) {
        Location at = base.getLocation();
        double step = Math.hypot(dx, dz);
        double ahead = type.flying || step < 0.005 ? 0 : (type.width / 2 + 0.2) / step;
        if (!MobType.overVoid(at.clone().add(dx * ahead, 0, dz * ahead))) {
            if (type.flying || base.isOnGround()) {
                home = at;
            }
            return;
        }
        if (home == null || home.getWorld() != at.getWorld()) {
            return;
        }
        if (type.flying && at.getY() < at.getWorld().getMinHeight()) {
            base.teleport(home, TeleportFlag.EntityState.RETAIN_PASSENGERS);
        } else if (type.flying ? target == null : base.isOnGround() && action == null) {
            Vector back = home.toVector().subtract(at.toVector());
            if (type.flying) {
                back.setY(back.getY() + 1.5);
            } else {
                back.setY(0);
            }
            if (back.lengthSquared() > 0.001) {
                base.getPathfinder().stopPathfinding();
                base.setVelocity(back.normalize().multiply(0.3));
            }
        }
    }

    /** Peleando de cerca, un volador se mantiene en el aire a su distancia, ni encima ni dentro del objetivo. */
    private void hover() {
        if (!type.flying || type.ranged() || target == null || base.isDead()
                || action != null && (action.effect() == MobType.Effect.LEAP || action.effect() == MobType.Effect.CHARGE)) {
            return;
        }
        Vector out = base.getLocation().subtract(target.getLocation()).toVector().setY(0);
        if (out.length() > standOff() + 1.5 || !base.hasLineOfSight(target)) {
            return; // aún está llegando: de eso se encarga el buscador de rutas
        }
        if (out.lengthSquared() < 0.01) {
            out = base.getLocation().getDirection().setY(0).multiply(-1);
        }
        if (out.lengthSquared() < 0.01) {
            return;
        }
        Vector move = target.getLocation().toVector().add(out.normalize().multiply(standOff()))
                .setY(target.getLocation().getY() + Math.max(0.6, type.groundOffset)).subtract(base.getLocation().toVector()).multiply(0.2);
        if (move.length() > 0.4) {
            move.normalize().multiply(0.4);
        }
        base.getPathfinder().stopPathfinding();
        base.setVelocity(move);
    }

    private void wander() {
        if (--wanderCooldown > 0) {
            return;
        }
        ThreadLocalRandom random = ThreadLocalRandom.current();
        wanderCooldown = random.nextInt(80, 220);
        if (type.ticks("idle2") > 0 && random.nextInt(3) == 0) {
            base.getPathfinder().stopPathfinding();
            model.play("idle2", false);
            return;
        }
        Location to = base.getLocation().add(random.nextDouble(-8, 8), type.flying ? random.nextDouble(-1.5, 2) : 0, random.nextDouble(-8, 8));
        if (to.isChunkLoaded() && !MobType.overVoid(to)) {
            base.getPathfinder().moveTo(to, 0.7);
        }
        if (random.nextInt(4) == 0) {
            sound(type.ambientSound, 0.7f);
        }
    }

    /** La habilidad que encaja a esa distancia; si encajan las dos, una al azar. */
    private Action chooseSpecial(double distance) {
        boolean first = fits(type.special, distance);
        if (type.second != null && fits(type.second, distance) && (!first || ThreadLocalRandom.current().nextBoolean())) {
            return type.second;
        }
        return first ? type.special : null;
    }

    private boolean fits(Action special, double distance) {
        return switch (special.effect()) {
            case BLINK -> distance > 3 && distance < 16;
            case MELEE, HEAVY, POISON -> distance <= reach();
            case PROJECTILE -> distance > 1 && distance < 16;
            case LEAP -> distance > 2.5 && distance < 9;
            case CHARGE -> distance > 3 && distance < reach() + CHARGE_SPEED * chargeTicks() * 0.85;
            case SLAM -> distance <= reach() + 1.2;
            case SPIN -> distance <= reach() + 0.6;
            case ROAR -> distance < 7;
            case BREATH -> distance < 7;
            case SUMMON -> distance < 18 && type.summon != null && livingMinions() < MAX_MINIONS;
        };
    }

    /** La carrera va desde el primer tercio de la animación hasta el golpe. */
    private int chargeTicks() {
        return type.special.hitTick() - type.special.hitTick() / 3 + 1;
    }

    /** A qué distancia se planta un volador: los grandes necesitan sitio para la cabeza, sin salirse de su alcance. */
    private double standOff() {
        return Math.max(type.width / 2 + 1, Math.min(type.width * 1.3, 1.1 + type.width * 0.85));
    }

    private double reach() {
        return 1.1 + type.width * 0.35;
    }

    // ------------------------------------------------------------------ acciones

    private void begin(Action next) {
        action = next;
        actionTick = 0;
        chargeHit = false;
        actionLength = Math.max(next.hitTick() + 1, Math.round(type.model.animations().get(next.animation()).length() * 20));
        base.getPathfinder().stopPathfinding();
        model.play(next.animation(), false);
        if (next != type.attack && next != type.attack2) {
            sound(type.ambientSound, 1.2f);
        }
    }

    private void runAction() {
        actionTick++;
        int hit = action.hitTick();
        if (target != null && target.isValid()) {
            base.lookAt(target);
            int launch = Math.max(1, hit - 9);
            if (action.effect() == MobType.Effect.LEAP && actionTick == launch) {
                leap(hit - launch);
            } else if (action.effect() == MobType.Effect.CHARGE && actionTick >= hit / 3 && actionTick <= hit && !chargeHit) {
                charge();
            } else if (action.effect() == MobType.Effect.BLINK && actionTick == Math.max(1, hit - 4)) {
                blink();
            } else if (action.effect() == MobType.Effect.BREATH && actionTick > hit && actionTick <= hit + 12) {
                breathe();
            }
            if (actionTick == hit) {
                strike();
            }
        }
        if (actionTick >= actionLength) {
            action = null;
        }
    }

    private void strike() {
        switch (action.effect()) {
            case MELEE -> {
                if (distance(target) <= reach() + 0.7) {
                    hurt(target, type.damage);
                }
            }
            case HEAVY, POISON, BLINK -> {
                if (distance(target) <= reach() + 0.7) {
                    hurt(target, type.damage * 1.4);
                    if (action.effect() == MobType.Effect.POISON) {
                        target.addPotionEffect(new PotionEffect(PotionEffectType.POISON, 80, 0));
                    }
                }
            }
            case PROJECTILE -> shoot();
            case LEAP -> area(reach() + 0.6, type.damage * 1.25, 0.35);
            case SLAM -> {
                area(3 + type.width * 0.6, type.damage * 1.2, 0.55);
                shockwave(3 + type.width * 0.6);
            }
            case SPIN -> {
                area(reach() + 1.3, type.damage, 0.3);
                base.getWorld().spawnParticle(Particle.SWEEP_ATTACK, base.getLocation().add(0, type.height * 0.5, 0), 6, 1.2, 0.3, 1.2, 0);
                playAt(Sound.ENTITY_PLAYER_ATTACK_SWEEP, 0.8f);
            }
            case CHARGE, BREATH -> { }
            case ROAR -> roar();
            case SUMMON -> summon();
        }
    }

    private void hurt(LivingEntity victim, double amount) {
        victim.damage(amount, base);
        touch(victim);
        if (type.particle == Particle.FLAME) {
            victim.setFireTicks(Math.max(victim.getFireTicks(), 50));
        } else if (type.particle == Particle.SNOWFLAKE) {
            victim.addPotionEffect(new PotionEffect(PotionEffectType.SLOWNESS, 50, 1));
        }
    }

    /** Lo que deja un golpe o un proyectil además del daño. */
    void touch(LivingEntity victim) {
        if (type.levitate) {
            victim.addPotionEffect(new PotionEffect(PotionEffectType.LEVITATION, 30, 1));
        }
    }

    /** Reaparece pegado al objetivo: a su espalda si hay sitio, si no a un lado o enfrente. */
    private void blink() {
        Vector away = target.getLocation().getDirection().setY(0);
        if (away.lengthSquared() < 0.01) {
            return;
        }
        away.normalize().multiply(-(type.width / 2 + 1.1));
        for (int i = 0; i < 4; i++) {
            Location to = target.getLocation().add(away.clone().rotateAroundY(Math.PI / 2 * (i == 2 ? 3 : i == 3 ? 2 : i)));
            if (!type.fits(to) || !type.flying && !MobType.floorBelow(to, 3)) {
                continue;
            }
            to.setDirection(target.getLocation().subtract(to).toVector());
            poof();
            base.teleport(to, TeleportFlag.EntityState.RETAIN_PASSENGERS);
            poof();
            return;
        }
    }

    private void poof() {
        base.getWorld().spawnParticle(Particle.REVERSE_PORTAL, base.getLocation().add(0, type.height / 2, 0), 40,
                type.width * 0.4, type.height * 0.3, type.width * 0.4, 0.05);
        playAt(Sound.ENTITY_ENDERMAN_TELEPORT, 0.8f);
    }

    /** Daña a los jugadores cercanos y al objetivo actual; nunca a otros mobs 3D. */
    private List<LivingEntity> area(double radius, double amount, double lift) {
        List<LivingEntity> hit = new ArrayList<>();
        for (LivingEntity e : base.getLocation().getNearbyLivingEntities(radius + 1)) {
            if ((e == target || e instanceof Player) && attackable(e) && distance(e) <= radius) {
                hit.add(e);
                if (amount > 0) {
                    hurt(e, amount);
                }
                Vector push = e.getLocation().subtract(base.getLocation()).toVector().setY(0);
                if (push.lengthSquared() > 0.01) {
                    e.setVelocity(push.normalize().multiply(0.6).setY(lift));
                }
            }
        }
        return hit;
    }

    private void leap(int ticks) {
        Vector to = target.getLocation().subtract(base.getLocation()).toVector();
        double flat = Math.max(0, Math.hypot(to.getX(), to.getZ()) - type.width / 2 - 0.4);
        Vector v = to.clone().setY(0);
        if (v.lengthSquared() > 0.01) {
            // Cuánto avanza por cada unidad de impulso: el aire frena 0.91 por tick y el despegue, desde el suelo, 0.546.
            double takeOff = type.flying ? 0.91 : 0.546;
            double travel = 1 + takeOff * (1 - Math.pow(0.91, ticks - 1)) / 0.09;
            v.normalize();
            boolean safe = type.flying || MobType.floorBelow(base.getLocation().add(v.clone().multiply(flat)), 6);
            v.multiply(safe ? Math.min(2.4, flat / travel) : 0); // al borde del vacío salta en el sitio
        }
        v.setY(type.flying ? Math.clamp(to.getY() * 0.12, -0.5, 0.5) : 0.04 * ticks + Math.clamp(to.getY() * 0.08, 0, 0.4));
        base.setVelocity(v);
    }

    private void charge() {
        Vector to = target.getLocation().subtract(base.getLocation()).toVector();
        if (distance(target) <= reach()) {
            chargeHit = true;
            hurt(target, type.damage * 1.5);
            target.setVelocity(to.setY(0).normalize().multiply(1.1).setY(0.45));
            if (type.fuse) { // embestida con dinamita: revienta sin romper bloques
                area(3.5, type.damage, 0.6);
                base.getWorld().spawnParticle(Particle.EXPLOSION_EMITTER, base.getLocation().add(0, 1, 0), 1);
                playAt(Sound.ENTITY_GENERIC_EXPLODE, 1);
            } else {
                playAt(Sound.ENTITY_PLAYER_ATTACK_KNOCKBACK, 0.7f);
            }
            return;
        }
        double y = base.getVelocity().getY();
        if (!type.flying && !MobType.floorBelow(base.getLocation().add(to.clone().setY(0).normalize().multiply(type.width / 2 + 1)), 5)) {
            base.setVelocity(new Vector(0, y, 0)); // frena antes de caerse al vacío
            return;
        }
        base.setVelocity(to.setY(0).normalize().multiply(CHARGE_SPEED).setY(type.flying ? 0 : y));
        base.getWorld().spawnParticle(Particle.CLOUD, base.getLocation(), 2, 0.3, 0.05, 0.3, 0.01);
    }

    private void shockwave(double radius) {
        World world = base.getWorld();
        Material ground = base.getLocation().subtract(0, 0.4, 0).getBlock().getType();
        if (ground.isBlock() && !ground.isAir()) {
            for (int i = 0; i < 24; i++) {
                double a = Math.PI * i / 12;
                world.spawnParticle(Particle.BLOCK, base.getLocation().add(Math.cos(a) * radius * 0.7, 0.2, Math.sin(a) * radius * 0.7),
                        5, 0.3, 0.1, 0.3, ground.createBlockData());
            }
        }
        playAt(Sound.ENTITY_GENERIC_EXPLODE, 1.1f);
    }

    private void roar() {
        for (LivingEntity e : area(7, 0, 0.3)) {
            e.addPotionEffect(new PotionEffect(PotionEffectType.SLOWNESS, 60, 1));
            e.addPotionEffect(new PotionEffect(PotionEffectType.WEAKNESS, 100, 0));
        }
        base.addPotionEffect(new PotionEffect(PotionEffectType.SPEED, 100, 1, false, false));
        base.getWorld().spawnParticle(Particle.SONIC_BOOM, base.getLocation().add(0, type.height * 0.8, 0), 1);
        playAt(Sound.ENTITY_RAVAGER_ROAR, 0.9f);
    }

    private void breathe() {
        Location mouth = base.getLocation().add(0, type.height * 0.7, 0);
        Vector dir = target.getEyeLocation().subtract(mouth).toVector().normalize();
        mouth.add(dir.clone().multiply(type.width * 0.6 + 0.5));
        Particle p = type.particle == null ? Particle.CLOUD : type.particle;
        for (int i = 1; i <= 7; i++) {
            base.getWorld().spawnParticle(p, mouth.clone().add(dir.clone().multiply(i)), 4, i * 0.09, i * 0.09, i * 0.09, 0.02);
        }
        if (actionTick % 4 == 0 && distance(target) < 7.5 && base.hasLineOfSight(target)) {
            hurt(target, type.damage * 0.5);
        }
    }

    private void shoot() {
        Location from = base.getLocation().add(0, type.height * 0.75, 0);
        Vector to = target.getLocation().add(0, target.getHeight() * 0.6, 0).subtract(from).toVector();
        double flat = Math.hypot(to.getX(), to.getZ());
        Class<? extends Projectile> kind = switch (type.projectile) {
            case ARROW -> Arrow.class;
            case TRIDENT -> Trident.class;
            default -> Snowball.class;
        };
        double power = kind == Snowball.class ? 1.25 : 1.6;
        double gravity = kind == Snowball.class ? 0.03 : 0.05;
        double time = flat / power;
        Vector v = to.clone().setY(0);
        if (v.lengthSquared() > 0.01) {
            v.normalize().multiply(power);
        }
        v.setY(to.getY() / Math.max(1, time) + gravity * time / 2);
        base.getWorld().spawn(from.add(v.clone().normalize().multiply(type.width * 0.5)), kind, p -> {
            p.setShooter(base);
            p.setPersistent(false);
            p.setVelocity(v);
            p.getPersistentDataContainer().set(MobManager.DAMAGE_KEY, PersistentDataType.DOUBLE, type.damage);
            if (p instanceof Snowball s) {
                s.setItem(new ItemStack(type.projectile));
                if (type.fuse) {
                    p.getPersistentDataContainer().set(MobManager.FUSE_KEY, PersistentDataType.BYTE, (byte) 1);
                }
            } else if (p instanceof AbstractArrow a) {
                a.setPickupStatus(AbstractArrow.PickupStatus.DISALLOWED);
            }
        });
        playAt(kind == Arrow.class ? Sound.ENTITY_ARROW_SHOOT : Sound.ENTITY_SNOWBALL_THROW, 0.8f);
    }

    private void summon() {
        ThreadLocalRandom random = ThreadLocalRandom.current();
        for (int i = 0; i < 2 && livingMinions() < MAX_MINIONS; i++) {
            // Un volador puede estar sobre el vacío: sus refuerzos salen junto al objetivo.
            Location center = type.flying ? target.getLocation() : base.getLocation();
            Location at = center.clone().add(random.nextDouble(-2.5, 2.5), 0.2, random.nextDouble(-2.5, 2.5));
            if (!at.getBlock().isPassable() || !MobType.floorBelow(at, 4)) {
                at = center;
            }
            ModelMob minion = manager.spawn(type.summon, at, null);
            if (minion == null) {
                return;
            }
            minion.target = target;
            minions.add(minion.base.getUniqueId());
            base.getWorld().spawnParticle(Particle.POOF, at.add(0, 0.6, 0), 14, 0.4, 0.5, 0.4, 0.03);
        }
        playAt(Sound.ENTITY_EVOKER_PREPARE_SUMMON, 1);
    }

    private int livingMinions() {
        minions.removeIf(id -> !manager.isAlive(id));
        return minions.size();
    }

    // ------------------------------------------------------------------ sucesos

    void onHurt(LivingEntity attacker) {
        hurtTicks = 5;
        model.setHurt(true);
        model.flinch();
        sound(type.hurtSound, 1);
        if (showcase == null && attacker != null && attacker != base && attackable(attacker) && manager.find(attacker) == null) {
            target = attacker;
        }
    }

    void onDeath() {
        action = null;
        model.play("death", true);
        if (type.flying) {
            // La animación cae desde la altura normal de vuelo; se corrige para que acabe en el suelo de verdad.
            base.setGravity(false);
            base.setVelocity(new Vector());
            var floor = base.getWorld().rayTraceBlocks(base.getLocation(), new Vector(0, -1, 0), 12, FluidCollisionMode.NEVER, true);
            double above = floor == null ? type.groundOffset : base.getY() - floor.getHitPosition().getY();
            model.dropBy(above - type.groundOffset);
        }
        sound(type.deathSound, 1);
        if (bar != null) {
            bar.progress(0);
        }
    }

    boolean playAnimation(String name) {
        return model.play(name, false);
    }

    void remove() {
        model.remove();
        if (bar != null) {
            for (Player p : List.copyOf(manager.onlinePlayers())) {
                p.hideBossBar(bar);
            }
        }
    }

    private void updateBar() {
        var max = base.getAttribute(Attribute.MAX_HEALTH);
        bar.progress((float) Math.clamp(max == null ? 1 : base.getHealth() / max.getValue(), 0, 1));
        for (Player p : manager.onlinePlayers()) {
            if (p.getWorld() == base.getWorld() && p.getLocation().distanceSquared(base.getLocation()) < 32 * 32 && !base.isDead()) {
                p.showBossBar(bar);
            } else {
                p.hideBossBar(bar);
            }
        }
    }

    // ------------------------------------------------------------------ utilidades

    /** Distancia horizontal entre las dos hitbox; si no están a la misma altura, cuenta también el hueco vertical. */
    private double distance(LivingEntity e) {
        double flat = Math.hypot(e.getX() - base.getX(), e.getZ() - base.getZ()) - (base.getWidth() + e.getWidth()) / 2;
        double gap = Math.max(0, Math.max(e.getY() - (base.getY() + base.getHeight()), base.getY() - (e.getY() + e.getHeight())));
        return Math.max(0, flat) + gap;
    }

    private float yawTo(Location to) {
        return (float) Math.toDegrees(Math.atan2(-(to.getX() - base.getX()), to.getZ() - base.getZ()));
    }

    private static float wrap(float degrees) {
        float d = degrees % 360;
        return d >= 180 ? d - 360 : d < -180 ? d + 360 : d;
    }

    private void sound(Sound sound, float volume) {
        if (sound != null) {
            // Los grandes suenan más graves.
            base.getWorld().playSound(base.getLocation(), sound, org.bukkit.SoundCategory.HOSTILE, volume,
                    (float) Math.clamp(1.5 - type.height * 0.25, 0.6, 1.4));
        }
    }

    private void playAt(Sound sound, float pitch) {
        base.getWorld().playSound(base.getLocation(), sound, org.bukkit.SoundCategory.HOSTILE, 1, pitch);
    }

    static NamespacedKey key(String name) {
        return new NamespacedKey("modelos3d", name);
    }
}
