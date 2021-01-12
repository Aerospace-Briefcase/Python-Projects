quitted = 0
car_started = 0
car_stopped = 1

while quitted == 0:
    command = input(">").lower()
    if car_started == 1 and command == "start":
        print("Car is already started!")
        car_stopped = 0
        continue

    if car_stopped == 1 and command == "stop":
        print("Car is already stopped!")
        car_started = 0
        continue

    if command == "start" and car_started == 0:
        print("Car Started!.....Ready to go")
        car_started = 1
        car_stopped = 0

    elif command == "help":
        print("""
start - Start the car
stop - Stop the car
quit - Quit the car
        """)

    elif command == "stop" and car_stopped == 0:
        print("Car Stopped!....")
        car_stopped = 1
        car_started = 0

    elif command == "quit":
        quitted = 1

    else:
        print("I didn't understand that...")
