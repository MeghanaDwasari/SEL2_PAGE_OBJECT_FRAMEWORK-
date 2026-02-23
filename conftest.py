import pytest
from selenium import webdriver
from src.config import Config

def pytest_addoption(parser):
    parser.addoption("--env", action="store", default="dev")

@pytest.fixture(scope="session")
def config(request):
    env = request.config.getoption("--env")
    return Config(env)

@pytest.fixture
def driver(config):
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(config.base_url)
    yield driver
    driver.quit()