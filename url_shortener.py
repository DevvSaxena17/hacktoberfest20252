# url_shortener.py
import hashlib

def shorten_url(url):
    return "short.ly/" + hashlib.md5(url.encode()).hexdigest()[:6]

print(shorten_url("https://github.com"))
