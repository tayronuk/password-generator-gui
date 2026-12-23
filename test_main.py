import pytest

import main


@pytest.mark.parametrize("length", [8, 16, 64])
def test_length_and_groups(length):
    for _ in range(300):
        password = main.generate(length)
        assert len(password) == length
        for group in (main.LOWER, main.UPPER, main.DIGITS, main.SYMBOLS):
            assert set(password) & set(group)


def test_groups_can_be_turned_off():
    password = main.generate(64, upper=False, digits=False, symbols=False)
    assert set(password) <= set(main.LOWER)


def test_passwords_differ():
    assert len({main.generate(16) for _ in range(1000)}) == 1000


def test_too_short():
    with pytest.raises(ValueError):
        main.generate(3)


def test_strength():
    assert main.strength(8, False, False, False) == (37, "weak")
    assert main.strength(16)[1] == "strong"
