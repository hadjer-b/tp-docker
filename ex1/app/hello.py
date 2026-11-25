import os

env = os.getenv("APP_ENV", "dev")
print(f"=== Mini Quiz Docker (Env: {env}) ===")
answer = input("Quel mot-clé Dockerfile définit l'image de base ? ")

if answer.strip().upper() == "FROM":
    print("Bravo ! Bonne réponse.")
else:
    print("Raté ! La bonne réponse est FROM.")
