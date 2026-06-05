#include <iostream>
#include <vector>
#include <queue>
#include <unordered_set>
using namespace std;

int main() {
    int n, capacity;
    cout << "Enter number of pages: ";
    cin >> n;
    vector<int> pages(n);
    cout << "Enter page reference string: ";
    for (int i = 0; i < n; i++) cin >> pages[i];
    cout << "Enter memory capacity: ";
    cin >> capacity;

    queue<int> memoryQueue;
    unordered_set<int> memorySet;
    int pageFaults = 0;

    cout << "\nStepwise Memory Status (FIFO):\n";
    for (int i = 0; i < n; i++) {
        int page = pages[i];
        cout << "Referencing page " << page << ": ";

        // If page fault occurs
        if (memorySet.find(page) == memorySet.end()) {
            pageFaults++;
            if ((int)memorySet.size() == capacity) {
                int removed = memoryQueue.front();
                memoryQueue.pop();
                memorySet.erase(removed);
                cout << "(Page Fault) Removed page " << removed << ", ";
            } else {
                cout << "(Page Fault) ";
            }
            memoryQueue.push(page);
            memorySet.insert(page);
        } else {
            cout << "(No Page Fault) ";
        }

        // Display current memory
        cout << "Memory = [";
        vector<int> temp;
        while (!memoryQueue.empty()) {
            temp.push_back(memoryQueue.front());
            memoryQueue.pop();
        }
        for (int j = 0; j < (int)temp.size(); j++) {
            cout << temp[j];
            if (j != (int)temp.size() - 1) cout << ", ";
            memoryQueue.push(temp[j]);
        }
        cout << "]\n";
    }

    cout << "\nTotal Page Faults: " << pageFaults << "\n";
    return 0;
}
