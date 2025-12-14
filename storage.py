from datetime import datetime
import json

def save_expences(expences) :
    now = datetime.now()
    timestamp = now.strftime("%d/%m/%Y %H:%M:%S")
    enter = {timestamp : expences}
    with open('expences.json', 'w') as shopping :
        json.dump(enter, shopping, indent=4 )

def load_expenses() :
    try :
        with open('expences.json', 'r') as shopping :
            return json.load(shopping)
    except FileNotFoundError :
        return {}

