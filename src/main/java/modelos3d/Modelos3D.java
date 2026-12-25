package modelos3d;

import java.io.IOException;
import modelos3d.engine.MobListener;
import modelos3d.engine.MobManager;
import org.bukkit.Bukkit;
import org.bukkit.command.PluginCommand;
import org.bukkit.entity.Player;
import org.bukkit.plugin.java.JavaPlugin;

public final class Modelos3D extends JavaPlugin {

    private MobManager mobs;
    private PackServer packs;

    @Override
    public void onEnable() {
        saveDefaultConfig();
        mobs = new MobManager(this);
        mobs.load();
        getServer().getPluginManager().registerEvents(new MobListener(mobs), this);
        startPackServer();
        PluginCommand command = getCommand("modelo3d");
        if (command != null) {
            command.setExecutor(new MobCommand(this, mobs));
        }
        mobs.attachLoaded();
        Bukkit.getScheduler().runTaskTimer(this, mobs::tick, 1, 1);
        getLogger().info(mobs.ids().size() + " mobs 3D listos (pack de " + mobs.pack().data().length / 1024 + " KB).");
    }

    @Override
    public void onDisable() {
        if (mobs != null) {
            mobs.detachAll();
        }
        stopPackServer();
    }

    void reload() {
        String before = mobs.pack().sha1();
        reloadConfig();
        mobs.detachAll();
        mobs.load();
        mobs.attachLoaded();
        stopPackServer();
        startPackServer();
        if (packs != null && !before.equals(mobs.pack().sha1())) {
            Bukkit.getOnlinePlayers().forEach(packs::send);
        }
    }

    /** @return false si el servidor del pack está apagado. */
    boolean sendPack(Player player) {
        if (packs == null) {
            return false;
        }
        packs.send(player);
        return true;
    }

    private void startPackServer() {
        var section = getConfig().getConfigurationSection("pack");
        if (section == null || !section.getBoolean("enabled", true)) {
            return;
        }
        try {
            packs = new PackServer(section, mobs.pack());
            getServer().getPluginManager().registerEvents(packs, this);
        } catch (IOException e) {
            getLogger().severe("No se pudo abrir el puerto " + section.getInt("port") + " para el resource pack (" + e.getMessage()
                    + "). Los mobs funcionan, pero nadie verá los modelos: cambia pack.port en config.yml.");
        }
    }

    private void stopPackServer() {
        if (packs != null) {
            org.bukkit.event.HandlerList.unregisterAll(packs);
            packs.stop();
            packs = null;
        }
    }
}
