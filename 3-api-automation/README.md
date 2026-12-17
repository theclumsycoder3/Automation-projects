# API Test Automation

REST API tests in Java with REST Assured and TestNG, run against a small local mock Users API.

## What it tests
- Creating and fetching a user
- Boundary values for name length (1 to 50) and age (18 to 60)
- Missing fields and malformed JSON
- Unknown user (404)
- Response schema validation

## Run
Needs JDK 17+ and Maven.

```bash
mvn test
```

Reports are written to `target/surefire-reports`.

## Layout
- `src/test/java/api/MockServer.java`: the API under test
- `src/test/java/api/UserApiTest.java`: test cases
- `src/test/resources/user-schema.json`: response schema
- `postman/collection.json`: separate smoke check against the public JSONPlaceholder API
