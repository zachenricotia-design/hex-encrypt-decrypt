import getpass
import time
from pathlib import Path

# Converts string or key to hex
def hexEncrypt(s):
    hex_key = ' '.join(format(ord(c), '02X') for c in s)
    return hex_key

if __name__ == "__main__":
    # good practice to hide secret info
    stringpass = getpass.getpass("Enter a string to encrypt: ")

    # add sleep effect
    print("Encrypting text.................")
    time.sleep(2.99)

    # set up txt file to store encrypted string
    Path("encKey.txt").touch()
    with open("encKey.txt","w", encoding="UTF-8") as file:
        try:
            file.write(hexEncrypt(stringpass))
            file.close()
            print("String encrypted successfully")
        except:
            print("Cannot encrypt string")
    
    