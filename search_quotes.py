import re
import redis
from mongoengine import connect
from models import Quote, Author

connect(host="mongodb+srv://<username>:<password>@<cluster-url>/test?retryWrites=true&w=majority")
r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

def search_by_name(name):
    cache_key = f"name:{name.lower()}"
    if cached := r.get(cache_key):
        return cached
    regex = re.compile(name, re.IGNORECASE)
    results = [q.quote for q in Quote.objects(author__fullname=regex)]
    r.set(cache_key, "\n".join(results))
    return "\n".join(results)

def search_by_tag(tag):
    cache_key = f"tag:{tag.lower()}"
    if cached := r.get(cache_key):
        return cached
    regex = re.compile(tag, re.IGNORECASE)
    results = [q.quote for q in Quote.objects(tags=regex)]
    r.set(cache_key, "\n".join(results))
    return "\n".join(results)

while True:
    cmd = input().strip()
    if cmd == "exit":
        break
    if cmd.startswith("name:"):
        print(search_by_name(cmd[5:]))
    elif cmd.startswith("tag:"):
        print(search_by_tag(cmd[4:]))
    elif cmd.startswith("tags:"):
        tags_list = cmd[5:].split(",")
        results = Quote.objects(tags__in=tags_list)
        for q in results:
            print(q.quote)
