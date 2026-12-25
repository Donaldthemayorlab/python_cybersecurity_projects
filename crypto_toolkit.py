# Note this tool kit was used as a project when I was learning about functions in python

import hashlib
import base64
from urllib.parse import quote, unquote

def encode(text):
     return base64.b64encode(text.encode()).decode()
     
def decode(text):
     return base64.b64decode(text).decode()
     
def hex(text):
     return text.encode().hex()
     
def from_hex(hex_text):
     return bytes.fromhex(hex_text).decode()
     
def url_encode(text):
     return quote(text)
     
def url_decode(text):
     return unquote(text)
     
def hash(text, algo="sha256"):
     return hashlib.new(algo, text.encode()).hexdigest()
if __name__ == "__main__":
    print(encode("hello"))
    print(decode("aGVsbG8="))
    print(hex("hi"))
    print(from_hex("6869"))
    print(url_encode("hello world & more!"))
    print(url_decode("hello%20world%20%26%20more%21"))
    print(hash("hello"))
    print(hash("password", "md5"))
