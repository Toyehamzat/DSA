def merge_sort(nums):
    if len(nums) < 2:
        return nums
    mid = len(nums) // 2
    left_half = merge_sort(nums[:mid])
    right_half = merge_sort(nums[mid:])
    return merge(left_half, right_half)


def merge(first, second):
    merged = []
    i = 0
    j = 0

    while i < len(first) and j < len(second):
        if first[i] <= second[j]:
            merged.append(first[i])
            i += 1
        else:
            merged.append(second[j])
            j += 1

    while i < len(first):
        merged.append(first[i])
        i += 1

    while j < len(second):
        merged.append(second[j])
        j += 1

    return merged
