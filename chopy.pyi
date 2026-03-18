"""
chopy module
===
Copyright (c) 1990-1998, The Regents of the University of California.

All rights reserved.  See LEGAL.LLNL for full text and disclaimer.

This is the parameter and variable database for package cho of code WARP6

adaptive mesh refinement package (coupled with CHOMBO package)

Jean-Luc Vay, LBNL, (510)486-4934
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

cho: _Forthon_cho
"""Chombo/AMR fieldsolver interface."""
fcompname: str
realsize: int

def cho_setamrgrids(*args):
    """
    cho_setamrgrids(nx:integer, ny:integer, nzlocal:integer, dx:real, xmmin:real,
               ymmin:real, zmmin:real,numLevels:integer, refratio:integer,
               i:integer, j:integer, k:integer, level:integer, numtags:integer,
               bcxlo:integer, bcxhi:integer, bcylo:integer, bcyhi:integer,
               bczlo:integer, bczhi:integer)
    """
    ...
def returnphi(*args):
    """returnphi(phiout:real)"""
    ...
def returnphic(*args):
    """returnphic(phiout:real)"""
    ...
def returnrho(*args):
    """returnrho(rhoout:real)"""
    ...
def cho_solve3d(*args):
    """
    cho_solve3d(iwhich:integer,nx:integer,ny:integer,nzlocal:integer,nz:integer,
                dx:real,dy:real,dz:real,l2symtry,l4symtry,
                xmmin:real,ymmin:real,zmmin:real,zbeam:real,zgrid:real)
    """
    ...
def cho_setrho3d(*args):
    """
    cho_setrho3d(np:integer,xp:real,yp:real,zp:real,zgrid:real,sq:real,sw:real,
                 js:integer,ip:integer)
    """
    ...
def cho_gete3d(*args):
    """
    cho_gete3d(np:integer,xp:real,yp:real,zp:real,zgrid:real,
               ex:real,ey:real,ez:real,js:integer,ip:integer)
    """
    ...
def cho_getphi3d(*args):
    """
    cho_getphi3d(np:integer,xp:real,yp:real,zp:real,zgrid:real,p:real,
                 js:integer,ip:integer)
    """
    ...
def cho_getrho3d(*args):
    """
    cho_getrho3d(np:integer,xp:real,yp:real,zp:real,zgrid:real,r:real,
                 js:integer,ip:integer)
    """
    ...
def reachablenodes(*args):
    """
    reachablenodes(dx:real,mask:integer,xlo:integer,ylo:integer,zlo:integer,
                   xhi:integer,yhi:integer,zhi:integer,ncomp:integer)
    """
    ...
def coverednodes(*args):
    """
    coverednodes(dx:real,mask:integer,xlo:integer,ylo:integer,zlo:integer,
                 xhi:integer,yhi:integer,zhi:integer)
    """
    ...
def nodalcoefficients(*args):
    """
    nodalcoefficients(dx:real,coeffs:real,xlo:integer,ylo:integer,zlo:integer,
                      xhi:integer,yhi:integer,zhi:integer,ncomp:integer)
    """
    ...

class choerror(Exception): ...

@type_check_only
class _Forthon_cho(ForthonObject):
    """
    Forthon type of the singleton object `cho`.
    This class is for type checking only.
    """
    cho_handle: int
    """Handle to the ChomboPIC package"""
    cho_status: int
    """Status from most recent call to ChomboPIC"""
    cho_bunchid: int
    """Particle bunch id"""
    cho_dxfine: float
    """Size of transverse grid cells at finest level"""
    cho_nlevels: int
    """Number of levels in Chombo hierarchy"""
    cho_refratio: int
    """Refinement ratio"""
    cho_maxparticlespercell: int
    """Maximum particles per cell"""
    cho_tagsbuffercells: int
    """Depth of buffer around refined cells"""
    cho_fillratio: float
    """Sets blockiness of refined regions, between 0 and 1"""
    cho_tol: float
    """Tolerance on field solution"""
    cho_chargeinterptype: int
    """
    Charge interpolation type, 0 for NGP, 1 for
    linear
    """
    cho_debug: int
    """Sets amount of debugging output and checking"""
    lcho_allnodesreachable: int
    """When true, all nodes are considered reachable"""
    @property
    def cho_bcflags(self) -> NDArray[int64]: ...
    @cho_bcflags.setter
    def cho_bcflags(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Boundary conditions. 0 Dirichlet, 1 Nuemman"""
        ...
    @property
    def cho_bcvals(self) -> NDArray[float64]: ...
    @cho_bcvals.setter
    def cho_bcvals(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Boundary values for grid boundary faces"""
        ...
