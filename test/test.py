import threading
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from seed_db import *
import time
from search_quotes import search_by_name, search_by_tag
from producer import *
from consumer_email import *
from consumer_sms import *

def test_seed():
    print("Testing database seeding...")
    seed_db_result = "Check authors and quotes in MongoDB manually"
    print(seed_db_result)

def test_search():
    print("\nTesting quote search:")
    print("Search by name 'Albert':")
    print(search_by_name("Albert"))
    print("\nSearch by tag 'humor':")
    print(search_by_tag("humor"))

def run_producer():
    print("\nRunning producer to generate contacts...")
    for _ in range(5):
        producer()  
    print("Producer done")

def run_consumers():
    print("\nStarting consumers (email and SMS)...")
    email_thread = threading.Thread(target=consumer_email)
    sms_thread = threading.Thread(target=consumer_sms)
    email_thread.start()
    sms_thread.start()
    time.sleep(5)
    print("Consumers ran for 5 seconds, stopping threads not implemented for test")

if __name__ == "__main__":
    test_seed()
    test_search()

