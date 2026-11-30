from chat import chat

temperatures = [1.0, 2.0, 3.0, 4.0, 5.0]

for temp in temperatures:
    print ("### Temperature", temp)
    for i in range(1, 6):
        response = chat("who are you?", temp)
        print("Response", (str(i) + ":"), response)
