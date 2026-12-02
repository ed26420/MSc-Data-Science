// Bubble Sort in C with early termination
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

// The code was modified to read from a file and measure sorting time for different dataset sizes.

//This function was modified to break early if no swaps occurred during a pass, indicating that the array is already sorted. This was later own commented as it did not improve the performance of the algorithm for large datasets.
void bubbleSort(int array[], int size) {
    for (int step = 0; step < size - 1; ++step) {
       // int swapped = 0;

        for (int i = 0; i < size - step - 1; ++i) {
            if (array[i] > array[i + 1]) {
                int temp = array[i];
                array[i] = array[i + 1];
                array[i + 1] = temp;
                //swapped = 1;
            }
        }

        // Stop if no swaps occurred during this pass
        //if (swapped == 0) {
        //  break;
        // }
    }
}

int main(void) {
    // Dataset sizes to test
    int testSizes[] = {100000, 200000, 500000, 800000};
    int numberOfTests = sizeof(testSizes) / sizeof(testSizes[0]);

    // Maximum number of values to load
    int maxDataSize = 800000;

    // Open the input file
    FILE *file = fopen("CPUPI.txt", "r");

    if (file == NULL) {
        printf("Error: Cannot open CPUPI.txt\n");
        return 1;
    }

    // Allocate memory for the original data
    int *originalData = malloc(maxDataSize * sizeof(int));

    if (originalData == NULL) {
        printf("Memory allocation failed.\n");
        fclose(file);
        return 1;
    }

    // Read the data once
    int totalLoaded = 0;

    while (totalLoaded < maxDataSize &&
           fscanf(file, "%d", &originalData[totalLoaded]) == 1) {
        totalLoaded++;
    }

    fclose(file);

    printf("Numbers loaded: %d\n\n", totalLoaded);

    // Run each dataset size
    for (int test = 0; test < numberOfTests; test++) {
        int size = testSizes[test];

        if (size > totalLoaded) {
            printf("Skipping %d: insufficient data.\n\n", size);
            continue;
        }

        // Create a fresh copy for each test
        int *data = malloc(size * sizeof(int));

        if (data == NULL) {
            printf("Memory allocation failed for size %d.\n", size);
            free(originalData);
            return 1;
        }

        for (int i = 0; i < size; i++) {
            data[i] = originalData[i];
        }

        printf("Testing data size: %d\n", size);

        // Measure sorting time only
        clock_t start = clock();

        bubbleSort(data, size);

        clock_t end = clock();

        double duration =
            (double)(end - start) / CLOCKS_PER_SEC;

        printf("Time taken: %.6f seconds\n", duration);

        // Print the first five sorted values
        printf("First five sorted values: ");

        int limit = size < 5 ? size : 5;

        for (int i = 0; i < limit; i++) {
            printf("%d ", data[i]);
        }

        printf("\n\n");

        free(data);
    }

    free(originalData);

    return 0;
}