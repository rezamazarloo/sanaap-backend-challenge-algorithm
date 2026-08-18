def first_longest_unique_substring(s):
    longest_str = ""
    for inex, char in enumerate(s):
        new_str_list = [char]
        for next_char in s[inex + 1 :]:
            if next_char not in new_str_list:
                new_str_list.append(next_char)
            else:
                break
        new_str = "".join(new_str_list)
        if len(new_str) > len(longest_str):
            longest_str = new_str
    return longest_str, len(longest_str)


def all_longest_unique_substrings(s):
    all_substr_list = []
    for inex, char in enumerate(s):
        new_str_list = [char]
        for next_char in s[inex + 1 :]:
            if next_char not in new_str_list:
                new_str_list.append(next_char)
            else:
                break
        new_str = "".join(new_str_list)
        all_substr_list.append(new_str)
    max_len = len(max(all_substr_list, key=len))
    longest_substr_list = []
    for substr in all_substr_list:
        if len(substr) == max_len and substr not in longest_substr_list:
            longest_substr_list.append(substr)
    return longest_substr_list, max_len


s = "ABCABCFKAB"
# s = "AAAAA"
# s = "ABCDE"
# s = "112233"
# s = "Hello, World!"
# s = "mississippi"

substr, length = first_longest_unique_substring(s)
print("raw string: ", s)
print("first longest unique substring: ", substr)
print("length: ", length)

print("\n")

substr_list, length = all_longest_unique_substrings(s)
print("raw string: ", s)
print("all longest unique substrings: ", substr_list)
print("length: ", length)
