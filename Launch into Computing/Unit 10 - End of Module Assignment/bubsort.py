
import time
results_file = "sorting_results.txt"

#Modification to import the data from a text file. The file has been provided by essex university
with open("CPUPI.txt", "r") as file:
    data = [int(number) for number in file.read().split()]


#Bubble Sort function algorithm provided by essex university
def bubbleSort(array):
  for i in range(len(array)):
    for j in range(0, len(array) - i - 1):

      if array[j] > array[j + 1]:
        temp = array[j]
        array[j] = array[j+1]
        array[j+1] = temp

#modification of python code to implement quick sort algorithm
def quickSort(array):

    if len(array) <= 1:
        return array
    center = array[len(array) // 2]
    left = [x for x in array if x < center]
    middle = [x for x in array if x == center]
    right = [x for x in array if x > center]

    return quickSort(left) + middle + quickSort(right)

#defining the sizes of the data to be sorted and creating copies of the data for each sorting algorithm
sizes = [100000, 200000, 500000, 800000, len(data)]

#looping through the sizes of the data and sorting them using both algorithms, measuring the time taken for each sort, and saving the results to a text file
for size in sizes:
    sample = data[:size]
    bubble_data = sample.copy()
    quick_data = sample.copy()

    print("\nData size:", size)

    # Quick Sort
    start_time = time.perf_counter()
    quick_data = quickSort(quick_data)
    end_time = time.perf_counter()
    quick_sort_time = end_time - start_time
    print("Quick Sort Time:", quick_sort_time, "seconds")

    # Save the sorted data to a text file
    if size == sizes[-1]:
        with open("sorted_data.txt", "w", encoding="utf-8") as file:
            for number in quick_data:
                file.write(f"{number}\n")

    # Bubble Sort
    start_time = time.perf_counter()
    bubbleSort(bubble_data)
    end_time = time.perf_counter()
    bubble_sort_time = end_time - start_time
    print("Bubble Sort Time:", bubble_sort_time, "seconds")
    print("Both sorts give the same result:", bubble_data == quick_data)

   #saving the results of algorithms perfomance to a text file
    with open("sorting_results.txt", "a", encoding="utf-8") as file:
        file.write(f"\nData size: {size}\n")
        file.write(f"Quick Sort Time: {quick_sort_time} seconds\n")
        file.write(f"Bubble Sort Time: {bubble_sort_time} seconds\n")
        file.write(f"Both sorts give the same result: {bubble_data == quick_data}\n")