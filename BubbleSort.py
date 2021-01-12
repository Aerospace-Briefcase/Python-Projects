nums = [5,4,8,6,3,7]


def sort(list):
    for i in range(len(nums) - 1, 0, -1):
        for j in range(i):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1]= nums[j + 1] , nums[j]
sort(nums)

print(nums)

