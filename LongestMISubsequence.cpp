#include <iostream>
#include <vector>
#include <algorithm>
#include <random>
using namespace std;

struct Result {
    vector<int> dp;
    vector<vector<int>> parents;
};

Result compute(const vector<int>& a, bool strict) {
    int n = a.size();
    Result r;
    r.dp.assign(n, 1);
    r.parents.assign(n, {});
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < i; j++) {
            bool ok = strict ? a[j] < a[i] : a[j] <= a[i];
            if (!ok) continue;
            if (r.dp[j] + 1 > r.dp[i]) {
                r.dp[i] = r.dp[j] + 1;
                r.parents[i] = {j};
            } else if (r.dp[j] + 1 == r.dp[i]) {
                r.parents[i].push_back(j);
            }
        }
    }
    return r;
}

void build(int i, const vector<int>& a, const Result& r,
           vector<int>& path, vector<vector<int>>& out) {
    path.push_back(a[i]);
    if (r.parents[i].empty()) {
        out.emplace_back(path.rbegin(), path.rend());
    } else {
        for (int p : r.parents[i]) build(p, a, r, path, out);
    }
    path.pop_back();
}

int main() {
    cout << "=== Largest Monotonically Increasing Subsequence ===\n";
    cout << "Input: [1] manual  [2] random : ";
    int mode; cin >> mode;

    vector<int> a;
    if (mode == 2) {
        int n; cout << "Jumlah elemen: "; cin >> n;
        mt19937 rng(random_device{}());
        uniform_int_distribution<int> dist(1, 100);
        for (int i = 0; i < n; i++) a.push_back(dist(rng));
    } else {
        int n; cout << "Jumlah elemen: "; cin >> n;
        cout << "Masukkan " << n << " angka: ";
        a.resize(n);
        for (int &x : a) cin >> x;
    }
    cout << "Array: ";
    for (int x : a) cout << x << ' ';
    cout << '\n';

    char s; cout << "Strictly increasing? (y/n): "; cin >> s;
    bool strict = (s != 'n' && s != 'N');

    Result r = compute(a, strict);
    int best = *max_element(r.dp.begin(), r.dp.end());

    cout << "Tabel DP: ";
    for (int x : r.dp) cout << x << ' ';
    cout << "\nPanjang LMIS: " << best << '\n';

    vector<vector<int>> out;
    vector<int> path;
    for (int i = 0; i < (int)a.size(); i++)
        if (r.dp[i] == best) build(i, a, r, path, out);

    sort(out.begin(), out.end());
    out.erase(unique(out.begin(), out.end()), out.end());  // buang duplikat nilai

    cout << "Semua LMIS (" << out.size() << "):\n";
    for (auto &seq : out) {
        for (int x : seq) cout << x << ' ';
        cout << '\n';
    }
}