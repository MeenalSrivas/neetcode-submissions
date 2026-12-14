class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(t) > len(s):
            return ""

        freq_t = Counter(t)
        freq_s = Counter()

        have = 0
        need = len(freq_t)

        i = 0
        min_length = float('inf')
        start = 0

        for j in range(len(s)):

            # Expand window
            char = s[j]
            freq_s[char] += 1

            if char in freq_t and freq_s[char] == freq_t[char]:
                have += 1

            # Shrink while window is valid
            while have == need:

                # Update minimum window
                if j - i + 1 < min_length:
                    min_length = j - i + 1
                    start = i

                left_char = s[i]
                freq_s[left_char] -= 1

                if left_char in freq_t and freq_s[left_char] < freq_t[left_char]:
                    have -= 1

                i += 1

        if min_length == float('inf'):
            return ""

        return s[start:start + min_length]