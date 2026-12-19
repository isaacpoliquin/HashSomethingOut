# Name: Isaac Poliquin
# Description:
# Instead of looking up a hash function, this next one I’m going to try to think of myself. 
# This hash function works by looking at the first character of the quote, taking its askii value minus 65, and multiplying that by 741. 
# Once that's done, it'll look at the second character in the quote, take its askii value minus 97, multiply that by 28, and add that to the first value. 
# That way, each quote is given its key based on its first two characters, with room for 27 repeats for each combination of two characters.
# Also, there's like a million edge cases that are handled, like if the quote starts with a quotation mark or a lowercase letter or a number.
# I’m choosing this approach because I think it will be more effective than randomly multiplying values together and modding that by the size of the table. 
# This also uses the linear probing method. 

# Results:
# MOVIE TITLE TABLE
# Amount of Wasted Space: 6000
# Number of Collisions: 6380580
# Time Taken to Construct Hash Table = 6.169520700001158

# QUOTE TABLE
# Amount of Wasted Space: 6000
# Number of Collisions: 15415863
# Time Taken to Construct Hash Table = 6.166865400009556

# This really did not work well at all, with collisions, wasted space, and time going way up. Thinking up my own idea did not work out like I thought it would.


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

for i in range(21000):
    table.append("None")
    table2.append("None")

#Movie Title Hash Table Construction

collisions = 0
empty_slots = 0
start = time.perf_counter()

for i in range(len(movies)):
    hvalue = 0

    # This hash function works by looking at the first character of the movie title, taking its askii value minus 65, and multiplying that by 741. 
    # Once that's done, it'll look at the second character in the movie title, take its askii value minus 97, multiply that by 28, and add that to the first value. 
    # That way, each movie title is given its key based on its first two characters, with room for 27 repeats for each combination of two characters. 
    # Also, there's like a million edge cases that are handled, like if the movie starts with a quotation mark or a lowercase letter or a number. 

    if len(movies[i]['movie_title']) >1:
        if movies[i]['movie_title'][0] == "\"":
            hvalue = (741*26)
            hvalue += ((ord(movies[i]['movie_title'][1])-65)*28)
        elif movies[i]['movie_title'][1] == " ":
            if ((ord(movies[i]['movie_title'][0])-97)*741)+(26*28) > 0:
                if (ord(movies[i]['movie_title'][0])-97) > 27:
                    hvalue = (741*26)
                else:
                    hvalue = ((ord(movies[i]['movie_title'][0])-97)*741)+(26*28)
            else: 
                hvalue = ((ord(movies[i]['movie_title'][0])-65)*741)+(26*28)
        else:
            if (ord(movies[i]['movie_title'][0]) > 65) and (ord(movies[i]['movie_title'][0]) < 96):
                hvalue = ((ord(movies[i]['movie_title'][0])-65)*741)+((ord(movies[i]['movie_title'][1])-97)*28)
            elif ((ord(movies[i]['movie_title'][0]) > 96 ) and (ord(movies[i]['movie_title'][0]) < 125)) or ( movies[i]['movie_title'][0] == "\'"):
                hvalue = ((ord(movies[i]['movie_title'][1])-97)*741)+((ord(movies[i]['movie_title'][2])-97)*28)
            else:
                hvalue = (741*26)
    else:
        hvalue = (741*26)

    check = True

    while(check):
        if table[hvalue] == "None":
            table[hvalue] = movies[i]
            check = False
        else:
            collisions += 1 
            hvalue += 1
            if hvalue > len(table):
                hvalue = 0
                

end = time.perf_counter()

#Movie Quote Hash Table Construction

collisions2 = 0
empty_slots2 = 0
start2 = time.perf_counter()

for i in range(len(movies)):
    hvalue = 0

    # This hash function works by looking at the first character of the quote, taking its askii value minus 65, and multiplying that by 741. 
    # Once that's done, it'll look at the second character in the quote, take its askii value minus 97, multiply that by 28, and add that to the first value. 
    # That way, each quote is given its key based on its first two characters, with room for 27 repeats for each combination of two characters.
    # Also, there's like a million edge cases that are handled, like if the quote starts with a quotation mark or a lowercase letter or a number. 
    
    if len(movies[i]['quote']) >1:
        if movies[i]['quote'][0] == "\"":
            hvalue = (741*26)
            hvalue += ((ord(movies[i]['quote'][1])-65)*28)
        elif movies[i]['quote'][1] == " ":
            if ((ord(movies[i]['quote'][0])-97)*741)+(26*28) > 0:
                if (ord(movies[i]['quote'][0])-97) > 27:
                    hvalue = (741*26)
                else:
                    hvalue = ((ord(movies[i]['quote'][0])-97)*741)+(26*28)
            else: 
                hvalue = ((ord(movies[i]['quote'][0])-65)*741)+(26*28)
        else:
            if (ord(movies[i]['quote'][0]) > 65) and (ord(movies[i]['quote'][0]) < 96):
                hvalue = ((ord(movies[i]['quote'][0])-65)*741)+((ord(movies[i]['quote'][1])-97)*28)
            elif ((ord(movies[i]['quote'][0]) > 96 ) and (ord(movies[i]['quote'][0]) < 125)) or ( movies[i]['quote'][0] == "\'"):
                hvalue = ((ord(movies[i]['quote'][1])-97)*741)+((ord(movies[i]['quote'][2])-97)*28)
            else:
                hvalue = (741*26)
    else:
        hvalue = (741*26)

    check = True

    while(check):
        if table2[hvalue] == "None":
            table2[hvalue] = movies[i]
            check = False
        else:
            collisions2 += 1 
            hvalue += 1
            if hvalue > len(table2):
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
