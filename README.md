# Rastreador AIS simulado

Genera y filtra mensajes AIS simulados de buques cercanos. Proyecto educativo de práctica de Carlos Destrades (nonenine6534), con datos ficticios (MMSI y posiciones de ejemplo).

## Problema que resuelve

En AIS llegan mensajes repetidos del mismo buque y datos que envejecen. Quedarse con todo ensucia la pantalla y un dato viejo puede mostrar un buque donde ya no está. Este rastreador guarda **solo el mensaje más reciente por MMSI** y filtra por **distancia real (haversine en millas náuticas)** y por **frescura del dato**.

## Cómo ejecutarlo

```bash
python3 main.py
python3 test_main.py
```

Sin dependencias externas (solo biblioteca estándar de Python).

## Ejemplo

```text
Buques cercanos (radio 10 millas, dato de hace <=10 min):
- Buque Alfa (MMSI 111000001): 1.63 millas, 8.5 nudos, rumbo 90°
- Buque Bravo (MMSI 111000002): 9.61 millas, 0.0 nudos, rumbo 0°
```

En la demo, Charlie queda fuera por dato de hace 30 minutos y un segundo mensaje de Alfa, más antiguo, no reemplaza al primero.

## Mejora del 2026-12-30

- Mensajes AIS con MMSI, posición, velocidad y rumbo sobre el fondo y antigüedad, con validación de rangos.
- Deduplicación por MMSI (gana el más reciente) y filtro por radio + frescura, ordenado por distancia.
- `test_main.py` con 3 pruebas: distancia haversine, deduplicación y filtros/validación.
