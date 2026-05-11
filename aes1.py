from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

def cifrar_aes(texto_plano):
    clave = get_random_bytes(16)
    cipher = AES.new(clave, AES.MODE_EAX)
    nonce = cipher.nonce
    # Aquí se crea la variable DENTRO de la función
    texto_cifrado, tag = cipher.encrypt_and_digest(texto_plano.encode('utf-8'))
    return texto_cifrado, clave, nonce

# --- ESTA ES LA PARTE QUE DEBES CORREGIR ---
mensaje_clinica = "Registro Medico: Juan Felipe con buena salud."

# Debes asignar los resultados de la función a variables nuevas:
texto_cifrado, mi_clave, mi_nonce = cifrar_aes(mensaje_clinica)

# Ahora sí puedes imprimirlas:
print("--- PRUEBA CLÍNICA SALUD Y VIDA (AES) ---")
print(f"Texto cifrado (Hex): {texto_cifrado.hex()}")
print(f"Clave (Hex): {mi_clave.hex()}")