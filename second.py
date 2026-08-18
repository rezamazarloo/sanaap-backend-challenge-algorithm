def has_circular_ones_with_py(binary_string, search_string):
    return search_string in binary_string + binary_string[: len(search_string) - 1]


def has_circular_ones_none_py(binary_string, search_string):
    extended_binary_string = binary_string + binary_string[: len(search_string) - 1]

    extended_length = len(extended_binary_string)
    search_length = len(search_string)

    for bit_index in range(extended_length - search_length + 1):
        if (
            extended_binary_string[bit_index : bit_index + search_length]
            == search_string
        ):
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
