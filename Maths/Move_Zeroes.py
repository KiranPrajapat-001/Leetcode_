
def moveZeroes(nums):
    j = 0

    for i in range(len(nums)):
        if nums[i] != 0:
            nums[j] = nums[i]
            j += 1

    while j < len(nums):
        nums[j] = 0
        j += 1

nums = list(map(int, input("Enter numbers separated by spaces: ").split()))

moveZeroes(nums)
print(nums)
