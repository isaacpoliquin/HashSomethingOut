# Name: Isaac Poliquin
# Description: For this first attempt, I used linear probing. My hash function works by finding the askii values of each character in the title of the movie, multiplying that number by 10, and then mod by the length of the table to make sure it fits inside the table. I chose this because it's the simplest idea I could think of. 
# I also experimented with the size of the hash table itself. If I make it larger than the total amount of movies, it adds a bunch of wasted space but makes the process much faster. I chose the table to be size 20000, which is 5000 more than the size of the table, after some brief experimentation. 
# MOVIE TITLE TABLE
# Amount of Wasted Space: 5000
# Number of Collisions: 1089483
# Time Taken to Construct Hash Table = 0.31681799999205396

# QUOTE TABLE
# Amount of Wasted Space: 5000
# Number of Collisions: 1974796
# Time Taken to Construct Hash Table = 1.5853955000056885
# As you can see, there were tons of collisions, so there is lots of room for improvement here.


import time

categories = ["movie_title","genre","release_date","director","box_office_revenue","rating","duration_minutes","production_company","quote"]

def split_line(line):
    fields = []
    current = ""
    in_quotes = False

    for ch in line:
        if ch == '"':
            in_quotes = not in_quotes
        elif ch == "," and not in_quotes:
            fields.append(current.strip())
            current = ""
        else:
            current += ch

    fields.append(current.strip())
    return fields

def parse_movies(file):
    movies = []
    data = open(file, "r", encoding="utf-8")
    next(data)
    for line in data:
        line = line.rstrip("\n")
        if not line:
            continue
        fields = split_line(line)

        movie = {}
        for i in range(len(categories)):
            if i < len(fields):
                movie[categories[i]] = fields[i]
            else:
                movie[categories[i]] = ""
        movies.append(movie)
    return movies

# def hashvalue(text):
#     total = 0
#     for ch in text:
#         total += ord(ch)
#     return total

Table_Size = 1500

movies = parse_movies("MOCK_DATA.csv")

for movie in movies[:4]:
    print(movie)



table = []
table2 = []

for i in range(20000):
    table.append("None")
    table2.append("None")

#Movie Title Hash Table Construction

collisions = 0
empty_slots = 0
start = time.perf_counter()

for i in range(len(movies)):
    hvalue = 0
    # print(movies[i]['movie_title'])
    #Hash function: add the askii values of the characters in the title, multiply by 10, then modulo by size of the table
    for char in movies[i]['movie_title']:
        hvalue += ord(char)
    hvalue = hvalue * 10
    hvalue = hvalue % len(table)

    # print(hvalue)

    check = True

    while(check):
        if table[hvalue] == "None":
            table[hvalue] = movies[i]
            check = False
        else:
            collisions += 1 
            hvalue += 1

end = time.perf_counter()

#Movie Quote Hash Table Construction

collisions2 = 0
empty_slots2 = 0
start2 = time.perf_counter()

for i in range(len(movies)):
    hvalue = 0
    #Hash function: add the askii values of the characters in the title, multiply by 10, then modulo by size of the table
    for char in movies[i]['quote']:
        hvalue += ord(char)
    hvalue = hvalue * 10
    hvalue = hvalue % len(table2)

    check = True

    while(check):
        if table2[hvalue] == "None":
            table2[hvalue] = movies[i]
            check = False
        else:
            collisions2 += 1 
            hvalue += 1

end2 = time.perf_counter()

for i in range(len(table)):
    if table[i] == "None":
        empty_slots += 1

for i in range(len(table2)):
    if table2[i] == "None":
        empty_slots2 += 1

print(f"MOVIE TITLE TABLE\nAmount of Wasted Space: {empty_slots}\nNumber of Collisions: {collisions}\nTime Taken to Construct Hash Table = {end-start}")
print(f"\nQUOTE TABLE\nAmount of Wasted Space: {empty_slots2}\nNumber of Collisions: {collisions2}\nTime Taken to Construct Hash Table = {end2-start2}")

