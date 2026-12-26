#include "checked_ffi.h"
#include <assert.h>
#include <stddef.h>

int main(void) {
    int64_t result = 123;
    assert(checked_ffi_abi_version() == 1);
    assert(checked_ffi_add(1, 2, NULL) == 1);
    assert(checked_ffi_add(INT64_MAX, 1, &result) == 2);
    assert(result == 123);
    assert(checked_ffi_add(-3, 10, &result) == 0);
    assert(result == 7);
    return 0;
}
