from collections import Counter

class Solution:
    def findSubstring(self, s, words):

        if not s or not words:
            return []

        word_len = len(words[0])
        word_count = len(words)
        total_len = word_len * word_count

        if len(s) < total_len:
            return []

        # Required frequency of each word
        target = Counter(words)

        result = []

        # Try each possible alignment of word boundaries
        for offset in range(word_len):

            left = offset
            seen = Counter()
            count = 0

            # Move right in word-sized steps
            for right in range(offset, len(s) - word_len + 1, word_len):

                word = s[right:right + word_len]

                # Case 1: Word is not in the required list
                if word not in target:
                    seen.clear()
                    count = 0
                    left = right + word_len
                    continue

                # Case 2: Word is valid
                seen[word] += 1
                count += 1

                # Remove excess occurrences
                while seen[word] > target[word]:

                    left_word = s[left:left + word_len]

                    seen[left_word] -= 1
                    count -= 1

                    left += word_len

                # Found all required words
                if count == word_count:

                    result.append(left)

                    # Move window forward to find overlapping matches
                    left_word = s[left:left + word_len]

                    seen[left_word] -= 1
                    count -= 1

                    left += word_len

        return result
