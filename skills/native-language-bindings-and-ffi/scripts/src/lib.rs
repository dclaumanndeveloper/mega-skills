//! A minimal C ABI with caller-owned output and explicit status codes.

#[no_mangle]
pub extern "C" fn checked_ffi_abi_version() -> u32 {
    1
}

/// Add two signed 64-bit integers. Return 0 on success, 1 for null out,
/// 2 for overflow. On failure, leave the output unchanged.
///
/// # Safety
/// If non-null, out must be aligned and valid for writing one i64 with
/// no conflicting accesses during the call. The pointer is not retained.
#[no_mangle]
pub unsafe extern "C" fn checked_ffi_add(a: i64, b: i64, out: *mut i64) -> i32 {
    if out.is_null() {
        return 1;
    }
    match a.checked_add(b) {
        Some(sum) => {
            // SAFETY: guaranteed by the caller's contract above.
            unsafe { out.write(sum) };
            0
        }
        None => 2,
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn native_contract() {
        let mut out = 777;
        // SAFETY: each non-null pointer refers to exclusive aligned storage.
        unsafe {
            assert_eq!(checked_ffi_add(1, 2, std::ptr::null_mut()), 1);
            assert_eq!(checked_ffi_add(i64::MAX, 1, &mut out), 2);
            assert_eq!(out, 777);
            assert_eq!(checked_ffi_add(i64::MIN, -1, &mut out), 2);
            assert_eq!(out, 777);
            assert_eq!(checked_ffi_add(2, -5, &mut out), 0);
            assert_eq!(out, -3);
        }
    }
}
