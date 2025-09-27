def caesar_encrypt(plaintext: str, k: int) -> str:
    k = k % 26
    result = ""
    for char in plaintext:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            cipher_char = chr((ord(char) - base + k) % 26 + base)
            result += cipher_char
        else:
            result += char
    return result

if __name__ == "__main__":
    plaintext = "HuynhNgocThuyTien"
    k = 47   
    ciphertext = caesar_encrypt(plaintext, k)
    print(f"Plaintext : {plaintext}")
    print(f"Key (k)   : {k} (mod 26 = {k%26})")
    print(f"Ciphertext: {ciphertext}")