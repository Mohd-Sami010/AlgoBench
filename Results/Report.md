# Analysis Report
### Compared MergeSort, CountSort on Input sets: 4000, 8000, 12000, 16000 with 10 iterations for each input
## Programs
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
| Input Size | MergeSort (avg. time) | CountSort (avg. time) |
| --- | --- | ---  |
| 4000 | 0.033s | 0.024s |
| 8000 | 0.045s | 0.033s |
| 12000 | 0.052s | 0.034s |
| 16000 | 0.064s | 0.041s |
## Plot
![Plot](plot.png)
