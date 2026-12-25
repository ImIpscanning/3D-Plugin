package modelos3d.engine;

import com.destroystokyo.paper.event.entity.EntityAddToWorldEvent;
import com.destroystokyo.paper.event.entity.EntityRemoveFromWorldEvent;
import org.bukkit.entity.Entity;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.Player;
import org.bukkit.entity.Projectile;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.EntityDamageByEntityEvent;
import org.bukkit.event.entity.EntityDamageEvent;
import org.bukkit.event.entity.EntityDeathEvent;
import org.bukkit.event.entity.EntityPickupItemEvent;
import org.bukkit.event.entity.EntityTargetEvent;
import org.bukkit.event.entity.ProjectileHitEvent;
import org.bukkit.event.player.PlayerInteractEntityEvent;
import org.bukkit.persistence.PersistentDataType;

/** Conecta los sucesos del juego con los mobs 3D. */
public final class MobListener implements Listener {

    private final MobManager manager;

    public MobListener(MobManager manager) {
        this.manager = manager;
    }

    @EventHandler
    public void onAdd(EntityAddToWorldEvent event) {
        manager.queue(event.getEntity());
    }

    @EventHandler
    public void onRemove(EntityRemoveFromWorldEvent event) {
        manager.queueRemoval(event.getEntity());
    }

    @EventHandler(priority = EventPriority.LOW, ignoreCancelled = true)
    public void onHit(EntityDamageByEntityEvent event) {
        if (!(event.getDamager() instanceof Projectile projectile)) {
            return;
        }
        Double damage = projectile.getPersistentDataContainer().get(MobManager.DAMAGE_KEY, PersistentDataType.DOUBLE);
        if (damage == null) {
            return;
        }
        if (manager.find(event.getEntity()) != null) {
            event.setCancelled(true);
        } else {
            event.setDamage(damage);
            ModelMob shooter = projectile.getShooter() instanceof Entity e ? manager.find(e) : null;
            if (shooter != null && event.getEntity() instanceof LivingEntity victim) {
                shooter.touch(victim);
            }
        }
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onDamage(EntityDamageEvent event) {
        ModelMob mob = manager.find(event.getEntity());
        if (mob == null) {
            return;
        }
        Entity source = event.getDamageSource().getCausingEntity();
        mob.onHurt(source instanceof LivingEntity living ? living : null);
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onDeath(EntityDeathEvent event) {
        ModelMob mob = manager.find(event.getEntity());
        if (mob != null) {
            mob.onDeath();
        }
    }

    /** Sin esto un jefe soltaría el botín del mob vanilla que lleva debajo. */
    @EventHandler(priority = EventPriority.LOW)
    public void onLoot(EntityDeathEvent event) {
        ModelMob mob = manager.find(event.getEntity());
        if (mob != null) {
            event.getDrops().clear();
            event.setDroppedExp((int) Math.ceil(mob.type.health / 5));
        }
    }

    @EventHandler(ignoreCancelled = true)
    public void onProjectile(ProjectileHitEvent event) {
        Projectile p = event.getEntity();
        Double damage = p.getPersistentDataContainer().get(MobManager.DAMAGE_KEY, PersistentDataType.DOUBLE);
        if (damage == null) {
            return;
        }
        if (event.getHitEntity() != null && manager.find(event.getHitEntity()) != null) {
            event.setCancelled(true);
            return;
        }
        if (p.getPersistentDataContainer().has(MobManager.FUSE_KEY)) {
            // Potencia fija y sin romper bloques: el daño lo pone la explosión.
            p.getWorld().createExplosion(p.getLocation(), 1.8f, false, false, p.getShooter() instanceof Entity e ? e : null);
        }
    }

    /** El mob base no debe elegir objetivos por su cuenta. */
    @EventHandler(ignoreCancelled = true)
    public void onTarget(EntityTargetEvent event) {
        if (event.getTarget() != null && manager.find(event.getEntity()) != null) {
            event.setCancelled(true);
        }
    }

    @EventHandler(ignoreCancelled = true)
    public void onPickup(EntityPickupItemEvent event) {
        if (!(event.getEntity() instanceof Player) && manager.find(event.getEntity()) != null) {
            event.setCancelled(true);
        }
    }

    /** Ni domar al lobo ni reparar al gólem que hay debajo del modelo. */
    @EventHandler(ignoreCancelled = true)
    public void onInteract(PlayerInteractEntityEvent event) {
        if (manager.find(event.getRightClicked()) != null) {
            event.setCancelled(true);
        }
    }
}
