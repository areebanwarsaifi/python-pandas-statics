seat_type = input("Enter a seat type (sleeper/AC/genera/luxury)").lower()

match seat_type:
    case "sleeper":
        print("Sleeper - No AC, beds available")
    case "ac":
        print("AC - Air conditioned, comfy ride")
    case "general":
        print("General - Cheapest option, no reservation")
    case "luxury":
        print("Luxyr - Premium seats with meals")
    case _:
        print("INvalid seat type")