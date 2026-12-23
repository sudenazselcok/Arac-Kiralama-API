import unittest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from database import Base
from main import app, get_db


class ApiTests(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine(
            "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
        )
        Base.metadata.create_all(self.engine)
        sessions = sessionmaker(bind=self.engine)

        def test_db():
            with sessions() as db:
                yield db

        app.dependency_overrides[get_db] = test_db
        self.client = TestClient(app)

    def tearDown(self):
        self.client.close()
        app.dependency_overrides.clear()
        self.engine.dispose()

    def test_vehicle_and_rental(self):
        response = self.client.post("/araclar", json={
            "marka": "Test", "model": "A1", "gunluk_ucret": 1200, "musait": True
        })
        self.assertEqual(response.status_code, 201)
        vehicle_id = response.json()["id"]
        result = self.client.get("/araclar", params={"search": "A1", "min_ucret": 1000})
        self.assertEqual(len(result.json()), 1)
        rental = self.client.post(f"/kirala/{vehicle_id}", json={
            "ad_soyad": "Test Kisi", "gun_sayisi": 2
        })
        self.assertEqual(rental.json()["toplam_ucret"], 2400)
        self.assertEqual(self.client.post(f"/kirala/{vehicle_id}", json={
            "ad_soyad": "Test Kisi", "gun_sayisi": 1
        }).status_code, 409)
        self.assertEqual(self.client.delete(f"/araclar/{vehicle_id}").status_code, 200)
        self.assertEqual(self.client.delete(f"/araclar/{vehicle_id}").status_code, 404)

    def test_budget_and_validation(self):
        self.assertEqual(self.client.get("/araclar/butce", params={"butce": 1000, "gun": 0}).status_code, 422)
        self.assertEqual(self.client.get("/araclar", params={"min_ucret": 200, "maks_ucret": 100}).status_code, 400)


if __name__ == "__main__":
    unittest.main()
