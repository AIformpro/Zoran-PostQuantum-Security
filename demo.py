from pq_security import gen_keypair, sign_message, verify_signature

if __name__ == "__main__":
    print("--- Génération clé Kyber ---")
    keys = gen_keypair("Kyber")
    print(keys)

    print("--- Signature ---")
    sig = sign_message("hello Zoran", keys["private_key"])
    print(sig)

    print("--- Vérification ---")
    print("Valid:", verify_signature("hello Zoran", sig, keys["public_key"]))
