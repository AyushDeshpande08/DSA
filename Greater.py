def next_greater_element(nums1: list[int], nums2: list[int]) -> list[int]:
    next_map = {}
    stack = []
    for num in nums2:
        while stack and stack[-1] < num:
            next_map[stack.pop()] = num
        stack.append(num)
    return [next_map.get(x, -1) for x in nums1]