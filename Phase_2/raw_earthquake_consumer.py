from kafka import KafkaConsumer 
import json
def consumer_data(consumer_topic):

    consumer = KafkaConsumer(
        consumer_topic,
        bootstrap_servers='localhost:29092',
        auto_offset_reset='earliest',
        value_deserializer = lambda d : json.loads(d.decode('utf-8')),
        consumer_timeout_ms=5000)
    lst=[]
    for message in consumer:
        lst.append(message.value)
    return lst
#
# print(list)


