import json

# writing info
ticket_prices = {"london": "$799", "paris": "$899", "tokyo": "$1400", "berlin": "$499"}

#function that helps for particular tool calling
def get_ticket_price(destination_city):
    print(f"Tool called for {destination_city}")
    price = ticket_prices.get(destination_city.lower(), "unknown city")
    return f"The price of the ticket to {destination_city} is {price}"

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

# list of all the tools present
tools = [
    {"type": "function", "function": price_function}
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
    return responses