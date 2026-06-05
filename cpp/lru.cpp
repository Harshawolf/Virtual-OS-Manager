#include <iostream>
#include <vector>
#include <unordered_map>
#include <list>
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

    list<int> memoryList;
    unordered_map<int, list<int>::iterator> pageMap;
    int pageFaults = 0;

    cout << "\nStepwise Memory Status (LRU):\n";
    for (int i = 0; i < n; i++) {
        int page = pages[i];
        cout << "Referencing page " << page << ": ";

        // Page not in memory
        if (pageMap.find(page) == pageMap.end()) {
            pageFaults++;
            if ((int)memoryList.size() == capacity) {
                int last = memoryList.back();
                memoryList.pop_back();
                pageMap.erase(last);
                cout << "(Page Fault) Removed page " << last << ", ";
            } else {
                cout << "(Page Fault) ";
            }
            memoryList.push_front(page);
            pageMap[page] = memoryList.begin();
        } else {
            // Page in memory: move to front (most recently used)
            memoryList.erase(pageMap[page]);
            memoryList.push_front(page);
            pageMap[page] = memoryList.begin();
            cout << "(No Page Fault) ";
        }

        // Display current memory
        cout << "Memory = [";
        for (auto it = memoryList.begin(); it != memoryList.end(); ++it) {
            cout << *it;
            if (next(it) != memoryList.end()) cout << ", ";
        }
        cout << "]\n";
    }

    cout << "\nTotal Page Faults: " << pageFaults << "\n";
    return 0;
}
