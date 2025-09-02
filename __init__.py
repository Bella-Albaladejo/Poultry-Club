# -*- encoding: utf-8 -*-
"""
Copyright (c) 2019 - present AppSeed.us
"""

# Import core packages
import os

# Import Flask 
from flask import Flask
import pymysql

# Inject Flask magic
app = Flask(__name__)
app.secret_key = "9hubhjkk0987y9897shfeiei"

# ENTER PASSWORD FROM MYSQL
dbConn = pymysql.connect(
    host = "office.scholars.bond",
    port = 3309, 
    user = "bit4444f24group18",
    password = "2q0aBNm7h6koL4GK",
    database = "bit4444f24group18",
    cursorclass = pymysql.cursors.DictCursor
)

cursor = dbConn.cursor()

# Import routing to render the pagesa
from app import views
