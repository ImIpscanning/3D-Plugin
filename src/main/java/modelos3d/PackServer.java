package modelos3d;

import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.InetSocketAddress;
import java.net.URI;
import java.util.UUID;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import modelos3d.model.PackBuilder.Pack;
import net.kyori.adventure.resource.ResourcePackInfo;
import net.kyori.adventure.resource.ResourcePackRequest;
import net.kyori.adventure.text.minimessage.MiniMessage;
import org.bukkit.configuration.ConfigurationSection;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.player.PlayerJoinEvent;

/** Sirve el resource pack por HTTP y se lo ofrece a los jugadores. */
final class PackServer implements Listener {

    /** Fijo, para que un pack nuevo reemplace al anterior en vez de sumarse. */
    private static final UUID PACK_ID = UUID.nameUUIDFromBytes("modelos3d".getBytes(java.nio.charset.StandardCharsets.UTF_8));

    private final ConfigurationSection config;
    private final HttpServer server;
    private final ExecutorService executor = Executors.newVirtualThreadPerTaskExecutor();
    private volatile Pack pack;

    PackServer(ConfigurationSection config, Pack pack) throws IOException {
        this.config = config;
        this.pack = pack;
        server = HttpServer.create(new InetSocketAddress(config.getInt("port", 8163)), 0);
        server.createContext("/", exchange -> {
            try (exchange) {
                Pack current = this.pack;
                if (!exchange.getRequestURI().getPath().equals("/" + current.sha1() + ".zip")) {
                    exchange.sendResponseHeaders(404, -1);
                    return;
                }
                exchange.getResponseHeaders().set("Content-Type", "application/zip");
                exchange.sendResponseHeaders(200, current.data().length);
                exchange.getResponseBody().write(current.data());
            }
        });
        server.setExecutor(executor);
        server.start();
    }

    void update(Pack pack) {
        this.pack = pack;
    }

    @EventHandler
    public void onJoin(PlayerJoinEvent event) {
        send(event.getPlayer());
    }

    void send(Player player) {
        Pack current = pack;
        player.sendResourcePacks(ResourcePackRequest.resourcePackRequest()
                .packs(ResourcePackInfo.resourcePackInfo(PACK_ID, URI.create(address(player) + "/" + current.sha1() + ".zip"), current.sha1()))
                .prompt(MiniMessage.miniMessage().deserialize(config.getString("prompt", "")))
                .required(config.getBoolean("required"))
                .replace(false)
                .build());
    }

    private String address(Player player) {
        String url = config.getString("url", "auto");
        if (!url.equalsIgnoreCase("auto")) {
            return url.replaceAll("/+$", "");
        }
        InetSocketAddress used = player.getVirtualHost();
        String host = used == null ? "127.0.0.1" : used.getHostString();
        return "http://" + (host.contains(":") ? "[" + host + "]" : host) + ":" + server.getAddress().getPort();
    }

    void stop() {
        server.stop(0);
        executor.shutdownNow();
    }
}
