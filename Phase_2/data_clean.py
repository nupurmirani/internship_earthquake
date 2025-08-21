import pandas as pd
import numpy as np
import datetime as dt

def clean_earthquake_data(rawdata):
    df=pd.DataFrame(rawdata)
    df["time"] = pd.to_datetime(df['time'],unit='ms')
    df['year'] = df['time'].dt.year
    df['month'] = df['time'].dt.month
    df['day'] = df['time'].dt.day
    df['Country'] = df['place'].apply(lambda x : x.split(",")[-1])
    df = df.sort_values('time')
    df = df.reset_index(drop = True)
    df = df.reset_index()
    df = df.set_index("index")
    df["Country"] = df["Country"].str.strip()
    df = df.filter(items = ['time','Day','month','year', 'latitude', 'longitude','Country','dept','place', 'rms', 'gap', 'dmin','mag','depth'])
    df.to_csv("clean_dataset_75.csv")
 
 
    return df

