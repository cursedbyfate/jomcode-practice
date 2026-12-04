#Work example 1: Parts of a URL

from urllib.parse import urlparse, parse_qs
url = urlparse("http://localhost:8000/posts?limit=2")
print(url.scheme, url.hostname, url.port)
print(url.path)
print(parse_qs(url.query))