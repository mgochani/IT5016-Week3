print("Kia Ora, this is parking meter")
park_time = 4
print("park_time time is " + str(park_time) + " hours.")

rate = 4
cost = 0

if park_time > 3:
    cost = rate * 3;
    rate -=2

    park_time -= 3
    cost += rate * park_time
    print("The cost of parking is $", cost)
else:
    cost = rate * park_time
    print("The cost of parking is $", cost)