import pika
import random
from faker import Faker
from mongoengine import connect
from models_contact import Contact

connect(host="mongodb+srv://<username>:<password>@<cluster-url>/test?retryWrites=true&w=majority")
fake = Faker()

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
channel.queue_declare(queue='email_queue')
channel.queue_declare(queue='sms_queue')

for _ in range(10):
    method = random.choice(['email', 'sms'])
    c = Contact(
        fullname=fake.name(),
        email=fake.email(),
        phone=fake.phone_number(),
        preferred_method=method
    ).save()
    queue = 'email_queue' if method == 'email' else 'sms_queue'
    channel.basic_publish(exchange='',
                          routing_key=queue,
                          body=str(c.id))

connection.close()
