
# #q1

# def sum_dict(d: dict) -> int:
#     sum_d = 0
#     for n in d.values():
#         sum_d += n
#     return sum_d


# #q2

# def max_val(d: dict) -> str:
#     return max(d, key=d.get)

# #q3

# from collections import Counter

# def count_chars(s: str) -> dict:
#     return Counter(s)


# #q4

# def swap_key_val(d: dict) -> dict:
#     new_dict = dict()
#     for k, v in d.items():
#         new_dict[v] = k
#     return new_dict

# #q5

# def merge(d1: dict, d2: dict) -> dict:
#     new_dict = d1
#     new_dict.update(d2)
#     return new_dict


# #q6

# def mapp_values(d: dict, n: int) -> dict:
#     new_dict = dict()
#     for k, v in d.keys():
#         if v > n:
#             new_dict[k] = v
#     return new_dict

# #q7

# def dictionary(words: list) -> dict:
#     words_dict = dict()
#     for w in words:
#         words_dict.setdefault(w[0], []).append(w)
#     return words_dict


# #q8

# def count_words(words: str) -> dict:
#      words = words.split
#      words_dict = dict()
#      for w in words:
#          words_dict.setdefault(w, 0)
#          words_dict [w] +=1
#      return words_dict

# #q9

# def paire_keys(d1, d2) -> list:
#     return sorted([k for k in d1 if k in d2])

#q10

def most_common(d):
    values = sorted(list(d.values()))
    max_all = 0
    cuurnt_max = 0
    currnt_val = values[0]
    for n in values:
        if n == currnt_val:
            cuurnt_max += 1
        elif max_all < cuurnt_max:
            max_all = cuurnt_max
            cuurnt_max = 0
        else:
            cuurnt_max = 0
        



