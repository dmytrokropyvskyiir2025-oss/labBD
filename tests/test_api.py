import pytest

from my_project import create_app


@pytest.fixture(scope="module")
def client():
    app = create_app()
    with app.test_client() as c:
        yield c


def test_read_all_tables(client):
    for url in ("countries", "cities", "users", "user-accounts", "property-types", "amenities",
                "properties", "property-photos", "booking-requests", "payments", "payouts", "reviews"):
        r = client.get(f"/api/{url}")
        assert r.status_code == 200, url
        assert len(r.get_json()) > 0, url


def test_user_hides_password(client):
    assert "password_hash" not in client.get("/api/users/1").get_json()


def test_crud_country(client):
    r = client.post("/api/countries", json={"iso_code": "SK", "name": "Slovakia"})
    assert r.status_code == 201
    cid = r.get_json()["country_id"]
    assert client.post("/api/countries", json={"iso_code": "SK", "name": "X"}).status_code == 409
    assert client.put(f"/api/countries/{cid}", json={"name": "Slovak Republic"}).get_json()["name"] == "Slovak Republic"
    assert client.delete(f"/api/countries/{cid}").status_code == 200
    assert client.get(f"/api/countries/{cid}").status_code == 404


def test_validation(client):
    assert client.post("/api/countries", json={"name": "NoIso"}).status_code == 400
    assert client.post("/api/countries", data="x").status_code == 400
    assert client.delete("/api/countries/1").status_code == 409


def test_many_to_one(client):
    users = client.get("/api/countries/1/users").get_json()
    assert {u["country_id"] for u in users} == {1}
    data = client.get("/api/countries/with-users").get_json()
    assert all("users" in c for c in data)
    assert client.get("/api/cities/6/properties").get_json()


def test_many_to_many(client):
    assert len(client.get("/api/properties/1/amenities").get_json()) == 3
    assert client.get("/api/amenities/1/properties").get_json()
    assert all("amenities" in p for p in client.get("/api/properties/with-amenities").get_json())
    assert client.post("/api/properties/4/amenities/1").status_code == 201
    assert client.post("/api/properties/4/amenities/1").status_code == 409
    assert client.delete("/api/properties/4/amenities/1").status_code == 200


def test_booking_rules(client):
    base = {"property_id": 5, "guest_id": 7, "check_in": "2026-06-12", "check_out": "2026-06-14", "guests_count": 2}
    assert client.post("/api/booking-requests", json=base).status_code == 409
    assert client.post("/api/booking-requests", json={**base, "check_in": "2030-01-01", "check_out": "2030-01-05", "guests_count": 9}).status_code == 400
    assert client.post("/api/booking-requests", json={**base, "guest_id": 3, "check_in": "2030-01-01", "check_out": "2030-01-05"}).status_code == 400
    r = client.post("/api/booking-requests", json={**base, "check_in": "2030-01-01", "check_out": "2030-01-05"})
    assert r.status_code == 201 and r.get_json()["nightly_price"] == 180.0
    rid = r.get_json()["request_id"]
    assert client.patch(f"/api/booking-requests/{rid}", json={"status": "COMPLETED"}).status_code == 409
    assert client.patch(f"/api/booking-requests/{rid}", json={"status": "ACCEPTED"}).get_json()["responded_at"]
    assert client.get(f"/api/booking-requests/{rid}/payments").get_json() == []
    assert client.post("/api/reviews", json={"request_id": rid, "rating": 5}).status_code == 409
    assert client.patch(f"/api/booking-requests/{rid}", json={"status": "CANCELLED"}).status_code == 200
    assert client.delete(f"/api/booking-requests/{rid}").status_code == 200


def test_property_filters(client):
    r = client.get("/api/properties?city_id=6&max_price=100").get_json()
    assert [p["property_id"] for p in r] == [8]
    assert client.get("/api/properties?min_price=abc").status_code == 400
