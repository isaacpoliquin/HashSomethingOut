# Name: Isaac Poliquin
# Description: This hash table uses the same hash function as the first hash table.
#              The only difference is that this one uses the linked list method instead of linear probling. 
#              I also changed the size of the tables to 3000 instead of 20000 to minimize empty spaces.  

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


movies = parse_movies("MOCK_DATA.csv")

table = []
table2 = []

for i in range(3000):
    table.append(["None"])
    table2.append(["None"])

#Movie Title Hash Table Construction

collisions = 0
empty_slots = 0
start = time.perf_counter()

for i in range(len(movies)):
    hvalue = 0
    #Hash function: add the askii values of the characters in the title, multiply by 10, then modulo by size of the table
    for char in movies[i]['movie_title']:
        hvalue += ord(char)
    hvalue = hvalue * 10
    hvalue = hvalue % len(table)

    # print(hvalue)

    check = True
    
    while(check):
        if table[hvalue][0] == "None":
            table[hvalue][0] = movies[i]
            check = False
        else:
            table[hvalue].append(movies[i])
            collisions += 1
            check = False
            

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
        if table2[hvalue][0] == "None":
            table2[hvalue][0] = movies[i]
            check = False
        else:
            table2[hvalue].append(movies[i])
            collisions2 += 1
            check = False

end2 = time.perf_counter()

for i in range(len(table)):
    if table[i] == ["None"]:
        empty_slots += 1

for i in range(len(table2)):
    if table2[i] == ["None"]:
        empty_slots2 += 1

print(f"MOVIE TITLE TABLE\nAmount of Wasted Space: {empty_slots}\nNumber of Collisions: {collisions}\nTime Taken to Construct Hash Table = {end-start}")
print(f"\nQUOTE TABLE\nAmount of Wasted Space: {empty_slots2}\nNumber of Collisions: {collisions2}\nTime Taken to Construct Hash Table = {end2-start2}")
