class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        i = 0
        longest_subs = 0

        for j in range(len(s)):

            # If duplicate is found, shrink the window
            while s[j] in seen:
                seen.remove(s[i])
                i += 1

            # Add the current character
            seen.add(s[j])

            # Calculate current window length
            current_count = j - i + 1

            # Update maximum length
            if current_count > longest_subs:
                longest_subs = current_count

        return longest_subs

        