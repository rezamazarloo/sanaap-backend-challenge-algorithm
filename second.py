def has_circular_ones_with_py(binary_string, search_string):
    return search_string in binary_string + binary_string[: len(search_string) - 1]


def has_circular_ones_none_py(binary_string, search_string):
    binary_length = len(binary_string)
    search_length = len(search_string)

    if search_length > binary_length:
        return False

    for start_index in range(binary_length):
        match = True

        for offset in range(search_length):
            binary_index = (start_index + offset) % binary_length

            if binary_string[binary_index] != search_string[offset]:
                match = False
                break

        if match:
            return True

    return False


binary_string = "1010111"
search_string = "1111"

# binary_string = "110010001"
# search_string = "1111"

# binary_string = "0001111000"
# search_string = "1111"

# binary_string = "1000000011"
# search_string = "1111"


print(has_circular_ones_with_py(binary_string, search_string))
print(has_circular_ones_none_py(binary_string, search_string))
