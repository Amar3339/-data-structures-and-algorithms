# finding the dublicates in the arr
def contains_duplicate(nums):
    seen = set()         # blank 1 - empty notebook

    for num in nums:
        if num in seen:         # blank 2 - have we seen this before?
            return True          # blank 3 - yes! duplicate found
        seen.add(num)            # blank 4 - no, add to notebook

    return False         # no duplicates found

print(contains_duplicate([1,2,3,1]))   # True
print(contains_duplicate([1,2,3,4]))   # False