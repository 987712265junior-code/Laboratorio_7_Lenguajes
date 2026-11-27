from primos import es_primo


def test_numero_primo():
    assert es_primo(7) == True


def test_numero_no_primo():
    assert es_primo(8) == False


def test_numero_uno():
    assert es_primo(1) == False