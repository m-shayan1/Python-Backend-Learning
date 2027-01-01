# Helper functions to check even/odd and find max in a list

def is_even(num):
    return num % 2 == 0

def check_numbers(num_list):
    for n in num_list:
        if is_even(n):
            print(f"{n} is Even")
        else:
            print(f"{n} is Odd")

nums = [3, 8, 15, 22, 41]
check_numbers(nums)