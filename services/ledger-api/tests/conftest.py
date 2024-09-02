import os
import pytest

os.environ.setdefault("JWT_SECRET", "test-token-not-a-real-secret")
os.environ.setdefault("STRIPE_SECRET_KEY", "sk_test_dummy")


@pytest.fixture
def customer():
    return {"id": "cus_test_001", "name": "Jane Doe", "email": "jane.doe@example.com", "phone": "555-0100"}
