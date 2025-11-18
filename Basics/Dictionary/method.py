profile={
    'name':'raju',
    'age':100,
    'salary':25000.00
}

# 1. get - use to get the value from the key

name=profile.get('name','not present')  # if value is not present then not present will appear
# print(name)

# 2. keys - it  is use to get the key name
keys=profile.keys()
# print(list(keys))

# 3. value - it will give the values
values=profile.values()
# print(values)

# 4. items - it will provide the all items present in the dictionary

all_items=profile.items()
# print(list(all_items))

# 5. pop = use to remove the pair by using the key

popped=profile.pop('age','not found')
# print(popped)
# print(profile)

# 6. popitem - it will remove the last pair from the dictionary

pop_i=profile.popitem()
# print(pop_i)
# print(profile)

# 7. claer - clear the dict 
profile.clear()
print(profile)

