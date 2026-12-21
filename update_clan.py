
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

# ==========================================
# VALIDAR CONFIGURACION
# ==========================================

if not API_KEY:
    raise RuntimeError(
        "No se encontro el secreto SUPERCELL_API_KEY en GitHub."
    )

# Codificar la etiqueta para la URL.
encoded_tag = quote(CLAN_TAG, safe="")

API_URL = BASE_URL + encoded_tag

print("Consultando API de Clash of Clans...")
print("Clan:", CLAN_TAG)
print("URL:", API_URL)

# ==========================================
# CREAR SOLICITUD
# ==========================================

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
# CONSULTAR API Y GUARDAR DATOS
# ==========================================

try:
    with urllib.request.urlopen(request, timeout=30) as response:

        response_data = response.read().decode("utf-8")

        clan_data = json.loads(response_data)

    # Comprobar que la respuesta corresponde al clan.
    if clan_data.get("tag", "").upper() != CLAN_TAG.upper():
        raise ValueError(
            "La API respondio, pero la etiqueta del clan no coincide."
        )

    # Guardar los datos para publicarlos en GitHub Pages.
    with open("clan.json", "w", encoding="utf-8") as file:
        json.dump(
            clan_data,
            file,
            ensure_ascii=False,
            indent=2
        )

    print("--------------------------------")
    print("CONEXION EXITOSA")
    print("--------------------------------")
    print("Clan:", clan_data.get("name"))
    print("Etiqueta:", clan_data.get("tag"))
    print("Nivel:", clan_data.get("clanLevel"))
    print("Trofeos:", clan_data.get("clanPoints"))
    print("Miembros:", clan_data.get("members"))
    print("Archivo clan.json generado.")

# ==========================================
# MOSTRAR ERRORES
# ==========================================

except urllib.error.HTTPError as error:

    print("--------------------------------")
    print("ERROR HTTP:", error.code)
    print("Descripcion:", error.reason)

    error_body = error.read().decode(
        "utf-8",
        errors="replace"
    )

    print("Respuesta del servidor:")
    print(error_body if error_body else "(Respuesta vacia)")

    raise

except urllib.error.URLError as error:

    print("ERROR DE CONEXION:")
    print(error.reason)

    raise

except json.JSONDecodeError:

    print("ERROR: El servidor no devolvio JSON valido.")

    raise

