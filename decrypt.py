from pathlib import Path
import time

def hexdecrypt(f):
    # map to convert A-F into decimal
    convert = {'A':10, 'B':11, 'C':12, 'D':13, 'E':14, 'F':15}

    # contents of the encryption should be uppercase
    contents = f.read().replace(" ","").upper() # remove any whitespace
    decrypted = ""

    # add sleep effect 
    print("Decrypting key.....................")
    time.sleep(2.99)

    # check two characters each (must lie within the scope of numerical to A-F)
    try:
        for i in range(0,len(contents),2):
            decimal = 0
            if ord(contents[i])>57: decimal+=convert[contents[i]]*16
            else: decimal+=int(contents[i])*16 
            if ord(contents[i+1])>57: decimal+=convert[contents[i+1]]
            else: decimal+=int(contents[i+1])
            decrypted+=chr(decimal)   
    except:
        print("Invalid characters encountered") 

    Path("retrieveKey.txt").touch() # set a txt file to store key
    with open("retrieveKey.txt", "w", encoding="UTF-8") as file:
        try:
            file.write(decrypted)
            print("Key retrieved successfully")
        except:
            print("Cannot retrieve key")


if __name__ == "__main__":
    hexdecrypt(open("encKey.txt"))