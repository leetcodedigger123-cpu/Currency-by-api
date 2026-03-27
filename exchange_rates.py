import requests

response = requests.get("https://api.exchangeratesapi.io/v1/latest?access_key=00372984a694a18fd96536ef2af7a22a&format=1")

if response.ok == True:
    data = response.json()
    rates = data["rates"]
    base = data["base"]
    date = data["date"]

    print("base: " + base)
    print("date: " + date)
    #print(rates)

    for key in rates:
        print(key + ": ", rates[key])