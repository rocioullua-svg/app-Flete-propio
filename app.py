# -*- coding: utf-8 -*-
# app.py - Panel Web de Logística con Streamlit
import pandas as pd
import streamlit as st
import requests
from requests.auth import HTTPBasicAuth
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import json
from pathlib import Path
import re
from datetime import datetime

# ====== CONFIGURACIÓN DE LA PÁGINA WEB ======
st.set_page_config(page_title="PFlete propio", page_icon="🚀", layout="wide")

# ====== CREDENCIALES Y VARIABLES ======
ZIPNOVA_KEY = "420189e6-86bc-4ac1-9cf5-082fb3e0b284"
ZIPNOVA_SECRET = "3d8022da-ed44-4539-ac64-46b62be0bd93"
ZIPNOVA_ACCOUNT_ID = "3521"
ZIPNOVA_DOMAIN = "https://api.zipnova.com.ar"
OWN_FLEET_CARRIER_ID = 7
STATUS_CANDIDATES = ["en_camino", "En camino", "in_transit", "in-transit"]

FILE_DISPATCHED = Path(".dispatched_zipnova.json")
FILE_DELIVERED = Path(".delivered_zipnova.json")

LIGHTDATA_INSTANCES = [
    {
        "name": "snowflex",
        "url": "https://snowflex.lightdata.app/api/v1/",
        "token": "BiU5cl31800701521682066670739526344677672713392822783260776481613964891856136668488482466189082353825911406590869705572361599576"
    },
    {
        "name": "flexit",
        "url": "https://flexit.lightdata.app/api/v1/",
        "token": "3Gb08IhB798107725572353656100489086727262214465873285461247903004721674312439792432336326884202814258602124946180668275697972127"
    }
]

# ====== FUNCIONES DE MEMORIA INTER
