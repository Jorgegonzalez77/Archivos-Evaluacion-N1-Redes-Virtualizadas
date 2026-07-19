import json

print("Librería cargada")

# Abrir el archivo JSON
with open("/home/devasc/labs/devnet-src/parsing/myfile.json", "r") as json_file:
    ourjson = json.load(json_file)

# Mostrar el token
print("Token:")
print(ourjson["access_token"])

# Mostrar el tiempo de expiración
print("Tiempo antes que caduque el token:")
print(ourjson["expires_in"], "segundos")
