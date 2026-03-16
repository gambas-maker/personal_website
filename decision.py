from agents import *
def get_user_decision():
    """A function to get user input for routing decisions."""
    answer = input("Do you want to proceed to the next phase? (yes/no): ")
    if answer.lower() == "yes":
        return True
    else:
        product_owner_agent()