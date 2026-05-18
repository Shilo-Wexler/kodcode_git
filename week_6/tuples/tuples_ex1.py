# #q1

# def get_sum(t: tuple) -> int:
#     sum_t = 0
#     for n in t:
#         sum_t += n
#     return sum_t


# #q2

# def get_sum(t: tuple) -> int:
#     max_t = t[0]
#     for n in t:
#         max_t = n if n > max_t else max_t
#     return max_t

# #q3

# def count(t: tuple, val: int) -> int:
#     return sum ([n == val for n in t])

# #q4

# def revers_t(t: tuple) -> tuple:
#     new_t = tuple()
#     for n in reversed(t):
#         new_t = new_t + (n,)
#     return new_t

#q5

# def swap_pairs(t: tuple) -> tuple:
#     new_t = tuple()
#     for i in range(len(t) - 1):
#         if i % 2 == 0:
#             new_t = new_t + (t[i+1], t[i])
#     return new_t


# #q6
# def min_max(t: tuple) -> tuple:
#     t_max, t_min = t[0], t[0]

#     for n in t:
#         if n > t_max:
#             t_max = n
#         if n < t_min:
#             t_min = n
#     return t_min, t_max

# #q7

# def distance(point1: tuple, point2: tuple) -> float:
#     return ((point1[0] - point2[0])**2 +(point1[1] - point2[1])**2) ** 0.5

# #q8

# def marge(t1, t2):
#     return tuple(sorted(t1 + t2))

# #q9
# def count_elements(t):
#     new_t = tuple()
#     for i in range(len(t)):
#         w = letter_count(t, i)
#         if w not in new_t:
#             new_t = new_t + (w,)
#     return new_t

# def letter_count(t, i):
#     count = 0
#     for l in t:
#         if l == t[i]:
#             count += 1
#     return t[i], count


# #q10

# def rotate(t, k):
#     return t[- k % len(t):]+ t[: - k % len(t)]





