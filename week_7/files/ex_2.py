import os


FILE_NANE = 'grades.txt'
OUTPUT_FILE = 'result.txt'
def create_grades(filename: str) -> None:
    students = [
        ("Dan", [85, 90, 78]),
        ("MOMO", [92, 88, 95]),
        ("Yoni", [70, 65, 80]),
        ("Avi", [100, 95, 98]),
        ("Sara", [60, 72, 68]),
        ]
    
    with open(filename, 'w', encoding='utf-8') as f:
        for s in students:
            f.write(f"{s[0]},{','.join(map(str, s[1]))}\n")


def calculate_average(filename: str) -> dict:
    res = dict()
    if not os.path.exists(filename):
        return res
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            student = line.split(',')
            ave_grade = sum( map( int , student[1:]) ) / (len(student)-1)
            res[student[0]] = round(ave_grade, 2)
    return res

def save_results(averages: dict, output_filename: str) -> None:
    
    with open(output_filename, 'w', encoding='utf-8') as f:
        f.write("HEAD LINE\n")
        sort_dict = get_sord_dict(averages)
        for k, v in sort_dict.items():
            f.write(f"{k},{v}\n")
        f.write("STATS\n")
        f.write(f"{get_average(sort_dict)}\n")
        f.write(f"{find_max(sort_dict)}\n")
        f.write(f"{find_min(sort_dict)}\n")
        f.write(f"{count_passses(sort_dict)}\n")

            
def get_sord_dict(averages: dict) -> dict:
    ave_sort = sorted( averages.items(), key= lambda ave: ave[1], reverse=True)
    return {t[0]: t[1] for t in ave_sort}

def get_average(averages: dict) -> float:
    return sum([g for g in averages.values()]) / len(averages)

def find_min(sort_averages: dict) -> tuple:
    return (list(sort_averages.items())[-1])

def find_max(sort_averages: dict) -> tuple:
    return (list(sort_averages.items())[0])

def count_passses(averages: dict) -> tuple:
    return sum([v > 60 for v in averages.values()])
