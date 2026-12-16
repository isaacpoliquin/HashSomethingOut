# Name: Isaac Poliquin
# Description: 
# I looked online for hash functions that turn strings into integers.
# I found one called DJB2 which starts with 5381 (a prime number),
# multiplies it by 33 for each character in the string, and then adds the ascii value of each character in the string.
# This, I estimate, will cause the resulting hash values to be much more spread out then my previous hash function.
# For this third trial, I’m using the linear probing method.
# I also changed the size of the list of movies to be 19997, because it’s a prime number close to 20000.
# I vaguely remember the idea that if the size of the list is prime, then it works better. I honestly couldn’t tell you why this is though. 
# Results:
# MOVIE TITLE TABLE
# Amount of Wasted Space: 4997
# Number of Collisions: 41024
# Time Taken to Construct Hash Table = 0.11855480005033314

# QUOTE TABLE
# Amount of Wasted Space: 4997
# Number of Collisions: 21734
# Time Taken to Construct Hash Table = 0.8552069999277592
# The amount of collisions went way down from the last time I did linear probing, so my estimate was correct. 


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

for i in range(19997):
    table.append("None")
    table2.append("None")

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
        if table[hvalue] == "None":
            table[hvalue] = movies[i]
            check = False
        else:
            collisions += 1 
            hvalue += 1
            if hvalue == len(table):
                hvalue = 0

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
        if table2[hvalue] == "None":
            table2[hvalue] = movies[i]
            check = False
        else:
            collisions2 += 1 
            hvalue += 1
            if hvalue == len(table2):
                hvalue = 0

end2 = time.perf_counter()

for i in range(len(table)):
    if table[i] == "None":
        empty_slots += 1

for i in range(len(table2)):
    if table2[i] == "None":
        empty_slots2 += 1

print(f"MOVIE TITLE TABLE\nAmount of Wasted Space: {empty_slots}\nNumber of Collisions: {collisions}\nTime Taken to Construct Hash Table = {end-start}")
print(f"\nQUOTE TABLE\nAmount of Wasted Space: {empty_slots2}\nNumber of Collisions: {collisions2}\nTime Taken to Construct Hash Table = {end2-start2}")

