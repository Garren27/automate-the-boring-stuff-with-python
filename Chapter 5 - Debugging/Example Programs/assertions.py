ages = [26, 57, 92, 54, 22, 15, 17, 80, 47, 73]
assert ages[0] <= ages[-1] # Assert that the first age is <= the last age after sorting
ages.sort()
print(ages)
assert ages[0] <= ages[-1] # Assert that the first age is <= the last age after sorting
assert ages[0] >= ages[1], "First element should be smaller than second element" # should fail if sort() worked