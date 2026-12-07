import unittest
from fastapi.testclient import TestClient
from server import app
class V05(unittest.TestCase):
    def test_speaking_disabled(self):
        self.assertEqual(TestClient(app).post('/api/ai/speaking').status_code,503)
    def test_vision_disabled(self):
        self.assertEqual(TestClient(app).post('/api/ai/vision').status_code,503)
