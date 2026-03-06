import random
def minsumpositionrecursive(arr, start=0, best_pos=0, best_sum=None):
    if start > len(arr) - 10:
        return best_pos
    current_sum = sum(arr[start:start+10])
    if best_sum is None or current_sum < best_sum:
        best_sum = current_sum
        best_pos = start
    return minsumpositionrecursive(arr, start+1, best_pos, best_sum)
numbers = [random.randint(-50, 50) for _ in range(100)]
pos = minsumpositionrecursive(numbers)
print("Позиція з мінімальною сумою:", pos)
print("Послідовність:", numbers[pos:pos+10])
print("Сума:", sum(numbers[pos:pos+10]))
