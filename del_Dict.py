Dict = {5:'Welcome', 6: 'To', 7: 'Python',
'A': {1: 'While', 2: 'For, 3: loop'},
'B': {1: 'Hello', 2 : 'Life'}}
print("Initial Dictionary: ")
print(Dict)
        
# Deleting a Key value
del Dict[6]
print("'\nDeleting a specific key: ")
print(Dict)
        
# Deleting a Key from Nested Dictionary
del Dict['A'][2]
print("\nDeleting a key from Nested Dictionary: ")
print(Dict)
        
# Deleting a Key using pop()
Dict.pop(5)
print("\nPopping specific element: ")
print(Dict)
        
# Deleting a Key using popitem(
Dict.popitem()
print("\nPops first element: ")
print (Dict)
        
# Deleting entire Dictionary
Dict.clear()
print("\nDeleting Entire Dictionary: ")
print(Dict)
