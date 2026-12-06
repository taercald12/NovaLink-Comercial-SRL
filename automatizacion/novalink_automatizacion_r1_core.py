# Autor: Rodrigo Araujo Suazo
# Matricula: 20252119
# Proyecto Final ENSA - NovaLink
# Automatizacion de redes mediante SSH

import subprocess
from pathlib import Path
from datetime import datetime

usuario = "automatizacion"
ip = "172.16.10.165"
equipo = "R1-CORE"

carpeta = Path("respaldos")
carpeta.mkdir(exist_ok=True)
fecha = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
comandos = ["terminal length 0", "show ip interface brief", "show ip route", "show ip ospf neighbor", "show running-config", "exit"]
archivo = carpeta / f"{equipo}_{fecha}.txt"
conexion = ["ssh", "-tt", "-o", "ConnectTimeout=15", "-o", "HostKeyAlgorithms=+ssh-rsa", "-o", "KexAlgorithms=+diffie-hellman-group14-sha1", f"{usuario}@{ip}"]
resultado = subprocess.run(conexion, input="\\n".join(comandos) + "\\n", stdout=subprocess.PIPE, text=True, timeout=120)
if resultado.returncode != 0 or "hostname R1-CORE" not in resultado.stdout:
    raise SystemExit("ERROR: Respaldo no verificado")
archivo.touch(mode=0o600)
archivo.chmod(0o600)
archivo.write_text(resultado.stdout)
print("[OK] Respaldo generado correctamente")
print(f"Archivo: {archivo}")
