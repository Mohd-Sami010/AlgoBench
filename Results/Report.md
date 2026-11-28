# Analysis Report
## Comparision information
### Programs to compare:
* CountSort
* MergeSort
### Input sets:
* 2000
* 4000
* 6000
* 8000
* 10000
### Number of Iterations per Input size: 10
## Programs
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
## Results
| Input Size | CountSort (avg. time) | MergeSort (avg. time) |
| --- | --- | ---  |
| 2000 | 0.044s | 0.055s |
| 4000 | 0.104s | 0.050s |
| 6000 | 0.071s | 0.085s |
| 8000 | 0.042s | 0.080s |
| 10000 | 0.072s | 0.082s |
## Plot
![Plot](plot.png)
