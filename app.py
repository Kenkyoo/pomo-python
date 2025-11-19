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
