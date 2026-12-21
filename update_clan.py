
import json
import os
import urllib.request
import urllib.error
from urllib.parse import quote

# ==========================================
# CONFIGURACION
# ==========================================

API_KEY = os.environ.get("SUPERCELL_API_KEY")
CLAN_TAG = "#2CJ9COJPQ"
BASE_URL = "https://cocproxy.royaleapi.dev/v1/clans/"

if not API_KEY:
    raise RuntimeError(
        "No se encontro el secreto SUPERCELL_API_KEY en GitHub."
    )

# ==========================================
# PREPARAR SOLICITUD
# ==========================================

encoded_tag = quote(CLAN_TAG, safe="")
API_URL = BASE_URL + encoded_tag

print("Consultando API de Clash of Clans...")
print("Clan:", CLAN_TAG)

request = urllib.request.Request(
    API_URL,
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Accept": "application/json",
        "User-Agent": "GoldenBoys-ClanWebsite/1.0"
    },
    method="GET"
)

# ==========================================
# CONSULTAR API
# ==========================================

try:
    with urllib.request.urlopen(request, timeout=30) as response:
        clan_data = json.loads(
            response.read().decode("utf-8")
        )

    # Comprobar que recibimos un objeto JSON.
    if not isinstance(clan_data, dict):
        raise ValueError("La API no devolvio un objeto JSON valido.")

    # Comprobar que existen los datos principales.
    if not clan_data.get("name"):
        raise ValueError(
            "La respuesta no contiene el nombre del clan."
        )

    # ==========================================
    # GUARDAR DATOS
    # ==========================================

    with open("clan.json", "w", encoding="utf-8") as file:
        json.dump(
            clan_data,
            file,
            ensure_ascii=False,
            indent=2
        )

    print("--------------------------------")
    print("ACTUALIZACION EXITOSA")
    print("--------------------------------")
    print("Clan:", clan_data.get("name"))
    print("Etiqueta:", clan_data.get("tag"))
    print("Nivel:", clan_data.get("clanLevel"))
    print("Trofeos:", clan_data.get("clanPoints"))
    print("Miembros:", clan_data.get("members"))
    print("Archivo clan.json generado correctamente.")

except urllib.error.HTTPError as error:
    print("ERROR HTTP:", error.code)
    print(error.read().decode("utf-8", errors="replace"))
    raise

except urllib.error.URLError as error:
    print("ERROR DE CONEXION:", error.reason)
    raise

except json.JSONDecodeError:
    print("ERROR: La respuesta no contiene JSON valido.")
    raise
