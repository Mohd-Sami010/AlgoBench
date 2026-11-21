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

    cout << "\nBefore sorting:\n";
    printArray(arr);

    countingSort(arr);

    cout << "\nAfter sorting:\n";
    printArray(arr);

    return 0;
}