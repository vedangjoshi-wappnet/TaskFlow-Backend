import pytest
from datetime import datetime, timezone
from httpx import ASGITransport, AsyncClient
from unittest.mock import AsyncMock, MagicMock, patch

from taskflow_backend.main import app
from taskflow_backend.db.database import get_db
from taskflow_backend.models.user import User
from taskflow_backend.core.enums.user import UserStatus

@pytest.fixture
def mock_db_session():
    return AsyncMock()

@pytest.fixture
def client(mock_db_session):
    async def override_get_db():
        yield mock_db_session

    app.dependency_overrides[get_db] = override_get_db
    transport = ASGITransport(app=app)
    client = AsyncClient(transport=transport, base_url="http://test")
    yield client
    app.dependency_overrides.clear()

@pytest.mark.asyncio
async def test_register_user_success(client, mock_db_session):
    now = datetime.now(timezone.utc)
    mock_user = User(
        id=1,
        first_name="Jane",
        last_name="Doe",
        email="jane.doe@example.com",
        password="hashed_secret_password",
        status=UserStatus.ACTIVE.value,
        created_at=now,
        updated_at=now,
    )
    
    with patch("taskflow_backend.api.dependencies.UserRepository") as mock_repo_cls:
        mock_repo = MagicMock()
        mock_repo.get_by_email = AsyncMock(return_value=None)
        mock_repo.create = AsyncMock(return_value=mock_user)
        mock_repo_cls.return_value = mock_repo

        payload = {
            "first_name": "Jane",
            "last_name": "Doe",
            "email": "jane.doe@example.com",
            "password": "SecurePassword123!"
        }

        response = await client.post("/api/v1/auth/register", json=payload)

        assert response.status_code == 201
        data = response.json()

        assert data["success"] is True
        assert data["message"] == "User registered successfully."
        assert data["error"] is None
        assert data["data"]["id"] == 1
        assert data["data"]["first_name"] == "Jane"
        assert data["data"]["last_name"] == "Doe"
        assert data["data"]["email"] == "jane.doe@example.com"
        assert "password" not in data["data"]

@pytest.mark.asyncio
async def test_register_user_i18n_hindi(client, mock_db_session):
    now = datetime.now(timezone.utc)
    mock_user = User(
        id=2,
        first_name="Rahul",
        last_name="Sharma",
        email="rahul.sharma@example.com",
        password="hashed_secret_password",
        status=UserStatus.ACTIVE.value,
        created_at=now,
        updated_at=now,
    )

    with patch("taskflow_backend.api.dependencies.UserRepository") as mock_repo_cls:
        mock_repo = MagicMock()
        mock_repo.get_by_email = AsyncMock(return_value=None)
        mock_repo.create = AsyncMock(return_value=mock_user)
        mock_repo_cls.return_value = mock_repo

        payload = {
            "first_name": "Rahul",
            "last_name": "Sharma",
            "email": "rahul.sharma@example.com",
            "password": "SecurePassword123!"
        }

        response = await client.post(
            "/api/v1/auth/register",
            json=payload,
            headers={"Accept-Language": "hi"}
        )

        assert response.status_code == 201
        data = response.json()

        assert data["success"] is True
        assert data["message"] == "उपयोगकर्ता सफलतापूर्वक पंजीकृत हो गया।"

@pytest.mark.asyncio
async def test_register_user_duplicate_email(client):
    now = datetime.now(timezone.utc)
    existing_user = User(
        id=3,
        first_name="John",
        last_name="Smith",
        email="john.smith@example.com",
        password="hashed_password",
        status=UserStatus.ACTIVE.value,
        created_at=now,
        updated_at=now,
    )

    with patch("taskflow_backend.api.dependencies.UserRepository") as mock_repo_cls:
        mock_repo = MagicMock()
        mock_repo.get_by_email = AsyncMock(return_value=existing_user)
        mock_repo_cls.return_value = mock_repo

        payload = {
            "first_name": "John",
            "last_name": "Smith",
            "email": "john.smith@example.com",
            "password": "SecurePassword123!"
        }

        response = await client.post("/api/v1/auth/register", json=payload)

        assert response.status_code == 409
        data = response.json()

        assert data["success"] is False
        assert data["message"] == "The user with this email address is already registered."
        assert data["error"]["code"] == "USER_ALREADY_EXISTS"
        assert data["data"] is None

@pytest.mark.asyncio
async def test_register_user_validation_error(client):
    payload = {
        "first_name": "John",
        "last_name": "John",  # Same first and last name should trigger validation error
        "email": "invalid-email",
        "password": "weak"
    }

    response = await client.post("/api/v1/auth/register", json=payload)

    assert response.status_code == 422
    data = response.json()

    assert data["success"] is False
    assert data["message"] == "Validation failed"
    assert data["error"]["code"] == "VALIDATION_ERROR"
    assert len(data["error"]["details"]) > 0
