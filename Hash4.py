# Name: Isaac Poliquin
# Description: 
# This has the same hash function as Hash 3, and the only difference between the two is that this one uses the linked list method.
# I also kept the size of the hash table at 3000 so I could compare it to Hash 2.
# Results:
# Amount of Wasted Space: 277
# Number of Collisions: 12277
# Time Taken to Construct Hash Table = 0.1800336999585852

# QUOTE TABLE
# Amount of Wasted Space: 325
# Number of Collisions: 12325
# Time Taken to Construct Hash Table = 1.4158983000088483

# This has much less wasted space and a few fewer collisions than Hash 2, but for some reason took more time. But we aren’t optimizing for time, so a win is a win. 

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
    hvalue = 5381
    #Hash function: starts with 5381, multiplies it by 33 for each character in the string and adds the ascii value of each character in the string, then mods by the length of the table. 
    for char in movies[i]['movie_title']:
        hvalue = hvalue*33
        hvalue += ord(char)
    hvalue = (hvalue % len(table)) - 1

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
    hvalue = 5381
    #Hash function: starts with 5381, multiplies it by 33 for each character in the string and adds the ascii value of each character in the string, then mods by the length of the table. 
    for char in movies[i]['quote']:
        hvalue = hvalue*33
        hvalue += ord(char)
    hvalue = hvalue % len(table)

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
