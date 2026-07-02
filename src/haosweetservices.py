#Imports for Email Creation
import os.path
import base64

#Imports to setup the backend service
from fastapi import FastAPI, HTTPException
from fastapi.middleware import Middleware
from fastapi.middleware.cors import CORSMiddleware
from .orderinformation import OrderInformation
from .cakeinformation import CakeInformation
import pandas as pd
import json

# We open up the json file and load it to your static variable
CAKES = []
with open("AllCakes.json") as AllCakeFile:
    CAKES = json.load(AllCakeFile)

###################################
#### Set up backend API server ####
###################################
origins = [
    "http://localhost:4200",
    "https://wolyeon.github.io/HaoSweetWebsite/"
]
# For whatever reason add_middleware does not work
# as it should so we must do it this way when first
# Creating the fastAPI app.
middleware = [
    Middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
]

app = FastAPI(middleware=middleware)

# API callables
@app.get("/cakes")
def get_cakes():
    if os.path.exists("cakeInfo.json"):
        with open("cakeInfo.json") as cakedata:
            cakeinfo = json.load(cakedata)
            return cakeinfo
    else:
        raise HTTPException(status_code="500", detail="Could not find the information on the server")
    
@app.get("/tarts")
def get_tarts():
    if os.path.exists("tartInfo.json"):
        with open("tartInfo.json") as tartdata:
            tartinfo = json.load(tartdata)
            return tartinfo
    else:
        raise HTTPException(status_code="500", detail="Could not find the information on the server")

@app.get("/others")
def get_others():
    if os.path.exists("otherInfo.json"):
        with open("otherInfo.json") as otherdata:
            otherinfo = json.load(otherdata)
            return otherinfo
    else:
        raise HTTPException(status_code="500", detail="Could not find the information on the server")
    
@app.get("/allcakes")
def get_allcakes() -> list[CakeInformation]:
    if os.path.exists("products.json"):
        with open("products.json") as alldata:
            allinfo = json.load(alldata)
            return allinfo
    else:
        raise HTTPException(status_code="500", detail="Could not find the information on the server")

    
@app.get("/cakes/{productId}")
def get_cakebyname(productId: str) -> CakeInformation:
    if CAKES == []:
        raise HTTPException(status_code="500", detail="Could not find the information on the server")
    return CAKES[productId]