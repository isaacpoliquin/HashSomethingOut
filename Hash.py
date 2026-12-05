# Name: Isaac Poliquin
# Description: This assignment is a work in progress. 
#               I did not finish in time. All it does is read in the movies
#               and print the first four. This will be revised.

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

