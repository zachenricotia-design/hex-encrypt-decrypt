import getpass
from pathlib import Path
def hexEncrypt(s):
    hex_key = ' '.join(format(ord(c), '02X') for c in s)
    return hex_key

if __name__ == "__main__":
    stringpass = getpass.getpass("Enter a string to encrypt: ")
    Path("encKey.txt").touch()
    with open("encKey.txt","w", encoding="UTF-8") as file:
        try:
            file.write(hexEncrypt(stringpass))
            file.close()
            print("String encrypted successfully")
        except:
            print("Cannot encrypt string")
    
    