#ifndef CHECKED_FFI_H
#define CHECKED_FFI_H
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

/* ABI 1: C calling convention; exact-width scalar types. */
uint32_t checked_ffi_abi_version(void);

/*
 * Return 0 on success, 1 for null out, 2 for overflow.
 * For non-null out, caller supplies aligned, writable int64_t storage,
 * valid for the duration of the call, with no conflicting accesses.
 * No ownership transfer or retained pointer. On failure, out is unchanged.
 */
int32_t checked_ffi_add(int64_t a, int64_t b, int64_t *out);

#ifdef __cplusplus
}
#endif
#endif
