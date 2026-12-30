"""Rastreador AIS simulado: mensajes de buques cercanos (datos ficticios).

Cada mensaje trae MMSI, nombre, posición, velocidad sobre el fondo (nudos),
rumbo sobre el fondo (grados) y antigüedad en minutos. El rastreador se
queda con el mensaje más reciente por MMSI y filtra por distancia y frescura.
"""
import math
from dataclasses import dataclass, field

RADIO_TIERRA_MILLAS = 3440.065


def distancia_millas(lat1, lon1, lat2, lon2):
    """Distancia haversine en millas náuticas entre dos posiciones."""
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dlon / 2) ** 2
    return 2 * RADIO_TIERRA_MILLAS * math.asin(math.sqrt(a))


@dataclass
class MensajeAIS:
    mmsi: str
    nombre: str
    lat: float
    lon: float
    velocidad: float  # nudos
    rumbo: float      # grados
    antiguedad_min: float = 0.0

    def __post_init__(self):
        if not (-90 <= self.lat <= 90 and -180 <= self.lon <= 180):
            raise ValueError("posición fuera de rango")
        if self.velocidad < 0 or self.antiguedad_min < 0:
            raise ValueError("velocidad/antigüedad no pueden ser negativas")
        self.rumbo %= 360


@dataclass
class Rastreador:
    mensajes: dict = field(default_factory=dict)  # mmsi -> MensajeAIS

    def recibir(self, mensaje):
        """Guarda el mensaje solo si es más reciente que el ya conocido."""
        actual = self.mensajes.get(mensaje.mmsi)
        if actual is None or mensaje.antiguedad_min < actual.antiguedad_min:
            self.mensajes[mensaje.mmsi] = mensaje
            return True
        return False

    def cercanos(self, lat, lon, radio_millas=10.0, max_antiguedad_min=10.0):
        """Buques dentro del radio y con dato fresco, ordenados por distancia."""
        resultado = []
        for m in self.mensajes.values():
            d = distancia_millas(lat, lon, m.lat, m.lon)
            if d <= radio_millas and m.antiguedad_min <= max_antiguedad_min:
                resultado.append((d, m))
        return sorted(resultado, key=lambda par: par[0])


def demo():
    # Posición propia ficticia frente a La Habana.
    lat, lon = 23.14, -82.36
    r = Rastreador()
    r.recibir(MensajeAIS("111000001", "Buque Alfa", 23.16, -82.34, 8.5, 90, 1))
    r.recibir(MensajeAIS("111000002", "Buque Bravo", 23.30, -82.36, 0.0, 0, 2))
    r.recibir(MensajeAIS("111000003", "Buque Charlie", 23.15, -82.35, 12.0, 270, 30))
    r.recibir(MensajeAIS("111000001", "Buque Alfa", 23.10, -82.40, 8.0, 80, 5))
    print("Buques cercanos (radio 10 millas, dato de hace <=10 min):")
    for d, m in r.cercanos(lat, lon):
        print(f"- {m.nombre} (MMSI {m.mmsi}): {d:.2f} millas, "
              f"{m.velocidad} nudos, rumbo {m.rumbo:.0f}°")
    print("Charlie queda fuera por dato viejo (30 min); el segundo mensaje de")
    print("Alfa, más antiguo, no reemplaza al primero.")
    return r


if __name__ == "__main__":
    demo()
