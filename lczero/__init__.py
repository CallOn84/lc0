"""Lc0's Python bindings."""

import ctypes
import os


def _has_cuda(version):
    """Whether this CUDA version's libraries can be loaded. On Windows, also lets the module find them."""
    if os.name != "nt":
        try:
            ctypes.CDLL(f"libcudart.so.{version}")
            ctypes.CDLL(f"libcublas.so.{version}")
        except OSError:
            return False
        return True
    # Python doesn't search PATH for a module's DLLs, so hand it the PATH folders that hold CUDA's.
    paths = [path for path in os.environ.get("PATH", "").split(os.pathsep) if os.path.isabs(path)]
    # CUDA 13 keeps its DLLs in bin\\x64 rather than bin, so look in each folder's x64 folder too.
    folders = paths + [os.path.join(path, "x64") for path in paths]
    # From CUDA 13 the runtime (cudart) comes with the graphics driver on Windows, so only cuBLAS has to be found.
    dlls = [f"cublas64_{version}.dll"]
    if version < 13:
        dlls.append(f"cudart64_{version}.dll")
    found = [[folder for folder in folders if os.path.isfile(os.path.join(folder, dll))] for dll in dlls]
    if not all(found):
        return False
    for folder in set(sum(found, [])):
        os.add_dll_directory(folder)
    return True


# 12 comes first because it supports older GPUs and drivers than 13 does. With neither installed, the CUDA 12 module
# is still the one imported, so the error names the missing library.
_version = next((version for version in (12, 13) if _has_cuda(version)), 12)
__path__.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"cuda{_version}"))
