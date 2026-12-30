from main import MensajeAIS, Rastreador, distancia_millas


def test_distancia():
    assert distancia_millas(23.14, -82.36, 23.14, -82.36) == 0
    # 1 grado de latitud son unas 60 millas náuticas.
    assert 59 < distancia_millas(23.0, -82.0, 24.0, -82.0) < 61


def test_solo_el_mas_reciente_por_mmsi():
    r = Rastreador()
    assert r.recibir(MensajeAIS("1", "Alfa", 23.16, -82.34, 8, 90, 1))
    assert not r.recibir(MensajeAIS("1", "Alfa", 23.10, -82.40, 8, 80, 5))
    assert r.mensajes["1"].lat == 23.16
    assert r.recibir(MensajeAIS("1", "Alfa", 23.17, -82.33, 8, 90, 0))


def test_filtro_radio_y_frescura_y_validacion():
    r = Rastreador()
    r.recibir(MensajeAIS("1", "Cerca", 23.15, -82.35, 5, 0, 1))
    r.recibir(MensajeAIS("2", "Viejo", 23.15, -82.35, 5, 0, 30))
    r.recibir(MensajeAIS("3", "Lejos", 24.14, -82.36, 5, 0, 1))
    nombres = [m.nombre for _, m in r.cercanos(23.14, -82.36)]
    assert nombres == ["Cerca"]
    try:
        MensajeAIS("4", "Mal", 91, 0, 5, 0)
        assert False
    except ValueError:
        pass


if __name__ == "__main__":
    test_distancia()
    test_solo_el_mas_reciente_por_mmsi()
    test_filtro_radio_y_frescura_y_validacion()
    print("OK 3 pruebas")
