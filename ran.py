name = "John"

dir(name)
#help(str)
print(type(5))
print( 16 // 3)
print( round( 2.1345, 2))

print( name.islower() )
print( name[0])

names = [ 'John', 'Jane', 'Alex', 'Michael' ]
print( names[3:])
names.append('Lisa')
print( names )
names.insert( 2, "Bob" )
print(names)
names.remove("Bob")
print(names)
names.pop()
print(names)
print(min(names))
print(max(names))

for nm in names:
  print(nm)

people = set(names)
print(people)

for x in people:
  print(x)

# Method 1: Creating an empty dictionary
house = {}

# Method 2: Creating with initial data
house = {
    "location": "Kilimani",
    "price": 8500000,
    "bedrooms": 3
}

house['name'] = "Flats"
print(house)

# A list to store our datasets
housing_data_list = []

# Dictionary for House A
house_a = {"id": 1, "sq_ft": 1200, "price": 5000000}

# Dictionary for House B
house_b = {"id": 2, "sq_ft": 1500, "price": 7500000}

# Adding them to your list
housing_data_list.append(house_a)
housing_data_list.append(house_b)

# You can now convert this list of dictionaries directly into a DataFrame!
# import pandas as pd
# df = pd.DataFrame(housing_data_list)

loc = ( 1.2332, 23.4234)

print(house.get("bed", "Not Found"))

for index, house in enumerate( house, start=1 ):
  print(index, house )

a = "Jack"
b = "Jak"
print( a == b )
print(id(a))
print(id(b))


for num in range(10):
  for letter in "abc":
    print(num, letter)


coords = (-1.28, 36.81)
new_coords = coords + (-1.30,) # Creates a NEW tuple

amenities = {"WiFi", "Borehole"}
amenities.add("Parking") # Modifies the EXISTING set
amenities.update(["Pool", "Gym"]) # Adds multiple items at once

# This creates a dictionary, NOT a set
not_a_set = {} 
print(type(not_a_set)) # <class 'dict'>

# This is the ONLY way to create an empty set
is_a_set = set()
print(type(is_a_set)) # <class 'set'>

st = ()
# st.add("Hello") # This will raise an error because tuples are immutable

unique_neighborhoods = set()
housing_data = [
    {"id": 1, "neighborhood": "Kilimani"},
    {"id": 2, "neighborhood": "Westlands"},
    {"id": 3, "neighborhood": "Kilimani"},
    {"id": 4, "neighborhood": "Lavington"}
]

for house in housing_data:
    unique_neighborhoods.add(house['neighborhood'])
    print(unique_neighborhoods)
    
# Now you have a clean, unique list of areas in Nairobi