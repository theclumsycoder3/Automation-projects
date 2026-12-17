package api;

import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;
import io.restassured.path.json.JsonPath;
import java.io.IOException;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

/** Small local Users API under test: POST /users, GET /users/{id}. Name 1-50 chars, age 18-60. */
public class MockServer {
    private final Map<Integer, String> users = new ConcurrentHashMap<>();
    private HttpServer server;
    private int nextId = 1;

    public String start() throws IOException {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/users", this::handle);
        server.start();
        return "http://127.0.0.1:" + server.getAddress().getPort();
    }

    public void stop() { server.stop(0); }

    private void handle(HttpExchange ex) throws IOException {
        String path = ex.getRequestURI().getPath();
        if (ex.getRequestMethod().equals("POST") && path.equals("/users")) {
            String body = new String(ex.getRequestBody().readAllBytes(), StandardCharsets.UTF_8);
            try {
                JsonPath json = new JsonPath(body);
                Object name = json.get("name");
                Object age = json.get("age");
                if (!(name instanceof String s) || s.isBlank() || s.length() > 50
                        || !(age instanceof Integer a) || a < 18 || a > 60) {
                    send(ex, 400, "{\"error\":\"invalid name or age\"}");
                    return;
                }
                int id = nextId++;
                String safe = s.replace("\\", "\\\\").replace("\"", "\\\"");
                String user = "{\"id\":" + id + ",\"name\":\"" + safe + "\",\"age\":" + a + "}";
                users.put(id, user);
                send(ex, 201, user);
            } catch (Exception e) {
                send(ex, 400, "{\"error\":\"malformed JSON\"}");
            }
        } else if (ex.getRequestMethod().equals("GET") && path.matches("/users/\\d{1,9}")) {
            String user = users.get(Integer.parseInt(path.substring(7)));
            send(ex, user == null ? 404 : 200, user == null ? "{\"error\":\"not found\"}" : user);
        } else {
            send(ex, 404, "{\"error\":\"not found\"}");
        }
    }

    private void send(HttpExchange ex, int status, String body) throws IOException {
        byte[] bytes = body.getBytes(StandardCharsets.UTF_8);
        ex.getResponseHeaders().set("Content-Type", "application/json");
        ex.sendResponseHeaders(status, bytes.length);
        ex.getResponseBody().write(bytes);
        ex.close();
    }
}
