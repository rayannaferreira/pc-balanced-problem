def balanced(numbers):
    sum_dict = {}
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            total = numbers[i] + numbers[j]
            if total in sum_dict:
                return {numbers[i], numbers[j]} | sum_dict[total]

            sum_dict[total] = {numbers[i], numbers[j]}

    return set()


assert balanced([3, 10, 4, 5, 2, 14]) == set([3, 2, 4, 5])

assert balanced([60, 0, 10, -35, 90]) == set()

assert balanced([]) == set()

print("All tests passed!")
print("Discuss time & space complexity if time remains.")
