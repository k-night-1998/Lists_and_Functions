# 7.4 Create the list
things = ["mozzarella", "cinderella", "salmonella"]

# 7.5 Capitalize the element that refers to a person
things[1] = things[1].capitalize()
print("After capitalizing the person:", things)

# Yes — it DID change the element in the list because strings are replaced in the list.

# 7.6 Make the cheesy element uppercase
things[0] = things[0].upper()
print("After making cheese uppercase:", things)

# 7.7 Delete the disease element
del things[2]
print("After deleting the disease:", things)

# 9.1 Define function good()
def good():
    return ['Harry', 'Ron', 'Hermione']


# Test good()
print(good())


# 9.2 Define generator function get_odds()
def get_odds():
    for number in range(10):
        if number % 2 != 0:
            yield number


# Find and print the third odd number
count = 0
for odd in get_odds():
    count += 1
    if count == 3:
        print(odd)
        break