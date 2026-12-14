from utilitarios import data
import threading
from time import sleep

print(data.DiaHorario.dia())
print(data.DiaHorario.data())
print(data.DiaHorario.horario())
suico = threading.Thread(target=data.DiaHorario.relogio, daemon=True)
suico.start()

for c in range(0,333):
    print(f"{c+1} Ovelhinha zZzZzZz")
    sleep(15)

