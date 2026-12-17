package api;

import static io.restassured.RestAssured.given;
import static io.restassured.module.jsv.JsonSchemaValidator.matchesJsonSchemaInClasspath;
import static org.hamcrest.Matchers.equalTo;

import io.restassured.RestAssured;
import io.restassured.http.ContentType;
import io.restassured.response.Response;
import java.util.Map;
import org.testng.annotations.*;

public class UserApiTest {
    private final MockServer server = new MockServer();

    @BeforeClass
    public void setUp() throws Exception { RestAssured.baseURI = server.start(); }

    @AfterClass(alwaysRun = true)
    public void tearDown() { server.stop(); }

    private Response create(Object body) {
        return given().contentType(ContentType.JSON).body(body).post("/users");
    }

    @Test
    public void createsAndFetchesUser() {
        int id = create(Map.of("name", "Asha", "age", 25)).then().statusCode(201)
                .body(matchesJsonSchemaInClasspath("user-schema.json"))
                .extract().path("id");
        given().get("/users/" + id).then().statusCode(200).body("name", equalTo("Asha"));
    }

    @DataProvider
    public Object[][] boundaries() {
        return new Object[][] {
            {"A", 18, 201}, {"A", 60, 201}, {"A", 17, 400}, {"A", 61, 400},
            {"x".repeat(50), 30, 201}, {"x".repeat(51), 30, 400}, {"", 30, 400}
        };
    }

    @Test(dataProvider = "boundaries")
    public void checksBoundaries(String name, int age, int status) {
        create(Map.of("name", name, "age", age)).then().statusCode(status);
    }

    @Test
    public void rejectsMissingAndMalformed() {
        create(Map.of("name", "A")).then().statusCode(400);
        create("{bad json").then().statusCode(400);
    }

    @Test
    public void unknownUserIs404() {
        given().get("/users/9999").then().statusCode(404).body("error", equalTo("not found"));
    }
}
