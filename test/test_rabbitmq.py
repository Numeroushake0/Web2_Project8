import sys
import os
import threading
import time
from mongoengine import connect
from faker import Faker
import mongomock

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from models_contact import Contact

connect(
    'test_db',
    host='mongodb://localhost',
    mongo_client_class=mongomock.MongoClient
)

fake = Faker()

def send_email_stub(contact):
    print(f"Sending email to {contact.email}")
    contact.sent = True
    contact.save()

def send_sms_stub(contact):
    print(f"Sending SMS to {contact.phone}")
    contact.sent = True
    contact.save()

def consumer_stub(queue, send_func):
    while queue:
        contact = queue.pop(0)
        send_func(contact)
        time.sleep(0.1)

def producer_stub(n=5):
    email_queue = []
    sms_queue = []
    for _ in range(n):
        method = fake.random.choice(['email', 'sms'])
        c = Contact(
            fullname=fake.name(),
            email=fake.email(),
            phone=fake.phone_number(),
            preferred_method=method,
            sent=False
        ).save()
        if method == 'email':
            email_queue.append(c)
        else:
            sms_queue.append(c)
    return email_queue, sms_queue

if __name__ == "__main__":
    email_queue, sms_queue = producer_stub(10)
    email_thread = threading.Thread(target=consumer_stub, args=(email_queue, send_email_stub))
    sms_thread = threading.Thread(target=consumer_stub, args=(sms_queue, send_sms_stub))
    email_thread.start()
    sms_thread.start()
    email_thread.join()
    sms_thread.join()
    print("Test completed. Contacts processed:")
    for c in Contact.objects():
        print(f"{c.fullname} | {c.email} | {c.phone} | sent={c.sent}")
import sys
import os
import threading
import time
from mongoengine import connect
from faker import Faker
import mongomock

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from models_contact import Contact

connect(
    'test_db',
    host='mongodb://localhost',
    mongo_client_class=mongomock.MongoClient
)

fake = Faker()

def send_email_stub(contact):
    print(f"Sending email to {contact.email}")
    contact.sent = True
    contact.save()

def send_sms_stub(contact):
    print(f"Sending SMS to {contact.phone}")
    contact.sent = True
    contact.save()

def consumer_stub(queue, send_func):
    while queue:
        contact = queue.pop(0)
        send_func(contact)
        time.sleep(0.1)

def producer_stub(n=5):
    email_queue = []
    sms_queue = []
    for _ in range(n):
        method = fake.random.choice(['email', 'sms'])
        c = Contact(
            fullname=fake.name(),
            email=fake.email(),
            phone=fake.phone_number(),
            preferred_method=method,
            sent=False
        ).save()
        if method == 'email':
            email_queue.append(c)
        else:
            sms_queue.append(c)
    return email_queue, sms_queue

if __name__ == "__main__":
    email_queue, sms_queue = producer_stub(10)
    email_thread = threading.Thread(target=consumer_stub, args=(email_queue, send_email_stub))
    sms_thread = threading.Thread(target=consumer_stub, args=(sms_queue, send_sms_stub))
    email_thread.start()
    sms_thread.start()
    email_thread.join()
    sms_thread.join()
    print("Test completed. Contacts processed:")
    for c in Contact.objects():
        print(f"{c.fullname} | {c.email} | {c.phone} | sent={c.sent}")
