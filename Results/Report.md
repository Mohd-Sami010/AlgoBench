# Analysis Report
## Comparision information
### Programs to compare:
* InsertionSort
* MergeSort
* CountSort
### Input sets:
* 5000
* 10000
* 15000
* 20000
* 25000
* 30000
* 35000
* 40000
### Number of Iterations per Input size: 10
## Programs
### InsertionSort
```c++
#include <iostream>
#include <vector>
#include <cstdlib>
#include <ctime>
using namespace std;

void insertionSort(vector<int>& arr) {
    for (int i = 1; i < arr.size(); i++) {
        int key = arr[i];
        int j = i - 1;

        // Shift larger elements one step to the right
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            j--;
        }

        // Insert key into its correct position
        arr[j + 1] = key;
    }
}

void printArray(const vector<int>& arr) {
    for (int x : arr) cout << x << " ";
    cout << endl;
}

int main(int argc, char* argv[]) {
    srand(time(0));

    int n;
    if (argc == 1) {
        cout << "How many elements? ";
        cin >> n;
    }
    else n = stoi(argv[1]);

    vector<int> arr(n);
    for (int i = 0; i < n; i++)
        arr[i] = rand() % 1000;   // random values 0-999

    insertionSort(arr);
    cout << "Done" << endl;

    return 0;
}
```
### MergeSort
```c++
#include <iostream>
#include <vector>
#include <cstdlib>
#include <ctime>
using namespace std;

// Merge two sorted halves: [left..mid] and [mid+1..right]
void merge(vector<int>& arr, int left, int mid, int right) {
    vector<int> temp;
    int i = left, j = mid + 1;

    while (i <= mid && j <= right) {
        if (arr[i] <= arr[j]) temp.push_back(arr[i++]);
        else                  temp.push_back(arr[j++]);
    }
    while (i <= mid)   temp.push_back(arr[i++]);
    while (j <= right) temp.push_back(arr[j++]);

    for (int k = 0; k < temp.size(); k++)
        arr[left + k] = temp[k];
}

void mergeSort(vector<int>& arr, int left, int right) {
    if (left >= right) return;

    int mid = left + (right - left) / 2;
    mergeSort(arr, left, mid);
    mergeSort(arr, mid + 1, right);
    merge(arr, left, mid, right);
}

void printArray(const vector<int>& arr) {
    for (int x : arr) cout << x << " ";
    cout << endl;
}

int main(int argc, char* argv[]) {
    srand(time(0));

    int n;
    if (argc == 1){
        cout << "How many elements? ";
        cin >> n;
    }
    else n = stoi(argv[1]);

    vector<int> arr(n);
    for (int i = 0; i < n; i++)
        arr[i] = rand() % 1000;   // random values 0-999

    mergeSort(arr, 0, n - 1);
    cout << "Done" << endl;

    return 0;
}
```
### CountSort
```c++
#include <iostream>
#include <vector>
#include <cstdlib>
#include <ctime>
using namespace std;

const int MAX_VALUE = 999;   // random values are 0..MAX_VALUE

void countingSort(vector<int>& arr) {
    vector<int> count(MAX_VALUE + 1, 0);

    // Count how many times each value appears
    for (int x : arr)
        count[x]++;

    // Write the values back in sorted order
    int idx = 0;
    for (int v = 0; v <= MAX_VALUE; v++) {
        while (count[v] > 0) {
            arr[idx++] = v;
            count[v]--;
        }
    }
}

void printArray(const vector<int>& arr) {
    for (int x : arr) cout << x << " ";
    cout << endl;
}

int main(int argc, char* argv[]) {
    srand(time(0));

    int n;
    if (argc == 1) {
        cout << "How many elements? ";
        cin >> n;
    }
    else n = stoi(argv[1]);

    vector<int> arr(n);
    for (int i = 0; i < n; i++)
        arr[i] = rand() % (MAX_VALUE + 1);   // random values 0-999

    countingSort(arr);
    cout << "Done" << endl;

    return 0;
}
```
## Results
| Input Size | InsertionSort (avg. time) | MergeSort (avg. time) | CountSort (avg. time) |
| --- | --- | --- | ---  |
| 5000 | 0.090s | 0.035s | 0.024s |
| 10000 | 0.264s | 0.055s | 0.036s |
| 15000 | 0.910s | 0.153s | 0.136s |
| 20000 | 1.516s | 0.100s | 0.043s |
| 25000 | 1.593s | 0.082s | 0.043s |
| 30000 | 2.445s | 0.097s | 0.049s |
| 35000 | 4.254s | 0.107s | 0.049s |
| 40000 | 3.755s | 0.121s | 0.061s |
## Plot
![Plot](plot.png)
