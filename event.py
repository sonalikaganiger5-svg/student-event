import sys
def check_event(categories,participants):
    if categories == "student":
        fee = 2000
    elif categories == "faculty":
        fee = 4000
    elif categories == "industry":
        fee = 5000
    else:
        fee = 0
    result = fee * participants
    return result

if __name__ == "__main__":
    name = sys.argv[1]
    categories = sys.argv[2]
    participants = int(sys.argv[3])
    result = sys.argv[4]
    result = check_event(categories, participants)
    print("name:", name)
    print("categories:", categories)
    print("participants:", participants)
    print("check_event:", result)




