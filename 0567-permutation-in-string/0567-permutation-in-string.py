class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False 
        
        s1_freq = {}
        window_freq = {}

        for char in s1 :
            s1_freq[char] = s1_freq.get(char , 0) + 1 

        left = 0
        window_size = len(s1)

        for right in range(len(s2)):
            char = s2[right]
            window_freq[char] = window_freq.get(char, 0 ) + 1 

            if right - left + 1 > window_size:
                char_left = s2[left]
                window_freq[char_left] -= 1 


                if window_freq[char_left] == 0:
                    del window_freq[char_left]
                    
                left += 1 

            if window_freq == s1_freq:
                return True 

        return False 