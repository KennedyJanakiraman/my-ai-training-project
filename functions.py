def avg_call_time (total, calls):
    if calls == 0:
        return 0
    return round(total / calls / 60, 1)

print(avg_call_time(5400, 12))

print(avg_call_time(0, 0))

def greet(name, greetings = "hello"):
    return f"{greetings}, {name} "

    
print (greet("Ken"))

print (greet("Ravi", greetings="Kennedy"))





