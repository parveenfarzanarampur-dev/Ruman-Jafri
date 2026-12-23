import json

# Config load karo
with open("config.json") as f:
    config = json.load(f)

print("Spice-Archive Started")
print("Project:", config["project"])
print("Autoswitch:", config["autoswitch"])
print("Auto Off:", config["auto_off"])
print("Ready for next step...")
