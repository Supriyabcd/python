if __name__ == "__main__":
    print("Helping decide icecream to customer based on answers")

    print("Answer this questions in one word:")
    type = str(input("Cone or Cup or Stick? "))

    flavour = str(input("What is her favourite flavour? "))

    topping = str(input("Sprinkles or chocolate syrup? "))
#OUTPUT
    if type == "Cone":
        print("Ice-cream: " + flavour + " with " + topping + " topping " + type + " icecream" )
    elif type == "Cup": 
        print("Ice-cream: " + flavour + " with " + topping + " topping " + type + " icecream" )
    elif type == "Stick":
        print("Ice-cream: " + flavour + " with " + topping + " topping " + type + " icecream" )
    else:
        print("Sorry! available")