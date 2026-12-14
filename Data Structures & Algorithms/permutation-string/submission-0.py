from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)

        if k > len(s2):
            return False

        freq = Counter(s1)
        freq_s2 = Counter()

        i = 0

        for j in range(len(s2)):

            # Add incoming character
            freq_s2[s2[j]] += 1

            # Shrink window if it exceeds k
            if j - i + 1 > k:
                freq_s2[s2[i]] -= 1

                if freq_s2[s2[i]] == 0:
                    del freq_s2[s2[i]]

                i += 1

            # Compare frequencies
            if freq == freq_s2:
                return True

        return False
