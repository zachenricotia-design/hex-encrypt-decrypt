from pathlib import Path

def hexdecrypt(f):
    convert = {'A':10, 'B':11, 'C':12, 'D':13, 'E':14, 'F':15}
    contents = f.read().replace(" ","")
    decrypted = ""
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

    Path("retrieveKey.txt").touch()
    with open("retrieveKey.txt", "w", encoding="UTF-8") as file:
        try:
            file.write(decrypted)
            print("Key retrieved")
        except:
            print("Cannot retrieve key")


if __name__ == "__main__":
    hexdecrypt(open("encKey.txt"))