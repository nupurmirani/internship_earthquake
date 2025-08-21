import json 
import psycopg2
import pandas as pd
from sqlalchemy import create_engine

from kafka import KafkaProducer 

def send_raw_data(data,raw_table):
    
    engine = create_engine('postgresql+psycopg2://myuser:mypassword@localhost:5432/mydatabase')
    
    df=pd.DataFrame(data)
    df['time'] = pd.to_datetime(df['time'],unit='ms')
    try:
        df.to_sql(name=raw_table,con=engine,if_exists='append',index=False)
        print("Data Entered")
    except Exception as e:
        print(e)
