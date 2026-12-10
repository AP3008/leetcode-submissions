class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # So the thing that we need to understand is that a number further down in operations could be a number that has been changed, so we would need to go back and change it to the new value. The simplest way to do this is to perform a DFS at each value, so we have an adj list which connects 1 number to another (assuming that operations[i][0] is unique within the 0th col of the array). 
        # second attempt, try a hashmap that maps nums to its index. We iterate through the operations and we grab the index of the from value in operations and set nums[i] = to value in operations. Then we can delete that key because it doesn't exits in the array. We can then need to add the new value to the array and it's index. 

        pos = { n:i for i, n in enumerate(nums) }
        for f,t in operations:
            i = pos[f]
            nums[i] = t
            del pos[f]
            pos[t] = i
        return nums


        