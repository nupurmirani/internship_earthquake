from Phase_1.datafetch20 import data_fetch
from Phase_1.raw_connect_api_to_kafka import kafka_producer
from Phase_1.raw_postgres_table import send_raw_data
 
from Phase_2.raw_earthquake_consumer import consumer_data
from Phase_2.data_clean import clean_earthquake_data
from Phase_2.curr_postgres import postgres_store
from vault import *


class EarthquakePipeline2:
    def __init__(self,url,year_start, year_end, kafka_topic, raw_table, consumer_topic, curated_table):
        
        self.url = url
        self.year_start = year_start
        self.year_end = year_end
        self.kafka_topic = kafka_topic
        self.raw_table = raw_table
        self.consumer_topic = consumer_topic
        self.curated_table = curated_table
        
     
 
    def execute(self):
        print("Collecting Data Started")
        raw_df = data_fetch(url,self.year_start, self.year_end)
        print("Retrieved All Records from api")
        print(len(raw_df))
 
        print("Sending it to Kafka as Producer")
        kafka_producer(raw_df, self.kafka_topic)
        print("Executed")
        print("Sending Our raw dada to postgres")
        send_raw_data(raw_df, self.raw_table)
        print(" Raw data stored successfully")
 
        print("Taking Fromm Kafka as consumer")
        kafka_data = consumer_data(self.consumer_topic)
        print("Took data and store it in CSV ")
 
        print(" Going to Clean data")
        cleaned_df = clean_earthquake_data(kafka_data)
        print("Data Cleaned and stored to new csv")
        print("Creating new csv and saving ot postgres ")
        postgres_store(cleaned_df, self.curated_table)
        print("Curated data stored successfully")
 
        print("Finished :)")
 
if __name__ == "__main__":
    pipeline = EarthquakePipeline2(
        url,
        year_start,
        year_end,
        kafka_topic,
        raw_table,
        kafka_consumer_topic,
        curated_table
    )
    pipeline.execute()
 

