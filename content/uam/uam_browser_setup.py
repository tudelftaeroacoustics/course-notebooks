"""Makes the `tuduam` package work inside the browser (JupyterLite).

`tuduam` imports `pymoo` at start-up. pymoo is only needed for the structural
*optimisation* routines and has no browser (WebAssembly) build, so it cannot be
installed here. This file registers a placeholder for pymoo: everything in the
course notebooks works, and calling an optimisation routine gives a clear message.
Run `import uam_browser_setup` once, before `import tuduam`.
"""
import importlib.abc
import importlib.machinery
import sys
import types

_MSG = ("This step needs the 'pymoo' optimisation package, which cannot run in the "
        "browser. Run this part of the notebook in Google Colab or a local Python install.")


def _unavailable(*args, **kwargs):
    raise ImportError(_MSG)


class _StubModule(types.ModuleType):
    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        # A class, so tuduam can both import it and subclass it at import time.
        return type(name, (), {"__init__": _unavailable, "__module__": self.__name__})


class _PymooStubFinder(importlib.abc.MetaPathFinder, importlib.abc.Loader):
    def find_spec(self, fullname, path, target=None):
        if fullname == "pymoo" or fullname.startswith("pymoo."):
            return importlib.machinery.ModuleSpec(fullname, self, is_package=True)
        return None

    def create_module(self, spec):
        module = _StubModule(spec.name)
        module.__path__ = []
        return module

    def exec_module(self, module):
        pass


try:
    import pymoo  # noqa: F401  (real pymoo available, e.g. local install: use it)
except ImportError:
    sys.meta_path.insert(0, _PymooStubFinder())
