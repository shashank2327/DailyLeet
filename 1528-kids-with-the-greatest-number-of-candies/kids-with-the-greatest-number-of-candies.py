class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max_candies = max(candies) #takes the maximum value of the element present int the list


        result = []
        
        for i in range(len(candies)):
            if (candies[i] + extraCandies >= max_candies):
                result.append(True)
            else:
                result.append(False)

        return result
        