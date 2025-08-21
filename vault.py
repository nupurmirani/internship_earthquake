import hvac
#python client lib which is used to interact with vault 
vault_add="http://127.0.0.1:8200"
vault_token="root"
secret_path="earthquake"
client=hvac.Client(url=vault_add,token=vault_token)
print("Vault Connected Successfully")
create_response = client.secrets.kv.v2.create_or_update_secret(
    path=secret_path ,secret=dict(raw_table='raw_data_earthquake_75',
                                  kafka_consumer_topic = "raw_earthquake_75",
                                curated_table = "currated_data_75",
                                  kafka_topic = 'raw_earthquake_75',
                                  year_start = 1950,
                                  year_end= 2025,
                                  url = ("https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime={}-01-01&endtime={}-01-01&minmagnitude=4")))




response=client.secrets.kv.v2.read_secret_version(path=secret_path)
secrets=response['data']['data']
# print(secrets.get('name'))
raw_table = secrets.get('raw_table')
url=secrets.get('url')
kafka_topic = secrets.get('kafka_topic')
curated_table = secrets.get('curated_table')
year_start = secrets.get('year_start')
kafka_consumer_topic = secrets.get('kafka_consumer_topic')
year_end = secrets.get('year_end')
print(response)
print(secrets)