import requests 
# send request in http and it send all data in that http
import pandas as pd 

def data_fetch(url,year_start,year_end):
    earthquakes = [] 
    for i in range(year_start,year_end):
        first_year=i
        next_year=i+1
        # if we are fetching directly from api use this
        # response = requests.get(f"https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime={first_year}-01-01&endtime={next_year}-01-01&minmagnitude=4") 
        # if we are using vault use this
        response = requests.get(url.format(first_year,next_year))
        if response.status_code !=200:
            print(response.status_code)
        else:
            data = response.json() 
            features = data['features']
            
            for item in features: 
                props = item["properties"] 
                coords = item["geometry"]["coordinates"] 
                earthquakes.append({ 
                    "time" : props['time'],
                    'place':props['place'],
                    'mag':props['mag'],
                    'tsunami':props['tsunami'],
                    'sig':props['sig'],
                    'net':props['net'],
                    'nst': props['nst'],
                    'magType': props['magType'],
                    'rms': props['rms'],
                    'gap': props['gap'],
                    'dmin':props['dmin'],
                    'type': props['type'],
                    "updated": props["updated"],
                    "tz":props["tz"],
                    "felt": props["felt"],
                    "cdi":props["cdi"],
                    "mmi": props["mmi"],
                    "alert":props["alert"],
                    "status":props["status"],
                    "code": props["code"],
                    "ids": props["ids"],
                    "types": props["types"],
                    "title": props["title"],
                    "longitude": coords[0], 

                    "latitude": coords[1], 

                    "depth": coords[2]
                 })
            
                
    return earthquakes

    # df = pd.DataFrame(earthquakes) 
    # df.to_csv("earthquakes.csv", index=False) 
# print(len(earthquakes))
# 288438
  





