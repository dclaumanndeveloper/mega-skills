#include <errno.h>
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>

int compute(int64_t x, int64_t *out);

int main(int argc, char **argv) {
    if (argc != 2) return 1;
    char *end;
    errno = 0;
    intmax_t x = strtoimax(argv[1], &end, 10);
    if (errno || end == argv[1] || *end || x < INT64_MIN || x > INT64_MAX) return 1;
    int64_t result;
    if (compute(x, &result)) {
        fputs("integer overflow\n", stderr);
        return 2;
    }
    printf("%" PRId64 "\n", result);
    return 0;
}
