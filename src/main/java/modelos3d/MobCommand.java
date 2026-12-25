package modelos3d;

import java.util.ArrayList;
import java.util.Collection;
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
            case "lista" -> list(sender, args);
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
            reply(sender, "Uso: /m3d spawn <mob|familia|todos> [cantidad] [jugador]");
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
        String id = args[1].toLowerCase(Locale.ROOT);
        Collection<String> group = id.equals("todos") ? mobs.ids() : mobs.families().get(id);
        if (group != null) {
            surround(p.getLocation(), group);
            reply(sender, group.size() + " mobs a tu alrededor. ¡Suerte!");
            return;
        }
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

    /** Anillos alrededor del jugador, con sitio de sobra para cada mob. */
    private void surround(Location center, Collection<String> ids) {
        List<String> left = new ArrayList<>(ids);
        for (double radius = 12; !left.isEmpty(); radius += 5) {
            List<String> ring = left.subList(0, Math.min(left.size(), (int) (Math.PI * 2 * radius / 4)));
            for (int i = 0; i < ring.size(); i++) {
                double angle = Math.PI * 2 * i / ring.size();
                mobs.spawn(ring.get(i), ground(center.clone().add(Math.cos(angle) * radius, 0, Math.sin(angle) * radius)), null);
            }
            ring.clear();
        }
    }

    /** Todos los mobs, o los de una familia, en filas, quietos y repitiendo una animación. */
    private void gallery(CommandSender sender, String[] args) {
        String animation = args.length > 1 ? args[1].toLowerCase(Locale.ROOT) : "auto";
        if (!animation.equals("auto") && !ANIMATIONS.contains(animation)) {
            reply(sender, "Animaciones: auto, " + String.join(", ", ANIMATIONS));
            return;
        }
        List<String> family = args.length > 2 ? mobs.families().get(args[2].toLowerCase(Locale.ROOT)) : null;
        Player p = player(sender, args, family == null ? 2 : 3);
        if (p == null) {
            return;
        }
        Collection<String> ids = family == null ? mobs.ids() : family;
        int columns = family == null ? 20 : 5;
        double far = 0;
        int i = 0;
        for (String id : ids) {
            Location at = p.getLocation().add((i % columns - (columns - 1) / 2.0) * GALLERY_SPACING, 0,
                    8 + i / columns * GALLERY_SPACING * 1.4);
            far = Math.max(far, at.distance(p.getLocation()));
            at.setYaw(180);
            at.setPitch(0);
            mobs.spawn(id, at, animation);
            i++;
        }
        reply(sender, "Galería lista hacia el sur. Se quita desde aquí con /m3d borrar " + ((int) far + 5) + ".");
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

    /** Sin familia enseña las familias; con ella, sus mobs. */
    private void list(CommandSender sender, String[] args) {
        String name = args.length > 1 ? args[1].toLowerCase(Locale.ROOT) : null;
        if (name == null) {
            sender.sendMessage(links(mobs.ids().size() + " mobs en " + mobs.families().size() + " familias: ",
                    mobs.families().keySet(), "/m3d lista ", "Clic para ver sus mobs"));
        } else if (mobs.families().containsKey(name)) {
            sender.sendMessage(links(name + ": ", mobs.families().get(name), "/m3d spawn ", "Clic para aparecerlo"));
        } else {
            reply(sender, "No existe la familia «" + name + "». Mira /m3d lista.");
        }
    }

    private static Component links(String title, Collection<String> names, String command, String hint) {
        Component line = Component.text(title, NamedTextColor.GOLD);
        for (String n : names) {
            line = line.append(Component.text(n, NamedTextColor.GREEN).clickEvent(ClickEvent.suggestCommand(command + n))
                    .hoverEvent(HoverEvent.showText(Component.text(hint)))).append(Component.text("  "));
        }
        return line;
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
                    options.addAll(mobs.families().keySet());
                    options.addAll(mobs.ids());
                }
                case "galeria" -> {
                    options.add("auto");
                    options.addAll(ANIMATIONS);
                }
                case "anim" -> options.addAll(ANIMATIONS);
                case "lista" -> options.addAll(mobs.families().keySet());
                case "borrar" -> options.addAll(List.of("20", "100", "todos"));
                case "pack" -> Bukkit.getOnlinePlayers().forEach(p -> options.add(p.getName()));
                default -> { }
            }
        } else if (args.length == 3 && args[0].equalsIgnoreCase("galeria")) {
            options.addAll(mobs.families().keySet());
        }
        String prefix = args[args.length - 1].toLowerCase(Locale.ROOT);
        return Stream.of(options).flatMap(List::stream).filter(o -> o.toLowerCase(Locale.ROOT).startsWith(prefix)).toList();
    }
}
