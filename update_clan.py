
import json
import os
import urllib.request
import urllib.error

API_KEY = os.environ["SUPERCELL_API_KEY"]

CLAN_TAG = "%232CJ9COJPQ"
API_URL = (
    "https://cocproxy.royaleapi.dev"
    f"/v1/clans/{CLAN_PAGES}"
)

request = urllib.request.Request(
    API_URL,
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "auth": API_KEY,
        "Accept": "application/json"
    }
)

try:
    with urllib.request.urlopen(request, timeout=30) as response:
        clan_data = json.loads(response.read().decode("utf-8"))

    with open("clan.json", "w", encoding="utf-8") as file:
        json.dump(
            clan_data,
            file,
            ensure_ascii=False,
            indent=2
        )

    print("Datos del clan actualizados correctamente.")
    print("Clan:", clan_data.get("name"))
    print("Miembros:", clan_data.get("members"))

except urllib.error.HTTPError as error:
    print("Error HTTP:", error.code)
    print("Respuesta del servidor:", error.read().decode("utf-8", errors="replace"))
    raise
