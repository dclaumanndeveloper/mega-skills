"""Small typed consumer of ABI version 1; no third-party Python dependency."""
import ctypes
from pathlib import Path

ABI_VERSION = 1
MIN_I64 = -(1 << 63)
MAX_I64 = (1 << 63) - 1


def _i64(value):
    # ctypes alone silently truncates some out-of-range Python integers.
    if type(value) is not int:
        raise TypeError("expected an integer")
    if not MIN_I64 <= value <= MAX_I64:
        raise OverflowError("input does not fit int64")
    return value


class CheckedFFI:
    def __init__(self, library):
        path = Path(library).resolve(strict=True)
        self._lib = ctypes.CDLL(str(path))
        self._lib.checked_ffi_abi_version.argtypes = []
        self._lib.checked_ffi_abi_version.restype = ctypes.c_uint32
        actual = self._lib.checked_ffi_abi_version()
        if actual != ABI_VERSION:
            raise RuntimeError(f"unsupported native ABI {actual}; expected {ABI_VERSION}")
        self._lib.checked_ffi_add.argtypes = [
            ctypes.c_int64,
            ctypes.c_int64,
            ctypes.POINTER(ctypes.c_int64),
        ]
        self._lib.checked_ffi_add.restype = ctypes.c_int32

    def add(self, a, b):
        out = ctypes.c_int64()
        status = self._lib.checked_ffi_add(_i64(a), _i64(b), ctypes.byref(out))
        if status == 2:
            raise OverflowError("native addition overflow")
        if status != 0:
            raise RuntimeError(f"unexpected native status {status}")
        return out.value
