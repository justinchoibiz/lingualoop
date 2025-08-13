import pytest
from lingualoop_backend.config import get_settings

def test_settings_api_prefix():
    s = get_settings()
    assert s.api_prefix.startswith("/api/")
