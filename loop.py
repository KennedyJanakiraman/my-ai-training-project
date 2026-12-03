channels = ["email","chat","voice"]

for chn in channels:
    print ("checking", chn)

for n in range(1,4):
    print ("round" , n)

for i, ch in enumerate(channels, start=1):
    print(i, ch.upper())