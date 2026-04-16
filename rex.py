import json

my_devices = {

    "devices" : ["smart_phone", "laptop", "headphones", "iPad"],
    "owner" : "Fortune Iwne",
    "Brand" : ["Samsung", "Apple"],
    "address" : {

        "city" : "Gweru",
        "email" : "fortunedmufaro@gmail.com"
    }
}

with open("device.json", 'w') as file:
    json.dump(my_devices, file, indent = 4)

print('done ')

with open("device.json", 'r') as file:
    data = json.load(file)

print(data) 
for item in data["devices"]:
    print(item)