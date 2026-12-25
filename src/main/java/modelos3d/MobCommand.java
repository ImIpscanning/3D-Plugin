package modelos3d;

import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.stream.Stream;
import modelos3d.engine.MobManager;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.event.ClickEvent;
import net.kyori.adventure.text.event.HoverEvent;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Bukkit;
import org.bukkit.Location;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.command.TabExecutor;
import org.bukkit.entity.Player;

/** /m3d: aparecer, exponer, animar y borrar mobs. Desde la consola se indica el jugador al final. */
final class MobCommand implements TabExecutor {

    private static final List<String> SUBCOMMANDS = List.of("spawn", "galeria", "anim", "lista", "borrar", "pack", "recargar");
    private static final List<String> ANIMATIONS = List.of("idle", "walk", "attack", "special", "death");
    private static final int MAX_AT_ONCE = 50;
    private static final int GALLERY_COLUMNS = 10;
    private static final double GALLERY_SPACING = 5;

    private final Modelos3D plugin;
    private final MobManager mobs;

    MobCommand(Modelos3D plugin, MobManager mobs) {
        this.plugin = plugin;
        this.mobs = mobs;
    }

    @Override
    public boolean onCommand(CommandSender sender, Command command, String label, String[] args) {
        String sub = args.length == 0 ? "" : args[0].toLowerCase(Locale.ROOT);
        switch (sub) {
            case "spawn" -> spawn(sender, args);
            case "galeria" -> gallery(sender, args);
            case "anim" -> animate(sender, args);
            case "lista" -> list(sender);
            case "borrar" -> clear(sender, args);
            case "pack" -> {
                Player p = player(sender, args, 1);
                if (p != null) {
                    reply(sender, plugin.sendPack(p) ? "Pack enviado a " + p.getName() + "." : "El servidor del pack está apagado.");
                }
            }
            case "recargar" -> {
                plugin.reload();
                reply(sender, mobs.ids().size() + " mobs recargados.");
            }
            default -> {
                return false;
            }
        }
        return true;
    }

    private void spawn(CommandSender sender, String[] args) {
        if (args.length < 2) {
            reply(sender, "Uso: /m3d spawn <mob|todos> [cantidad] [jugador]");
            return;
        }
        Player p = player(sender, args, 3);
        if (p == null) {
            return;
        }
        int amount = args.length > 2 ? integer(args[2], 1) : 1;
        if (amount < 1 || amount > MAX_AT_ONCE) {
            reply(sender, "La cantidad va de 1 a " + MAX_AT_ONCE + ".");
            return;
        }
        if (args[1].equalsIgnoreCase("todos")) {
            int i = 0;
            for (String id : mobs.ids()) {
                double angle = Math.PI * 2 * i / mobs.ids().size();
                double radius = 16 + i % 3 * 5;
                mobs.spawn(id, ground(p.getLocation().add(Math.cos(angle) * radius, 0, Math.sin(angle) * radius)), null);
                i++;
            }
            reply(sender, i + " mobs a tu alrededor. ¡Suerte!");
            return;
        }
        String id = args[1].toLowerCase(Locale.ROOT);
        if (!mobs.ids().contains(id)) {
            reply(sender, "No existe el mob «" + id + "». Mira /m3d lista.");
            return;
        }
        Location front = p.getLocation();
        front.setPitch(0);
        front.add(front.getDirection().multiply(4));
        for (int i = 0; i < amount; i++) {
            Location at = front.clone().add(i % 5 * 1.5 - Math.min(amount - 1, 4) * 0.75, 0, i / 5 * 1.5);
            at.setYaw(p.getYaw() + 180);
            mobs.spawn(id, ground(at), null);
        }
        reply(sender, "Aparece " + id + (amount > 1 ? " x" + amount : "") + ".");
    }

