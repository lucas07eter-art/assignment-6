def remove_odd_numbers(number_list):
    new_list = []

    for number in number_list:
        if number % 2 == 0:
            new_list.append(number)

    return new_list


def main():
    original_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    cut_down_list = remove_odd_numbers(original_list)

    print("Original list:", original_list)
    print("List without odd numbers:", cut_down_list)


main()