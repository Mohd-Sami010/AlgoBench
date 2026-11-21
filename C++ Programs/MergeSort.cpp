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

    cout << "\nBefore sorting:\n";
    printArray(arr);

    mergeSort(arr, 0, n - 1);

    cout << "\nAfter sorting:\n";
    printArray(arr);

    return 0;
}