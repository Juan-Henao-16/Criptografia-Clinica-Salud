from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# Generar llaves
key = RSA.generate(2048)
private_key = key.export_key()
public_key = key.publickey().export_key()

# Cifrar con llave pública
recipient_key = RSA.import_key(public_key)
cipher_rsa = PKCS1_OAEP.new(recipient_key)
mensaje_cifrado = cipher_rsa.encrypt(b"Clave_Secreta_AES_123")

print(f"RSA Cifrado: {mensaje_cifrado.hex()[:50]}...")