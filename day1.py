from pathlib import Path 

BASE_DIR = Path(__file__).resolve().parent

frequency_table_ids : dict[str,int] = {}

with open(BASE_DIR / "inputs" / "day1.txt") as file:
    for line in file:
        stripped_line = line.strip("\n")
        if frequency_table_ids.get(stripped_line) is not None:
            frequency_table_ids[stripped_line] +=1
        else:
            frequency_table_ids[stripped_line] = 1

def three_most_common_items(frequency_table : dict[str, int]) -> list[tuple[str,int]]:
    max_1, max_1_count = "", 0
    max_2, max_2_count = "", 0
    max_3, max_3_count = "", 0

    for k,v in frequency_table.items():
        if v > max_1_count:
            max_3_count = max_2_count
            max_3 = max_2
            max_2_count = max_1_count
            max_2 = max_1
            max_1_count = v
            max_1 = k
        elif v > max_2_count:
            max_3_count = max_2_count
            max_3 = max_2
            max_2_count = v
            max_2 = k
        elif v > max_3_count:
            max_3_count = v
            max_3 = k
        else:
            continue
    return [(max_1, max_1_count), (max_2, max_2_count), (max_3, max_3_count)]
        


def three_least_common_items(frequency_table: dict[str, int]) -> list[tuple[str, int]]:
    common_items = three_most_common_items(frequency_table)
    min_1, min_1_count = common_items[0]
    min_2, min_2_count = common_items[0]
    min_3, min_3_count = common_items[0]
    for k,v in frequency_table.items():
            if v < min_1_count:
                min_3_count = min_2_count
                min_3 = min_2
                min_2_count = min_1_count
                min_2 = min_1
                min_1_count = v
                min_1 = k
            elif v < min_2_count:
                min_3_count = min_2_count
                min_3 = min_2
                min_2_count = v
                min_2 = k
            elif v < min_3_count:
                min_3_count = v
                min_3 = k
            else:
                continue
    return [(min_1, min_1_count), (min_2, min_2_count),(min_3, min_3_count) ]



if __name__ == "__main__":
    #Task1

    most_common_items = three_most_common_items(frequency_table_ids)

    print(f"Contraptions: {most_common_items[0][0]}, count: {most_common_items[0][1]}")
    print(f"gizmos: {most_common_items[1][0]}, count: {most_common_items[1][1]}")
    print(f"apparatues: {most_common_items[2][0]}, count: {most_common_items[2][1]} ")

    #print(int(max_1) * int(max_2) * int(max_3))

    # Task 2
    print(three_least_common_items(frequency_table_ids))
    

