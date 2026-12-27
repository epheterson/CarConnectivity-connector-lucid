"""No test needs the network: CarConnectivity asks a time server how far off the clock is when it starts."""
import pytest


@pytest.fixture(autouse=True)
def _no_ntp(monkeypatch):
    monkeypatch.setattr("carconnectivity.carconnectivity.ntp_time_delta", lambda: None)
