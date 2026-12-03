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
# logic, we start with an r, if possible and move along how many r we have
# since the cycle repeats we land at an r until we have none, so num_r times * 6
# then we check for a v, if that does not exist 
def task2(program : str):
    distance : int = 0
    string_order : str = "roygbv"
    distances : dict[str,int] = {}
    for i in range(len(string_order)):
        for j in range(len(string_order)):
            distances[string_order[i]+string_order[j]] = (j-i) % 6

    num_r : int = len(re.findall("r", program))
    num_o : int = len(re.findall("o",program))
    num_y : int = len(re.findall("y", program))
    num_g : int = len(re.findall("g", program))
    num_b : int = len(re.findall("b", program))
    num_v : int = len(re.findall("v", program))

    waypoints : dict[str, int]= {"r":num_r, "o":num_o, "y":num_y, "g":num_g, "b":num_b, "v":num_v}
    current = "r"
    target = "r"
    
    while list(waypoints.values()) != [0,0,0,0,0,0]:
        print(list(waypoints.values()))
        remaining_waypoints = ""
        for i in range(len(string_order)):
            if list(waypoints.values())[i] != 0:
                remaining_waypoints += string_order[i]

        furthest_distance = 0
        for j in range(len(remaining_waypoints)):
            if distances[current + remaining_waypoints[j]] > furthest_distance:
                target= remaining_waypoints[j]
                furthest_distance = distances[current+ remaining_waypoints[j]]
        distance += (waypoints[current]-1)* 6
        distance += furthest_distance

        waypoints[current] = 0
        current = target   

    return distance + 6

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
    test_task2_program2 = "vrvbvg"
    test_task2_program3 = "groovyyoyo"
    test_task2_program4 = "roygbvroygbvroygbv"
    print(task2(puzzle))