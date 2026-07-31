import pytest

#fixture for setup and teardown at the module level

@pytest.fixture(scope="module")
def setup():
    print("setup_module: start DB connection")

    yield
    print("teardown_module: close DB connection")

@pytest.fixture(scope="function")
def before_each_function():
    print("establish the DB connection and iOS connection")

    yield
    print("teardown: close DB and iOS connections")

#def test_logout(setup, before_each_function):
#    print("Executing test_logout")

@pytest.mark.usefixtures("setup", "before_each_function")
def test_logout():
    print("Executing test_logout")