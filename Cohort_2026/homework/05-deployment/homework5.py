#Question 3

# import pickle
# from model import normalize_record

# Customer1= {
#   "lead_source": "paid_ads",
#   "industry": "technology",
#   "employment_status": "employed",
#   "location": "north_america",
#   "number_of_courses_viewed": 2,
#   "annual_income": 79276.0,
#   "interaction_count": 4,
#   "lead_score": 0.41
# }

# with open('pipeline.bin', 'rb') as f_in:
#     pipeline = pickle.load(f_in)

# record = normalize_record(Customer1)
# conversion = float(pipeline.predict_proba([record])[0, 1].round(3))

# print(f"Conversion {conversion}")


####################################################

#Question 4

# import requests

# Customer2= {
#     "lead_source": "organic_search",
#     "industry": "technology",
#     "employment_status": "employed",
#     "location": "europe",
#     "number_of_courses_viewed": 4,
#     "annual_income": 80304.0,
#     "interaction_count": 7,
#     "lead_score": 0.74
#   }

# url = 'http://localhost:9696/predict' 
# response = requests.post(url, json=Customer2) 
# result = response.json()
# result["conversion_probability"]= round(result["conversion_probability"], 3)
# result["conversion"] = result["conversion_probability"] >= 0.5
# print(result)

#Question 6

from __future__ import annotations

import json
import sys
from urllib.request import Request, urlopen


url = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:9696/predict"
client = {
    "lead_source": "organic_search",
    "industry": "technology",
    "employment_status": "employed",
    "location": "europe",
    "number_of_courses_viewed": 4,
    "annual_income": 80304.0,
    "interaction_count": 7,
    "lead_score": 0.74,
}
request = Request(
    url,
    data=json.dumps(client).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",
)

with urlopen(request) as response:
    result = json.load(response)

# assert set(result) == {"conversion_probability", "conversion"}
# assert 0 <= result["conversion_probability"] <= 1
# assert isinstance(result["conversion"], bool)
# print(result)

result["conversion_probability"]= round(result["conversion_probability"], 3)
result["conversion"] = result["conversion_probability"] >= 0.5
print(result)