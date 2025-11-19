# Pomodoro en Terminal con Python

Script simple ejecutado desde la terminal. Permite fijar el tiempo de trabajo y descanso usando argumentos.

## 🖥️ Características

* Funciona directamente desde la terminal.
* Muestra un temporizador en segundos.
* Permite personalizar tiempos de trabajo y descanso.

## 🚀 Uso

Ejecuta el script así:

```bash
python3 pomodoro.py 25 5
```

El primer número es **trabajo (minutos)** y el segundo es **descanso (minutos)**.

## 📚 Código principal

```python
import sys
import time

t = int(sys.argv[1]) * 60
b = int(sys.argv[2]) * 60

while True:
    print(f"Start ({t // 60} min)")
    for i in range(t):
        print(f"Time: {i}s", end="\r", flush=True)
        time.sleep(1)

    print("stop")
    print(f"pause ({b // 60} min)")

    for i in range(b):
        print(f"Time: {i}s", end="\r", flush=True)
        time.sleep(1)
```

## 📄 Licencia

Libre para usar y modificar.
