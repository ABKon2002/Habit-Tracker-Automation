import requests
import os
from dotenv import load_dotenv
from datetime import datetime
from habitscore import QUANTITY_PROMPT, getScore
import time
from datetime import timedelta
from telegram_utils import send_telegram_message, get_latest_message

# Load environment variables from .env file
# .env file should contain PIXELA_TOKEN, PIXELA_USERNAME and GRAPH_ID.

load_dotenv()

PIXELA_ENDPOINT = "https://pixe.la/v1/users"
PIXELA_CREATE_GRAPH_ENDPOINT = f"{PIXELA_ENDPOINT}/{os.getenv('PIXELA_USERNAME')}/graphs"
GRAPH_ID = os.getenv("GRAPH_ID")
PIXEL_CREATION_ENDPOINT = f"{PIXELA_CREATE_GRAPH_ENDPOINT}/{GRAPH_ID}"
headers = {
        "X-USER-TOKEN": os.getenv("PIXELA_TOKEN")
    }
YESTERDAY = (datetime.now() - timedelta(days=1))

def register_user():
    reg_params = {
        "token": os.getenv("PIXELA_TOKEN"),
        "username": os.getenv("PIXELA_USERNAME"),
        "agreeTermsOfService": "yes",
        "notMinor": "yes"
    }
    # Register a User
    reg_response = requests.post(url=PIXELA_ENDPOINT, json=reg_params, verify=False)
    if reg_response.status_code == 200:
        print("User registered successfully.")
    else:
        print(f"Failed to register user: {reg_response.text}")

def create_graph():
    graph_config = {
        "id": GRAPH_ID,
        "name": "Habit Tracker",
        "unit": "commit",
        "type": "int",
        "color": "sora"
    }
    # Create a graph
    graph_response = requests.post(url=PIXELA_CREATE_GRAPH_ENDPOINT, json=graph_config, headers=headers, verify=False)
    if graph_response.status_code == 200:
        print("Graph created successfully.")
    else:
        print(f"Failed to create graph: {graph_response.text}")

def post_to_graph(score):
    # pixel_creation_endpoint = f"{PIXELA_CREATE_GRAPH_ENDPOINT}/{GRAPH_ID}"
    # todays_habits = map(str, input(QUANTITY_PROMPT).split(","))
    # todays_score = getScore(todays_habits)
    # print(f"Today's Score: {todays_score}")
    pixel_data = {
        "date": YESTERDAY.strftime("%Y%m%d"),
        "quantity": str(score)
    }
    # Post today's habit score to Pixela
    pixel_response = requests.post(url=PIXEL_CREATION_ENDPOINT, json=pixel_data, headers=headers, verify=False)
    if pixel_response.status_code == 200:    
        print(f"Pixel created successfully with {score} points.")
    else:
        print(f"Failed to create pixel: {pixel_response.text}")

def update_todays_pixel():
    pixel_update_endpoint = f"{PIXELA_CREATE_GRAPH_ENDPOINT}/{GRAPH_ID}/{YESTERDAY.strftime('%Y%m%d')}"
    todays_habits = map(str, input(QUANTITY_PROMPT).split(","))
    todays_score = getScore(todays_habits)
    print(f"Today's Score: {todays_score}")
    new_pixel_data = {
        "quantity": str(todays_score)
    } 
    pixel_update_response = requests.put(url=pixel_update_endpoint, json=new_pixel_data, headers=headers, verify=False)
    if pixel_update_response.status_code == 200:
        print(f"Pixel updated successfully with {todays_score} points.")
    else:
        print(f"Failed to update pixel: {pixel_update_response.text}")

def delete_todays_pixel():
    pixel_delete_endpoint = f"{PIXELA_CREATE_GRAPH_ENDPOINT}/{GRAPH_ID}/{YESTERDAY.strftime('%Y%m%d')}"
    pixel_delete_response = requests.delete(url=pixel_delete_endpoint, headers=headers, verify=False)
    if pixel_delete_response.status_code == 200:
        print("Pixel deleted successfully.")
    else:
        print(f"Failed to delete pixel: {pixel_delete_response.text}")

def fetch_habits():
    send_telegram_message(QUANTITY_PROMPT)

    latest_message = None
    while latest_message is None:
        time.sleep(5)  # Wait for 5 seconds before checking for new messages
        latest_message = get_latest_message()
        print(f"Latest message received: {latest_message}")
    
    return map(str, latest_message.split(","))

def main():
    habits_done = fetch_habits()
    todays_score = getScore(habits_done)
    print(f"Today's Score: {todays_score}")
    post_to_graph(todays_score)
    
if __name__ == "__main__":
    main()