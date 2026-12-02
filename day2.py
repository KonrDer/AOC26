from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parent


#waypoints appear in repeating pattern of r,o,y,g,b,v
#logic: since to reach the next available input you need to travel at most 6 positions
# we could create a buffer string of 6 time the length of the program
# then we transform the pattern by adding .* between each letter and then matching this combined string on buffer



def task1(program : str):
    n : int = len(program)
    buffer : str = n * "roygbv"
    pattern : str = ""
    for letter in program:
        # import: non-greedy search!
        pattern += (letter + ".*?")
    pattern = ".+?" + pattern
    result = re.search(pattern=pattern, string=buffer)
    # print(f"buffer: {buffer}")
    # print(f"pattern: {pattern}")
    return result

## regex seems impossible here
def task2(program : str):
    n : int = len(program)
    buffer : str = n * "roygbv"
    distance : int = 0

    num_r : int = len(re.findall("r", program))
    num_o : int = len(re.findall("o"),program)
    num_y : int = len(re.findall("y"), program)
    num_g : int = len(re.findall("g", program))
    num_b : int = len(re.findall("b"), program)
    num_v : int = len(re.findall("v"), program)

    for i in range(num_r):
        


    return distance

if __name__ == "__main__":

    puzzle : str = ""

    with open(BASE_DIR / "inputs" / "day2.txt") as file:
        puzzle = file.readline().strip()

    ## TASK 1
    test_puzzle = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
    test_program1 = "obbvb"
    test_program2 = "roygbv"
    test_program3 = "vbgyor"
    test_program4 = "vvvvvv"

    #print(task1(puzzle)[0])
    print(f"The solution for task 1 is:{len(task1(puzzle)[0])-1}\n")

    ## TASK 2
    test_task2_program1 = "rybryb"
    test_task2_program2 = 
    print(task2(test_task2_program1))