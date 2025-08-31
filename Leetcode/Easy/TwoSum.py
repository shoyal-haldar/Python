class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # creats a hashmap
        val2index = {}
        for i in range(0,len(nums)):
            # get one value from the list. by eq traget = x + y
            val1 = target - nums[i]
            #  checks if value val1 is present in the hashmap.
            if val1 in val2index :
                # if val1 exist in val2index then return the list of index of the number whoes addition result in target. i.e. val1 and i here
                return [val2index[val1],i]
            #  if no val1 is found there store the current value with its index in the hashmap
            val2index[nums[i]] = i
        #  if no pair found return empty list
        return[]
    
# Time complexity is O(n) as we traverse the list containing n elements only once. Each look up in the hash map costs only O(1) time.
# Space complexity is O(n) as we need to store up to n elements in the hash
