#include <stdint.h>
#include <stdio.h>
#include <time.h>

int compute(int64_t x, int64_t *out);

int main(void) {
    const int n = 1000000;
    int64_t sum = 0, expected = 0;
    clock_t start = clock();
    for (int64_t x = 0; x < n; ++x) {
        int64_t value;
        if (compute(x, &value)) return 1;
        sum += value;
    }
    clock_t elapsed = clock() - start;
    for (int64_t x = 0; x < n; ++x) expected += x*x + x + 4;
    if (sum != expected) return 2;
    printf("%.4f\n", 1e9 * elapsed / CLOCKS_PER_SEC / n);
    return 0;
}
