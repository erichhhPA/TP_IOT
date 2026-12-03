import time
import requests

# Troque pela URL do Render quando publicar na nuvem
API_URL = "http://127.0.0.1:8000"
DEVICE_ID = "esp32-teste-bancada"

TEXT_TO_MORSE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
    "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
    "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
    "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
    "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
    "Z": "--..", "0": "-----", "1": ".----", "2": "..---",
    "3": "...--", "4": "....-", "5": ".....", "6": "-....",
    "7": "--...", "8": "---..", "9": "----."
}


def simular_envio_frase(frase: str):
    print(f"\n--- Simulando envio da frase: '{frase}' ---")
    for char in frase.upper():
        if char == " ":
            payload = {"device_id": DEVICE_ID, "type": "space"}
            res = requests.post(f"{API_URL}/morse", json=payload).json()
            print(f"[ESPAÇO] -> Buffer atual: '{res['current_buffer']}'")
        elif char in TEXT_TO_MORSE:
            morse_code = TEXT_TO_MORSE[char]
            payload = {
                "device_id": DEVICE_ID,
                "type": "letter",
                "morse": morse_code
            }
            res = requests.post(f"{API_URL}/morse", json=payload).json()
            print(f"Enviado '{morse_code}' ({char}) -> Buffer atual: '{res['current_buffer']}'")
        time.sleep(0.5)  # Simula o intervalo humano entre letras

    # Envia comando de fim de frase
    res = requests.post(f"{API_URL}/morse", json={"device_id": DEVICE_ID, "type": "commit"}).json()
    print(f"[FINALIZADO] Frase registrada: '{res['final_phrase']}'")


if __name__ == "__main__":
    simular_envio_frase("estou testando essa jossa aqui")
    print("\nConsultando histórico na API:")
    print(requests.get(f"{API_URL}/phrases").json())