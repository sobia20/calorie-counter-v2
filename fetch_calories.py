import requests
import config_loader
import json
import pprint

def post_request():
    pass

def search_ingredients_using_usda_food_api(ingredients:list):
    url = "https://api.nal.usda.gov/fdc/v1/foods/search?"

    headers = {
        "Content-Type": "application/json",
        "X-Api-Key": config_loader.USDA_FOOD_DATA_CENTRAL_API_KEY
    }
    # fdc_ids = []

    for ing in ingredients:
        print(ing)
        payload = {
            "query": ing,
            "dataType": ['Foundation'],
            "pageSize": 1,
        }
        response = requests.post(url, headers=headers, data=json.dumps(payload))
        nutrition_data = response.json()
        if(not nutrition_data['foods']):
            payload['dataType'] = ['SR Legacy']
            response = requests.post(url, headers=headers, data=json.dumps(payload))
            nutrition_data = response.json()
        
        if(not nutrition_data['foods']):
            payload['dataType'] = ['Branded']
            response = requests.post(url, headers=headers, data=json.dumps(payload))
            nutrition_data = response.json()

        pprint.pp(nutrition_data['foods'][0]['fdcId'])





def get_calories_from_fdc_id(fdc_ids: list):
    url = "https://api.nal.usda.gov/fdc/v1/foods"

    headers = {
        "Content-Type": "application/json",
        "X-Api-Key": config_loader.USDA_FOOD_DATA_CENTRAL_API_KEY
    }
    payload = {
        "fdcIds": fdc_ids,
        "format": "abridged",
        "nutrients": [
            203,
            204,
            205
        ]
    }
    response = requests.post(url, headers=headers, data=json.dumps(payload))
    nutrition_data = response.json()

    pprint.pp(nutrition_data)


# ingredients = ['chicken breast', 'potato', 'turmeric powder', 'tamarind', 'salt', 'coriander']

# search_ingredients_using_usda_food_api(ingredients)

fdc_ids = [2646170, 2261422, 172231, 170281, 790508, 170922]
get_calories_from_fdc_id(fdc_ids)