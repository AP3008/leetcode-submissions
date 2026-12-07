class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        # If there are 3 hamsters in a row, we can't feed so we automatically exit. 
        # If we see a hamster, we check the tile directly right of it. If it is a hamster and the hamster has not been fed already via the left we need to return -1. If it is empty we can place food there and we keep a flag saying that a hamster on the direct next time can be fed. If it is another blank we reverse the flag.
        # Instead of a flag we can just keep a prev. 

        # Another idea we can just try to group hamsters and treat this like a DP problem. Worst case we know that each hamster needs some food. So that is our upper bound, we need to find the case to subtract off the amount of food used. This can be done via finding hamsters that are within i-2 <= i <= i+2 indexes of it: In that case we can assume food is shared between them. If we find 3 hamsters in a row then we can return -1. We keep a tally of the hamsters and reset once all of those hamsters are fed. We then take a 

        # NEW SOLUTION: When we encounter a hamster we check right if it is "." we place a bucket so we skip two ahead. If the right is not valid, we look left if that is '.' then we place the bucket there. Since we are allowed to mutate the array we can make the dots B's to indicate food is there. Actually this step is unecessary because there will never be a case of a valid H needing food if we simply skip i+2 whenever we find a bucket. 

        res = 0
        i = 0

        while i < len(hamsters):
            if hamsters[i] == 'H':
                if i+1 < len(hamsters) and hamsters[i+1] == ".":
                    res+=1 
                    i+=2
                elif i-1 >= 0 and hamsters[i-1] == ".":
                    res+=1 
                else: return -1 
            i+=1 
        return res 
        