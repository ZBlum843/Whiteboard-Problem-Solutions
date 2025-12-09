# Zachary Bllum     12/8/2025
# Lab 11 - creating four functions to solve a problem with two sums

def twoSumLoops(nums, target):
    # 1. Iterate over every possible number pair
    for i in range(len(nums)):
        # j is always ahead of i so that we don't re-evaluate already evaluated sums
        for j in range(i+1, len(nums)):
            # 2. Check if a given pair adds up to our target
            if nums[i] + nums[j] == target:
                # Return the indices when a pair has been found
                return i, j
    return None

def twoSumDict(nums, target):
    # Our hash table that stores at which index the number is at
    numToIndex = {}
        
    # 1. Iterate over every number in the array
    for i in range(len(nums)):
        # 2. Calculate the complement that would sum to our target
        complement = target - nums[i]
            
        # 3. Check if that complement is in our hash table
        if complement in numToIndex:
            return numToIndex[complement], i
            
        # 4. Add the current number to our hash table
        numToIndex[nums[i]] = i

def twoSumLoopsAll(nums, target):
    result = []
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                result.append([i, j])
    return result

def twoSumDictAll(nums, target):
    seen = {}
    pairs = []

    for i in range(len(nums)):
        num = nums[i]
        diff = target - num
        if diff in seen:
            for old_index in seen[diff]:
                pairs.append([old_index, i])

        if num not in seen:
            seen[num] = []
        seen[num].append(i)

    return pairs
def main():
    nums = [2, 7, 11, 15, 7, 3, 2]
    target = 9

    answer = twoSumLoops(nums, target)
    print(answer)
    answer = twoSumDict(nums, target)
    print(answer)
    answer = twoSumLoopsAll(nums, target)
    print(answer)
    answer = twoSumDictAll(nums, target)
    print(answer)

if __name__ == "__main__":
    main()