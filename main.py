from bs4 import BeautifulSoup
from collections import Counter
import random


with open("colors.html","r", encoding="utf-8") as file:
    data =file.read()
 
soup = BeautifulSoup(data, "html.parser")
rows= soup.find("tbody").find_all("tr")

all_colors =[]

for row in rows:
    cells= row.find_all("td")
    day = cells[0].get_text(strip=True)
    colour_text=cells[1].get_text(strip=True)
    colours= [colour.strip().upper() for colour in colour_text.split(",") ]


    cleans_colours =[]

    for colour in colours:
        if colour == "BLEW":
            colour = "BLUE"
        elif colour == "ARSH":
            colour = "ASH"
        cleans_colours.append(colour)
    
    print(day, cleans_colours)
    all_colors.extend(cleans_colours)
    colour_count = Counter(all_colors)
   
    print("frequencise")

for cou, reg in colour_count.items():
    
    print(cou,"=",reg)

def mean_count():

    frequencies= list(colour_count.values())

    mean_values = sum(frequencies) / len(frequencies)

    print("\nmean_frequencies =", mean_values)

    mean_colour = min(colour_count, key=lambda c:abs(colour_count[c] - mean_values))

    print("\nmean_colour =", mean_colour)
    

mean_count()


def most_worn():
    top = colour_count.most_common(1)[0]
    most_worn_colour = top[0]
    frequencies = top[1]

    print("\nmost worn colour =", most_worn_colour)
    print("\nfrequencies =", frequencies)

most_worn()


def median_colour():
    sorted_colours = sorted(colour_count.items(), key=lambda x: x[1])

    # give me the index of the middle element”
    middle = len(sorted_colours) // 2
    
    middle_colours = sorted_colours[middle][0]

    print("\n median colours =",middle_colours)
median_colour()

def variance_colour():
    varians_freq = list(colour_count.values())

    varians_values = sum(varians_freq) / len(varians_freq)

    result= sum((x - varians_values) **2 for x in varians_freq) // len(varians_freq)
    print("\nvariance =",result)

variance_colour()


def probability_red():
   prop = colour_count["RED"]

   red_count= sum(colour_count.values())

   probability = prop / red_count

   print("\n red count =", prop)
   print("\ntotal count =", red_count)
   print("\nprobability in choosing red =", probability)
   print("\npercentage =", round(probability * 100, 2),"%")


probability_red()

def recursive_search(numbers,target,index=0):
    if index == len(numbers):
        return "not found"
    
    if numbers[index] == target:
        return f"found at position {index} "
    
    return recursive_search(numbers,target, index + 1)

nums= [4,2,3,6,9,7,1,10,15]
search = int(input("enter number to search"))

print(recursive_search(nums,search))

def generate_random():
    # generate 4 random binary digit  

    binary_num= ""

# prints four random binary numbers.
    for i in range(4):
        binary_num += str(random.randint(0,1))

# Convert string from base 2 into normal decimal number.
    decimal_num = int(binary_num,2)

    print("generate binary number =", binary_num)
    print("base 10 value =", decimal_num)

generate_random()

def fibonacci_sequence():
    a = 0
    b=1

    total = 0

    for i in range(50):
        total += a

        a,b = b, a + b
    print(" the fibonacci sequence =",total)
fibonacci_sequence()

