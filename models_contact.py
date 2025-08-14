from mongoengine import Document, StringField, BooleanField

class Contact(Document):
    fullname = StringField(required=True)
    email = StringField(required=True)
    phone = StringField()
    sent = BooleanField(default=False)
    preferred_method = StringField(choices=['email', 'sms'], default='email')
