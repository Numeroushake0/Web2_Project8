import json
from mongoengine import connect
from models import Author, Quote
from urllib.parse import quote_plus
from mongoengine import connect

username = quote_plus("bogdangulenko311@gmail.com")
password = quote_plus("159357hg")

connect(
    host=f"mongodb+srv://{username}:{password}@cluster0.8gjg2zr.mongodb.net/mydatabase?retryWrites=true&w=majority",
    tls=True,
    tlsAllowInvalidCertificates=True
)

print("Підключення до MongoDB успішне")


with open("authors.json", encoding="utf-8") as f:
    authors_data = json.load(f)

for a in authors_data:
    if not Author.objects(fullname=a["fullname"]):
        Author(**a).save()

with open("qoutes.json", encoding="utf-8") as f:
    quotes_data = json.load(f)

for q in quotes_data:
    author = Author.objects(fullname=q["author"]).first()
    if author and not Quote.objects(quote=q["quote"]):
        Quote(author=author, quote=q["quote"], tags=q["tags"]).save()

print("Seed data loaded successfully!")
