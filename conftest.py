"""Starts the practice app on a free port and resets it before every test.

--build faulty  the app with the faults left in (this is the default)
--build fixed   the same app with the faults repaired
"""
import threading

import pytest
from werkzeug.serving import make_server

import app as practice


def pytest_addoption(parser):
    parser.addoption("--build", choices=["faulty", "fixed"], default="faulty")


def pytest_report_header(config):
    return f"practice app build: {config.getoption('--build')}"


@pytest.fixture(scope="session")
def base_url():
    server = make_server("127.0.0.1", 0, practice.app, threaded=True)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


@pytest.fixture(autouse=True)
def clean_start(request):
    practice.reset(request.config.getoption("--build"))
