import logging
from selenium import webdriver

def before_all(context):
    logging.basicConfig(filename='logs/test_run.log', level=logging.INFO)

def after_all(context):
    pass