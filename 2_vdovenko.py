
RED = "\033[31m"
BLUE = "\033[34m"
RESET = "\033[0m"


arr = [2, 9, 12, 13, 15, 12, 2, 0, 6, 6, 3, 2]


print(f"Масив {BLUE}12{RESET} елементів:")


for x in arr:
    print(f"{RED}{x}{RESET}", end=" ")
print()



k_str = input(f"Введіть номера елемента масиву: {RED}")
print(RESET, end="")

try:
    k = int(k_str)

    if 1 <= k <= len(arr):

        sub_arr = arr[:k+1]


        print(f"Масив {BLUE}{k}{RESET} елементів:")


        for x in sub_arr:
            print(f"{RED}{x}{RESET}", end=" ")
        print()


        is_sorted = True
        for i in range(len(sub_arr) - 1):
            if sub_arr[i] > sub_arr[i + 1]:
                is_sorted = False
                break

        if is_sorted:
            print("Впорядковано за зростанням")
        else:
            print("НЕ впорядковано за зростанням")
    else:
        print("Помилка: невірний номер!")

except ValueError:
    print("Помилка: введіть ціле число!")