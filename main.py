import json 
import datetime
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from parse_data_from_html import get_property_data_from_html
from helpers import *

app = FastAPI(title="Property Data Parser API", version="1.0.0")


class HTMLContentRequest(BaseModel):
    html_content: str

class JSONContentRequest(BaseModel):
    json_content: dict


def data_clean(data):
    response= dict()

    response['homeStatus'] = data['homeStatus']
    response['homeType'] = data['homeType']
    response['bedrooms'] = data['resoFacts']['bedrooms']
    response['bathrooms'] = data['resoFacts']['bathrooms']
    response['price'] = data['price']
    response['currency'] = data['currency']
    response['address'] = data['address']
    response['description'] = data['description']
    response['livingArea'] = data['livingArea']
    response['laundryFeatures'] = data['resoFacts']['laundryFeatures']
    response['parkingFeatures'] = data['resoFacts']['parkingFeatures']
    response['parkingCapacity'] = data['resoFacts']['parkingCapacity']
    response['coolingFeatures'] = data['resoFacts']['cooling']
    response['hasCooling'] = data['resoFacts']['hasCooling']
    response['heatingFeatures'] = data['resoFacts']['heating']
    response['hasHeating'] = data['resoFacts']['hasHeating']
    response['images'] = get_images_urls(data)
    availability_ts = data['resoFacts']['availabilityDate']
    if availability_ts is not None:
        response['availability_date'] = datetime.datetime.utcfromtimestamp(availability_ts / 1000).strftime('%Y-%m-%d')
    else:
        response['availability_date'] = None
    response['hasPetsAllowed'] = data['resoFacts']['hasPetsAllowed']

    return response


@app.post("/for_rent_data")
def for_rent(request: HTMLContentRequest):
    """
    Endpoint that processes HTML content and returns parsed property data.
    
    Args:
        request: Request body containing html_content string
        
    Returns:
        JSON response with parsed property data including mapped features
    """
    try:
        data = get_property_data_from_html(request.html_content)
        response = data_clean(data)
        data = data_clean(data)
        home_type_list = ['House', 'Townhouse', 'Flat/apartment', 'Room only']
        response['homeType_mapped'] = map_home_type(data['homeType'], home_type_list)
        washing_machine_list =['Washing machine/dryer', 'Launderette in building', 'Launderette available']
        response['laundryFeatures_mapped'] = map_laundry_feature(data['laundryFeatures'], washing_machine_list)
        parking_list=['Garage parking', 'Street parking', 'Off-street parking', 'Parking available']
        response['parkingFeatures_mapped'] = map_parking_feature(data['parkingFeatures'], parking_list)
        ac_list= ['Central AC', 'AC available']
        response['coolingFeatures_mapped'] = map_ac_feature(data['coolingFeatures'], ac_list)
        heating_list = ['Central heating', 'Electric heating', 'Gas heating', 'Radiator heating', 'Heating available']
        response['heatingFeatures_mapped'] = map_heating_feature(data['heatingFeatures'], heating_list)
        if data['hasPetsAllowed'] == True:
            response['is_cat_friendly'], response['is_dog_friendly'] = True, True
        else:
            response['is_cat_friendly'], response['is_dog_friendly'] = False, False
        return response
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error processing HTML content: {str(e)}")

@app.post("/for_sell_data")
def for_sell(request: JSONContentRequest):
    try:
        data = request.json_content
        response = data_clean(data)
        data = data_clean(data)
        home_type_list = ['House', 'Townhouse', 'Flat/apartment', 'Room only']
        response['homeType_mapped'] = map_home_type(data['homeType'], home_type_list)
        washing_machine_list =['Washing machine/dryer', 'Launderette in building', 'Launderette available']
        response['laundryFeatures_mapped'] = map_laundry_feature(data['laundryFeatures'], washing_machine_list)
        parking_list=['Garage parking', 'Street parking', 'Off-street parking', 'Parking available']
        response['parkingFeatures_mapped'] = map_parking_feature(data['parkingFeatures'], parking_list)
        ac_list= ['Central AC', 'AC available']
        response['coolingFeatures_mapped'] = map_ac_feature(data['coolingFeatures'], ac_list)
        heating_list = ['Central heating', 'Electric heating', 'Gas heating', 'Radiator heating', 'Heating available']
        response['heatingFeatures_mapped'] = map_heating_feature(data['heatingFeatures'], heating_list)
        if data['hasPetsAllowed'] == True:
            response['is_cat_friendly'], response['is_dog_friendly'] = True, True
        else:
            response['is_cat_friendly'], response['is_dog_friendly'] = False, False
        return response
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error processing HTML content: {str(e)}")


@app.get("/")
def root():
    """Root endpoint with API information"""
    return {"message": "Property Data Parser API", "endpoints": {"main": "/main (POST)"}}




