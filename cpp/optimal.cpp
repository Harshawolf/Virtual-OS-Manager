#include <iostream>
#include <vector>
#include <unordered_set>
#include <algorithm>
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

    unordered_set<int> memorySet;
    vector<int> memoryVec;
    int pageFaults = 0;

    cout << "\nStepwise Memory Status (Optimal):\n";

    for (int i = 0; i < n; i++) {
        int page = pages[i];
        cout << "Referencing page " << page << ": ";

        if (memorySet.find(page) == memorySet.end()) {
            pageFaults++;
            if ((int)memorySet.size() == capacity) {
                // Find page to replace: the one not used for the longest future time
                int indexToReplace = -1;
                int farthest = i;
                for (int j = 0; j < capacity; j++) {
                    int memPage = memoryVec[j];
                    int k;
                    for (k = i + 1; k < n; k++) {
                        if (pages[k] == memPage) break;
                    }
                    if (k == n) { // not found in future, best candidate
                        indexToReplace = j;
                        break;
                    }
                    if (k > farthest) {
                        farthest = k;
                        indexToReplace = j;
                    }
                }
                cout << "(Page Fault) Removed page " << memoryVec[indexToReplace] << ", ";
                memorySet.erase(memoryVec[indexToReplace]);
                memoryVec[indexToReplace] = page;
                memorySet.insert(page);
            } else {
                cout << "(Page Fault) ";
                memoryVec.push_back(page);
                memorySet.insert(page);
            }
        } else {
            cout << "(No Page Fault) ";
        }

        // Display current memory
        cout << "Memory = [";
        for (int j = 0; j < (int)memoryVec.size(); j++) {
            cout << memoryVec[j];
            if (j != (int)memoryVec.size() - 1) cout << ", ";
        }
        cout << "]\n";
    }

    cout << "\nTotal Page Faults: " << pageFaults << "\n";
    return 0;
}
