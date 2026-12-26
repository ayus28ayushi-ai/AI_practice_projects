import json
import sqlite3
from db import DB



def set_ticket_price(city, price):
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO prices(city, price) VALUES (?, ?) ON CONFLICT(city) DO UPDATE SET price = ?', (city.lower(), price, price))
        conn.commit()

 # writing info
ticket_prices = {"london": "$799", "paris": "$899", "tokyo": "$1400", "berlin": "$499"}
for city, price in ticket_prices.items():
    set_ticket_price(city, price)

#function that helps for particular tool calling
def get_ticket_price(destination_city):
    # print(f"Tool called for {destination_city}")
    # price = ticket_prices.get(destination_city.lower(), "unknown city")
    # return f"The price of the ticket to {destination_city} is {price}"
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT price FROM prices WHERE city = ?', (destination_city.lower(),))
        result = cursor.fetchone()
        return f"Ticket price to city {destination_city} is {result[0]}" if result else "No price data available"

def set_ticket_prices(destination_city, price):
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO prices(city, price) VALUES (?, ?) ON CONFLICT(city) DO UPDATE SET price = ?', (destination_city.lower(), price, price))
        conn.commit()
    return f"Ticket price to {destination_city} is set to {price}"
        
        
# tool calling function dictionary
price_function = {
    "name" : "get_ticket_price",
    "description" : "Get the price of a return ticket to the destination city.",
    "parameters": {
        "type":"object",
        "properties": {
            "destination_city": {
                "type": "string",
                "description": "The city that the customer wants to travel to",
            },
        },
        "required": ["destination_city"],
        "additionalProperties": False
    }
}

set_price_function = {
    "name": "set_ticket_prices",
    "description" : "Set the price of a return ticket to the destination city.",
        "parameters": {
            "type":"object",
            "properties": {
                "destination_city": {
                    "type": "string",
                    "description": "The city that the company wants to set the price to",
                },
                "price" : {
                    "type" : "string",
                    "description" : "The price of the destination place that the company want to set."
                }
            },
            "required": ["destination_city", "price"],
            "additionalProperties": False
        }
}


# list of all the tools present
tools = [
    {"type": "function", "function": price_function},
    {"type": "function", "function": set_price_function}
]

# function to handle all the tool calling 
def handle_tool_call(message):
    responses = []

    for tool_call in message.tool_calls:
        if tool_call.function.name == "get_ticket_price":
            argument = json.loads(tool_call.function.arguments)
            city = argument.get('destination_city')
            if not city:
                price_details="Please provide a valid destination city"
            else:
                price_details = get_ticket_price(city)
            responses.append( {
                "role":"tool",
                "content": price_details,
                "tool_call_id": tool_call.id
            })
        if tool_call.function.name == "set_ticket_prices":
            argument = json.loads(tool_call.function.arguments)
            city = argument.get('destination_city')
            price = argument.get('price')
            if not city:
                price_details = "please provide a valide destination city"
            else:
                price_details = set_ticket_prices(city, price)
            responses.append({
                "role" : "tool",
                "content" : price_details,
                "tool_call_id": tool_call.id
            })
        
    return responses