    /** Todos los mobs en fila, quietos y repitiendo una animación. */
    private void gallery(CommandSender sender, String[] args) {
        String animation = args.length > 1 ? args[1].toLowerCase(Locale.ROOT) : "auto";
        if (!animation.equals("auto") && !ANIMATIONS.contains(animation)) {
            reply(sender, "Animaciones: auto, " + String.join(", ", ANIMATIONS));
            return;
        }
        Player p = player(sender, args, 2);
        if (p == null) {
            return;
        }
        int i = 0;
        for (String id : mobs.ids()) {
            Location at = p.getLocation().add((i % GALLERY_COLUMNS - (GALLERY_COLUMNS - 1) / 2.0) * GALLERY_SPACING, 0,
                    8 + i / GALLERY_COLUMNS * GALLERY_SPACING * 1.4);
            at.setYaw(180);
            at.setPitch(0);
            mobs.spawn(id, at, animation);
            i++;
        }
        reply(sender, "Galería lista hacia el sur. Se quita con /m3d borrar 100.");
    }

    private void animate(CommandSender sender, String[] args) {
        if (args.length < 2 || !ANIMATIONS.contains(args[1].toLowerCase(Locale.ROOT))) {
            reply(sender, "Uso: /m3d anim <" + String.join("|", ANIMATIONS) + "> [jugador]");
            return;
        }
        Player p = player(sender, args, 2);
        if (p != null) {
            reply(sender, mobs.animateNear(p.getLocation(), 16, args[1].toLowerCase(Locale.ROOT)) + " mobs animados.");
        }
    }

    private void list(CommandSender sender) {
        Component line = Component.text(mobs.ids().size() + " mobs: ", NamedTextColor.GOLD);
        for (String id : mobs.ids()) {
            line = line.append(Component.text(id, NamedTextColor.GREEN).clickEvent(ClickEvent.suggestCommand("/m3d spawn " + id))
                    .hoverEvent(HoverEvent.showText(Component.text("Clic para aparecerlo")))).append(Component.text("  "));
        }
        sender.sendMessage(line);
    }

    private void clear(CommandSender sender, String[] args) {
        if (args.length > 1 && args[1].equalsIgnoreCase("todos")) {
            reply(sender, mobs.clear(null, 0) + " mobs borrados.");
            return;
        }
        int radius = args.length > 1 ? integer(args[1], -1) : 20;
        if (radius < 1) {
            reply(sender, "Uso: /m3d borrar [radio|todos] [jugador]");
            return;
        }
        Player p = player(sender, args, 2);
        if (p != null) {
            reply(sender, mobs.clear(p.getLocation(), radius) + " mobs borrados.");
        }
    }

    /** Busca suelo cerca de esa altura para no enterrar al mob ni soltarlo desde muy alto. */
    private static Location ground(Location at) {
        for (int dy = 3; dy >= -6; dy--) {
            Location l = at.clone().add(0, dy, 0);
            if (l.getBlock().isPassable() && !l.clone().subtract(0, 1, 0).getBlock().isPassable()) {
                l.setY(l.getBlockY());
                return l;
            }
        }
        return at;
    }

    private static Player player(CommandSender sender, String[] args, int index) {
        Player p = args.length > index ? Bukkit.getPlayerExact(args[index]) : sender instanceof Player self ? self : null;
        if (p == null) {
            reply(sender, args.length > index ? "No está conectado: " + args[index] : "Desde la consola indica un jugador al final.");
        }
        return p;
    }

    private static int integer(String text, int def) {
        try {
            return Integer.parseInt(text);
        } catch (NumberFormatException e) {
            return def;
        }
    }

    private static void reply(CommandSender sender, String text) {
        sender.sendMessage(Component.text(text, NamedTextColor.YELLOW));
    }

    @Override
    public List<String> onTabComplete(CommandSender sender, Command command, String alias, String[] args) {
        List<String> options = new ArrayList<>();
        if (args.length == 1) {
            options.addAll(SUBCOMMANDS);
        } else if (args.length == 2) {
            switch (args[0].toLowerCase(Locale.ROOT)) {
                case "spawn" -> {
                    options.add("todos");
                    options.addAll(mobs.ids());
                }
                case "galeria" -> {
                    options.add("auto");
                    options.addAll(ANIMATIONS);
                }
                case "anim" -> options.addAll(ANIMATIONS);
                case "borrar" -> options.addAll(List.of("20", "100", "todos"));
                case "pack" -> Bukkit.getOnlinePlayers().forEach(p -> options.add(p.getName()));
                default -> { }
            }
        }
        String prefix = args[args.length - 1].toLowerCase(Locale.ROOT);
        return Stream.of(options).flatMap(List::stream).filter(o -> o.toLowerCase(Locale.ROOT).startsWith(prefix)).toList();
    }
}
