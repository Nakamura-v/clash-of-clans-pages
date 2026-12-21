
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
        "No se encontro el secreto SUPERCELL_API_KEY."
    )

encoded_tag = quote(CLAN_TAG, safe="")

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Accept": "application/json",
    "User-Agent": "GoldenBoys-ClanWebsite/1.0"
}


# ==========================================
# FUNCION PARA CONSULTAR LA API
# ==========================================

def get_api_data(endpoint, optional=False):

    url = BASE_URL + encoded_tag + endpoint

    request = urllib.request.Request(
        url,
        headers=HEADERS,
        method="GET"
    )

    try:

        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(
                response.read().decode("utf-8")
            )

    except urllib.error.HTTPError as error:

        if optional:

            print(
                f"AVISO: No se pudo consultar {endpoint}. "
                f"HTTP {error.code}"
            )

            return None

        raise

    except urllib.error.URLError as error:

        if optional:

            print(
                f"AVISO: Error de conexion en {endpoint}: "
                f"{error.reason}"
            )

            return None

        raise


# ==========================================
# FUNCION PARA GUARDAR JSON
# ==========================================

def save_json(filename, data):

    with open(filename, "w", encoding="utf-8") as file:

        json.dump(
            data,
            file,
            ensure_ascii=False,
            indent=2
        )

    print(f"Archivo generado: {filename}")


# ==========================================
# INFORMACION DEL CLAN
# ==========================================

print("Consultando informacion de GOLDEN BOYS...")

clan_data = get_api_data("")

if not isinstance(clan_data, dict) or not clan_data.get("name"):

    raise RuntimeError(
        "La API no devolvio informacion valida del clan."
    )

save_json("clan.json", clan_data)

print("Clan:", clan_data.get("name"))
print("Nivel:", clan_data.get("clanLevel"))
print("Miembros:", clan_data.get("members"))


# ==========================================
# GUERRA ACTUAL
# ==========================================

print("\nConsultando guerra actual...")

war_data = get_api_data("/currentwar", optional=True)

if war_data is None:

    war_data = {
        "state": "UNAVAILABLE",
        "message": "No se pudo consultar la guerra."
    }

elif not isinstance(war_data, dict):

    war_data = {
        "state": "UNAVAILABLE",
        "message": "Respuesta de guerra no valida."
    }

save_json("war.json", war_data)

print("Estado de guerra:", war_data.get("state", "UNKNOWN"))


# ==========================================
# HISTORIAL DE GUERRAS
# ==========================================

print("\nConsultando historial de guerras...")

warlog_data = get_api_data(
    "/warlog?limit=10",
    optional=True
)

if warlog_data is None:

    warlog_data = {
        "items": [],
        "unavailable": True
    }

elif isinstance(warlog_data, list):

    warlog_data = {
        "items": warlog_data
    }

elif not isinstance(warlog_data, dict):

    warlog_data = {
        "items": [],
        "unavailable": True
    }

save_json("warlog.json", warlog_data)


# ==========================================
# RESUMEN
# ==========================================

print("\n================================")
print("ACTUALIZACION COMPLETADA")
print("================================")
print("Clan:", clan_data.get("name"))
print("Guerra:", war_data.get("state"))
print(
    "Guerras en historial:",
    len(warlog_data.get("items", []))
)
print("================================")

