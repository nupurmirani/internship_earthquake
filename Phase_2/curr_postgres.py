import json
import psycopg2
import pandas as pd
from sqlalchemy import create_engine


def postgres_store(cleaned_df,curated_table):

    engine = create_engine('postgresql+psycopg2://myuser:mypassword@localhost:5432/mydatabase')

    try:
        cleaned_df.to_sql(name=curated_table,con=engine,if_exists='append',index=False)
        print("Data Entered")
    except Exception as e:
        print(e)
