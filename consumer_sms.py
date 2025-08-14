import pika
from mongoengine import connect
from models_contact import Contact

connect(host="mongodb+srv://<username>:<password>@<cluster-url>/test?retryWrites=true&w=majority")

def send_sms_stub(contact):
    print(f"Sending SMS to {contact.phone}")
    contact.sent = True
    contact.save()

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
channel.queue_declare(queue='sms_queue')

def callback(ch, method, properties, body):
    contact = Contact.objects(id=body.decode()).first()
    if contact:
        send_sms_stub(contact)

channel.basic_consume(queue='sms_queue', on_message_callback=callback, auto_ack=True)
channel.start_consuming()
