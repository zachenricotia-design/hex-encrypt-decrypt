# Hex Encryption and Decryption
## How to use
Clone repo:
- Using https:
```bash
$ git clone https://github.com/zachenricotia-design/hex-encrypt-decrypt.git
```
- Using ssh:
```bash
$ git clone git@github.com:zachenricotia-design/hex-encrypt-decrypt.git
```
To encrypt run
```bash
$ python3 encrypt.py
```
The program will prompt you the following
```
Enter a string to encrypt: 
```
This program uses blind typing. It is a good practice to hide secrets.

To decrypt run
```bash
$ python3 decrypt.py
```
Make sure that `encKey.txt` exists as a file to decrypt or it will not work as intended.

