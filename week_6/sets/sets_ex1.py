
# #q1

# def remove_dup(s: list) -> set:
#     return set(s)


# #q2

# def count_uniqe(l: list) -> int:
#     return sum([1 for i in set(l)])

# #q3

# def in_buth(l1, l2) -> list:
#     return list(sorted(set(l1) & set(l2)))

# #q4

# def qsor(l1, l2) -> list:
#     return list(sorted(set(l1) ^ set(l2)))

# #q5

# def is_in(l1, l2) -> bool:
#     return lse(t1) == set(l2)

# #q6

# def check_distinc(s: str) -> bool:
#     return len(list(s)) == len(set(s)) 

# #q7

# def repeat_element(l: list):
#     i , l = len(l) - len(set(l)), sorted(l)
#     return None if not i else l[i]

# #q8

# def distinct_word(word: str) -> int:
#     return sum([len(list(w)) == len(set(w)) for w in word.split])

# #q9

# def find_paitrs(l: list, target: int) -> bool:
#     seen = set()
#     for num in l:
#       if target - num in seen:
#          return True  
#       seen.add(num)
#     return False

#q10

def symetric_diff(l1, l2):
    return sorted(list(set(l1) - set(l2)) + list(set(l2) - set(l1)))


