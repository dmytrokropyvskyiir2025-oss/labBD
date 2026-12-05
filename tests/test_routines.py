import pytest
from sqlalchemy import text

from my_project import create_app
from my_project.utils.extensions import db


@pytest.fixture(scope="module")
def app():
    return create_app()


@pytest.fixture(scope="module")
def client(app):
    with app.test_client() as c:
        yield c


@pytest.fixture(autouse=True)
def cleanup(app):
    yield
    with app.app_context():
        for (name,) in db.session.execute(text("SHOW TABLES LIKE 'amenities\\_2%'")).fetchall():
            db.session.execute(text(f"DROP TABLE `{name}`"))
        db.session.execute(text(
            "DELETE FROM property_amenities WHERE amenity_id IN "
            "(SELECT amenity_id FROM amenities WHERE name LIKE 'Noname%' OR name LIKE 'Lab5Test%')"))
        db.session.execute(text("DELETE FROM amenities WHERE name LIKE 'Noname%' OR name LIKE 'Lab5Test%'"))
        db.session.execute(text("DELETE FROM inspections WHERE inspector_name LIKE 'Lab5Test%'"))
        db.session.commit()


def test_price_stat_function(client):
    values = {k: client.get(f"/api/routines/price-stat?kind={k}").get_json()["value"]
              for k in ("MAX", "MIN", "SUM", "AVG")}
    assert values["MAX"] == 320.0 and values["MIN"] == 45.0 and values["SUM"] == 1775.0
    assert round(values["AVG"], 2) == 147.92
    assert client.get("/api/routines/price-stat?kind=XX").status_code == 400
    assert client.get("/api/routines/price-stat").status_code == 400


def test_insert_amenity_procedure(client):
    r = client.post("/api/routines/amenities", json={"name": "Lab5Test Sauna"})
    assert r.status_code == 201 and r.get_json()["name"] == "Lab5Test Sauna"
    assert client.post("/api/routines/amenities", json={"name": "Lab5Test Sauna"}).status_code == 409
    assert client.post("/api/routines/amenities", json={"name": "  "}).status_code == 400
    assert client.post("/api/routines/amenities", json={}).status_code == 400


def test_link_procedure_many_to_many(client):
    client.post("/api/routines/amenities", json={"name": "Lab5Test Sauna"})
    body = {"property_title": "Duomo penthouse", "amenity_name": "Lab5Test Sauna"}
    r = client.post("/api/routines/property-amenities", json=body)
    assert r.status_code == 201 and r.get_json()["property_id"] == 7
    assert client.post("/api/routines/property-amenities", json=body).status_code == 409
    assert client.post("/api/routines/property-amenities",
                       json={"property_title": "Nope", "amenity_name": "Wi-Fi"}).status_code == 400
    names = [a["name"] for a in client.get("/api/properties/7/amenities").get_json()]
    assert "Lab5Test Sauna" in names


def test_noname_package(client):
    first = client.post("/api/routines/noname-amenities").get_json()
    assert [a["name"] for a in first] == [f"Noname{i}" for i in range(1, 11)]
    second = client.post("/api/routines/noname-amenities").get_json()
    assert [a["name"] for a in second] == [f"Noname{i}" for i in range(11, 21)]


def test_cursor_procedure_creates_tables(client, app):
    total = len(client.get("/api/amenities").get_json())
    results = [client.post("/api/routines/split-amenities").get_json() for _ in range(2)]
    for r in results:
        assert r["rows_a"] + r["rows_b"] == total
    assert len({r["table_a"] for r in results} | {r["table_b"] for r in results}) == 4
    with app.app_context():
        for r in results:
            for key in ("table_a", "table_b"):
                assert db.session.execute(text(f"SELECT COUNT(*) FROM `{r[key]}`")).scalar() >= 0


def test_inspections_integrity_triggers(client):
    ok = {"property_id": 1, "inspector_name": "Lab5Test Ivan", "code": "A12345XY", "score": 8}
    r = client.post("/api/inspections", json=ok)
    assert r.status_code == 201
    iid = r.get_json()["inspection_id"]
    assert client.post("/api/inspections", json={**ok, "property_id": 999}).status_code == 400
    assert client.patch(f"/api/inspections/{iid}", json={"property_id": 999}).status_code == 400
    assert client.get("/api/properties/1/inspections").get_json()
    assert client.delete("/api/properties/5").status_code == 409
    assert client.delete(f"/api/inspections/{iid}").status_code == 200


def test_inspection_code_format_trigger(client):
    base = {"property_id": 1, "inspector_name": "Lab5Test Olga", "score": 5}
    for bad in ("a12345XY", "B12345XY", "A1234XY", "A12345X1", "A12345XYZ"):
        assert client.post("/api/inspections", json={**base, "code": bad}).status_code == 400, bad
    for good in ("A12345XY", "M00000zz", "Z99999Qq"):
        r = client.post("/api/inspections", json={**base, "code": good})
        assert r.status_code == 201, good


def test_user_phone_trigger(client):
    new = {"email": "lab5.user@example.com", "password_hash": "h", "first_name": "L", "last_name": "T"}
    assert client.post("/api/users", json={**new, "phone": "+380500000500"}).status_code == 400
    assert client.patch("/api/users/1", json={"phone": "+380501110100"}).status_code == 400
    assert client.get("/api/users/1").get_json()["phone"] == "+380501110001"


def test_payouts_delete_forbidden(client):
    r = client.delete("/api/payouts/1")
    assert r.status_code == 409 and "forbidden" in r.get_json()["error"]
    assert client.get("/api/payouts/1").status_code == 200
