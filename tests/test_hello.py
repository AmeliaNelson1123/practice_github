from src.hello import add, greet


def test_greet():
    assert greet("Alice") == "Hello, Alice!"
    assert greet("Lab") == "Hello, Lab!"


def test_add():
    assert add(1, 2) == 3
    assert add(0, 0) == 0
    assert add(-1, 1) == 0
    assert add(1.5, 2.5) == 4.0
