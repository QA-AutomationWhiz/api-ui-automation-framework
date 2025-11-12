import logging
import pytest

@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    logging.basicConfig(
        filename='logs/test_run.log',
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )