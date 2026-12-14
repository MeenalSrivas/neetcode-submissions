class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = {}
        i = 0
        max_frequency = 0
        longest = 0

        for j in range(len(s)):

            # Increase frequency of current character
            freq[s[j]] = freq.get(s[j], 0) + 1

            # Update maximum frequency
            max_frequency = max(max_frequency, freq[s[j]])

            # Shrink window if replacements exceed k
            while (j - i + 1) - max_frequency > k:
                freq[s[i]] -= 1
                i += 1

            # Update longest valid substring
            longest = max(longest, j - i + 1)

        return longest

        