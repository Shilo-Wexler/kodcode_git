# #q1

# def elements_sum(nums: list) -> float:
#     nums_sum = 0
#     for n in nums:
#         nums_sum += n
#     return nums_sum


# #q2

# def max_element(nums: list) -> int:
#     curr = nums[0]
#     for n in nums:
#         if n > curr:
#             curr = n
#     return curr


# #3

# def count_times(nums: list, val: int) -> int:
#     return sum([1 for n in nums if n == val])

#q4

# def reverst_lst(lst: list) -> list:
#     new_lst = []
#     for i in range(lst):
#         new_lst.append(lst.pop)
#     return new_lst

# #q5

# def rm_duplicate(lst: list) -> list:
#     new_list = []
#     for n in lst:
#         if n not in new_list:
#             new_list.append(n)

#     return new_list

# #q6

# def sec_large_element(nums: list) -> int:
#     curr = nums[0]
#     max_n = nums[0]
#     for n in nums:
#         if n > max_n:
#             max_n = n
#     for n in nums:
#         if n > curr and n != max_n:
#             curr = n
#     return curr if curr  else None

# #7

# def merge_sort(list1, list2):
#     new_list = []
#     i = 0
#     j = 0
#     while i < len(list1) and j < len(list2):
#         if list1[i] == list2[j]:
#             new_list.append(list1[i])
#             new_list.append(list2[j])
#             i += 1
#             j += 1
#         elif list1[i] < list2[j]:
#             new_list.append(list1[i])
#             i += 1
#         else:
#             new_list.append(list2[j])
#             j += 1
#     if i < len(list1) -1:
#         for k in range(i, len(list1)):
#             new_list.append(list1[k])
#         return new_list
#     for k in range(j, len(list2)):
#             new_list.append(list1[k])
#     return new_list


#q8


def rotate_list(lst, k):
    return lst[-(k %  len(lst)):] + lst[ : -(k % len(lst))]

a = [1,2,3,4,5]
print(rotate_list(a, 8))
