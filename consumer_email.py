import pika
from mongoengine import connect
from models_contact import Contact

connect(host="mongodb+srv://<username>:<password>@<cluster-url>/test?retryWrites=true&w=majority")

def send_email_stub(contact):
    print(f"Sending email to {contact.email}")
    contact.sent = True
    contact.save()

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
channel.queue_declare(queue='email_queue')

def callback(ch, method, properties, body):
    contact = Contact.objects(id=body.decode()).first()
    if contact:
        send_email_stub(contact)

channel.basic_consume(queue='email_queue', on_message_callback=callback, auto_ack=True)
channel.start_consuming()
