# HashSomethingOut
Hash Table Homework Assignment for COS 226

Wasted space in order of best to worst:
Hash 4, Hash 2, Hash 3, Hash 1, Hash 5

Collisions in order of least to most:
Hash 4, Hash 2, Hash 3, Hash 5, Hash 1

Overall, it’s clear to see that Hash 4 was the best. Hash 4 and Hash 2 both used the linked list method, which resulted in considerably fewer collisions and allowed for less wasted space. I think this proves that the linked list method was better than the linear probing method for this particular dataset. Hash 3 worked considerably better than Hash 1, and Hash 4 did better than Hash 2, proving that the internet’s “DJB2” hash function was much better than the ones I thought of myself. The final hash function I put in Hash 5 I thought would be good because I thought it would make the process have much fewer collisions than the other hash functions, but I was definitely wrong. The only one it was better than was my original idea of just taking the ascii value and multiplying it by 10. 
