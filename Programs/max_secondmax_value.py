# Function to find maximum and second maximum value 
def find_max_and_smax(nums):
    if len(nums) < 2:
        return None, None 

    max = smax = float('-inf')

    for n in nums:
        if n > max:
            smax = max 
            max = n
        elif n > smax and n != max: # Skip duplicates of the absolute max 
            smax = n

    return max, smax 


if __name__ == "__main__":
    nums = [12, 45, 1, 78, 9, 78, 34]
    max, smax = find_max_and_smax(nums)
    print(f"Maximum value: {max}\nSecond maximum value: {smax}")