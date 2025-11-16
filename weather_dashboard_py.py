import requests
url = 'https://opendata.cwa.gov.tw/api/v1/rest/datastore/F-C0032-001?Authorization=CWA-AEFA157C-24A9-4AB4-AF88-AE8D9459CC44&locationName=Taipei'
data = requests.get(url).json()
data
