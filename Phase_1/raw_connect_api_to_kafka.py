from kafka import KafkaProducer 

import json


def kafka_producer(data,kafka_topic):
    topic=kafka_topic
    producer =KafkaProducer(bootstrap_servers='localhost:29092',
                        value_serializer=lambda v: json.dumps(v).encode('utf-8'))
    print("Producer is ready")
    for i in data:
        producer.send(topic,value=i)
        
    producer.flush()
    
    producer.close()

