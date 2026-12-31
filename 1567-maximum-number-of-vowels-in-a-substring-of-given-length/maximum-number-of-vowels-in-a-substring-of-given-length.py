class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = {'a', 'e', 'i', 'o', 'u'}
        
        tempCount = 0
        count = 0 
    	
        for i in range(len(s)):
            if s[i] in vowels:
                tempCount+=1
            
            if i >= k:
                if s[i-k] in vowels:
                    tempCount-=1

            
            count = max(count, tempCount)
            if count == k:
                return count

        return count