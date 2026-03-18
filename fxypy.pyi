"""
fxypy module
===
Copyright (c) 1990-1998, The Regents of the University of California.

All rights reserved.  See LEGAL.LLNL for full text and disclaimer.

This is the parameter and variable database for package FXY of code WARPxy

fieldsolver package and test driver

David Grote, LLNL, (510)423-7194
"""
from typing import Any, type_check_only, Sequence, TypeAlias, TypeVar, Union
import numpy as np
from numpy import bytes_, complex128, float64, int64
from numpy.typing import NDArray
from numpy._typing import (
    _ArrayLikeComplex_co,
    _ArrayLikeFloat_co,
    _ArrayLikeInt_co,
)
from ._forthon_typing import ForthonObject

_ArrayBytes_co: TypeAlias = NDArray[bytes_] | bytes | str

fxy: _Forthon_fxy
"""XY fieldsolver package and test driver."""
fcompname: str
realsize: int

def capmatxyf(*args):
    """
    capmatxyf(iwhich:integer,phi:real,kxsq:real,kysq:real,attx:real,atty:real,
              filt:real,xlen:real,ylen:real,nx:integer,ny:integer,dx:real,dy:real,
              xmmin:real,ymmin:real,scrtch:real,phisave:real,xywork:real,
              l2symtry:logical,l4symtry:logical)
    """
    ...

class fxyerror(Exception): ...

@type_check_only
class _Forthon_fxy(ForthonObject):
    """
    Forthon type of the singleton object `fxy`.
    This class is for type checking only.
    """
    ncxymax: int
    """Maximum number of points in conductors"""
    ncxy: int
    """Number of points within conductors"""
    @property
    def xcond(self) -> NDArray[float64]: ...
    @xcond.setter
    def xcond(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X coordinate of points in conductors"""
        ...
    @property
    def ycond(self) -> NDArray[float64]: ...
    @ycond.setter
    def ycond(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y coordinate of points in conductors"""
        ...
    @property
    def vcond(self) -> NDArray[float64]: ...
    @vcond.setter
    def vcond(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """voltage of points in conductors"""
        ...
    @property
    def pcond(self) -> NDArray[float64]: ...
    @pcond.setter
    def pcond(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        actual potential on points in conductors
        (auto set)
        """
        ...
    @property
    def qcond(self) -> NDArray[float64]: ...
    @qcond.setter
    def qcond(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """induced charge on points in conductors (auto set)"""
        ...
    @property
    def cmatxy(self) -> NDArray[float64]: ...
    @cmatxy.setter
    def cmatxy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Capacity matrix (auto set)"""
        ...
    @property
    def kpvtxy(self) -> NDArray[int64]: ...
    @kpvtxy.setter
    def kpvtxy(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Pivot points for matrix solve (auto set)"""
        ...
