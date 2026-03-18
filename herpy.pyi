"""
herpy module
===
Copyright (c) 1999, The Regents of the University of California.

All rights reserved.  See LEGAL.LLNL for full text and disclaimer.

This is the parameter and variable database for HERMES.

Michiel de Hoon,    LBNL, (510) 486-5157  mdehoon@lbl.gov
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

her: _Forthon_her
"""HERMES envelope/fluid model."""
fcompname: str
realsize: int

def herinit(): ...
def hergen(): ...
def herexe():
    """Runs HERMES kernel"""
    ...
def extebher(*args):
    """
    extebher(t:real,dt:real,y:real,niz:integer)
    Gather applied fields
    """
    ...
def getderivs(*args):
    """
    getderivs(t:real,dt:real,y:real,dy:real,niz:integer,
           aion:real,zion:real,fviscous:real,
           icharge:integer,iimage:integer,lezbeam:logical,lperveance:logical,lemittance:logical,
           lallez:logical,lezcenter:logical,lviscous:logical,lcurgrid:logical,lfail:logical)
    Calculates new envelope quantities using applied and self fields
    """
    ...
def stephr(*args):
    """
    stephr(y:real,dy:real,niz:integer,t:real,dt:real,
            aion:real,zion:real,fviscous:real,
            icharge:integer,iimage:integer,lezbeam:logical,lperveance:logical,
            lemittance:logical,lallez:logical,lezcenter:logical,
            lviscous:logical,lcurgrid:logical,lfail:logical)
    One complete isochronous leapfrog integration step
    """
    ...
def setrhohr(*args):
    """
    setrhohr(niz:integer,y:real,rpipe:real,icharge:integer,lfail:logical)
    Loads the charge onto the RZ grid
    """
    ...
def fieldsolhr(*args):
    """
    fieldsolhr(niz:integer,y:real,eval:real,rpipe:real,icharge:integer,
              lezbeam:logical,lezcenter:logical,lfail:logical)
    Calculates self axial field
    """
    ...
def getradius(*args):
    """
    getradius(y:real,niz:integer,rpipe:real,icharge:integer)
    Calculates the beam radius
    """
    ...
def getgfactor(*args):
    """
    getgfactor(niz:integer,rpipe:real,icharge:integer)
    Calculates the g-factor
    """
    ...
def getcurrent(*args):
    """
    getcurrent(y:real,niz:integer,rpipe:real,icharge:integer,lcurgrid:logical,
               lfail:logical)
    Calculates the current at the slices boundaries
    """
    ...
def savehermesvars(*args):
    """
    savehermesvars(t:real,y:real,niz:integer,it:integer,lsavehist:logical)
    Checks if history needs to be saved and saves it
    """
    ...
def getimage(*args):
    """
    getimage(y:real,niz:integer,iimage:integer,lfail:logical)
    Calculates the image effects on the transverse envelope
    """
    ...
def resizehermeshist():
    """Resizes the history arrays to only those entries that are used."""
    ...

class hererror(Exception): ...

@type_check_only
class _Forthon_her(ForthonObject):
    """
    Forthon type of the singleton object `her`.
    This class is for type checking only.
    """
    niz: int
    """Number of slice boundaries"""
    fviscous: float
    """Typical shock width as a fraction of the beam length"""
    lherout: int
    """Print diagnostic output"""
    hertime: float
    """Total runtime"""
    icharge: int
    """
    The space-charge model...
    0: uses simple g-factor model with a fixed g-factor (initialized to 2 ln(1.6) in the generate)
    1: uses simple g-factor space-charge model
    2: includes envelope variation in space-charge model
    3: g-factor model with end effects (placeholder; not implemented)
    4: g-factor model with end effects (placeholder; not implemented)
    5: Bessel expansion with uniform line charge density in each slice
    6: Bessel expansion with smoothly varying line charge density in each slice
    7: uses Warp's RZ solver to find the longitudinal field
    """
    lezbeam: int
    """Turns on use of axial self-field"""
    lperveance: int
    """Turns on use of perveance (transverse self-field)"""
    lemittance: int
    """Turns on use of emittance"""
    lallez: int
    """Turns on use of all axial fields"""
    lezcenter: int
    """
    If true, the Ez field at the beam center is used
    If false, Ez is averaged transversely
    For icharge == 7 only
    """
    lcurgrid: int
    """
    If true, calculate the line charge density and
    the current using the grid
    For icharge == 7 only
    """
    lviscous: int
    """If true, artificial viscosity is added"""
    iprofile: int
    """
    line-charge profile flag
    0 uses hyperbolic-tangent profile (not implemented in Hermes so far)
    1 uses flat-top profile with linear fall-off
    2 uses flat-top profile with quadratic fall-off
    3 uses flat-top profile with cubic fall-off
    """
    iimage: int
    """
    image effects on the transverse envelope
    0: image effects are neglected
    1: only linear terms are included
    2: higher-order terms are retained
    """
    lfail: int
    """Set to true if a time step fails"""
    nizfield: int
    """Size of arrays"""
    ipipetype: int
    """
    Defines the pipe shape used for image force calculations
    0 round pipe (default)
    1 electric quadrupole rods (hyperbolic sufaces)
    2 dipole plates (parallel plates)
    """
    nizvartmp: int
    niztmp: int
    nbessel: int
    """Number of terms to use in the Bessel expansion"""
    lhher: int
    """Size of the history arrays"""
    nhher: int
    """History is saved every nhher steps"""
    jhher: int
    """Number of times history was saved (minus one)"""
    nizhist: int
    """
    Number of slice boundaries for which the history is saved
    (always equal to niz)
    """
    @property
    def var(self) -> NDArray[float64]: ...
    @var.setter
    def var(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Copy of envelope data, all in one place."""
        ...
    @property
    def ex(self) -> NDArray[float64]: ...
    @ex.setter
    def ex(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Electrostatic dipole field in x-direction"""
        ...
    @property
    def ey(self) -> NDArray[float64]: ...
    @ey.setter
    def ey(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Electrostatic dipole field in y-direction"""
        ...
    @property
    def ez(self) -> NDArray[float64]: ...
    @ez.setter
    def ez(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Longitudinal electric field"""
        ...
    @property
    def bx(self) -> NDArray[float64]: ...
    @bx.setter
    def bx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Magnetic dipole field in x-direction"""
        ...
    @property
    def by(self) -> NDArray[float64]: ...
    @by.setter
    def by(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Magnetic dipole field in y-direction"""
        ...
    @property
    def bz(self) -> NDArray[float64]: ...
    @bz.setter
    def bz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Longitudinal magnetic field
        Note: bz is ignored for now
        """
        ...
    @property
    def dedx(self) -> NDArray[float64]: ...
    @dedx.setter
    def dedx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Electric quadrupole"""
        ...
    @property
    def dbdx(self) -> NDArray[float64]: ...
    @dbdx.setter
    def dbdx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Magnetic quadrupole"""
        ...
    @property
    def ezbeam(self) -> NDArray[float64]: ...
    @ezbeam.setter
    def ezbeam(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Self axial electric field"""
        ...
    @property
    def bendcurv(self) -> NDArray[float64]: ...
    @bendcurv.setter
    def bendcurv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Inverse radius of curvature of a bend"""
        ...
    @property
    def fx(self) -> NDArray[float64]: ...
    @fx.setter
    def fx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """From image"""
        ...
    @property
    def fy(self) -> NDArray[float64]: ...
    @fy.setter
    def fy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """From image"""
        ...
    @property
    def gxx(self) -> NDArray[float64]: ...
    @gxx.setter
    def gxx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """From image"""
        ...
    @property
    def gxy(self) -> NDArray[float64]: ...
    @gxy.setter
    def gxy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """From image"""
        ...
    @property
    def gyx(self) -> NDArray[float64]: ...
    @gyx.setter
    def gyx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """From image"""
        ...
    @property
    def gyy(self) -> NDArray[float64]: ...
    @gyy.setter
    def gyy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """From image"""
        ...
    @property
    def rpipe(self) -> NDArray[float64]: ...
    @rpipe.setter
    def rpipe(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Pipe radius at the z-location of the different slices"""
        ...
    @property
    def pipeox(self) -> NDArray[float64]: ...
    @pipeox.setter
    def pipeox(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Horizontal offset of the pipe (needed for images)"""
        ...
    @property
    def pipeoy(self) -> NDArray[float64]: ...
    @pipeoy.setter
    def pipeoy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vertical offset of the pipe (needed for images)"""
        ...
    @property
    def pipeph(self) -> NDArray[float64]: ...
    @pipeph.setter
    def pipeph(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Rotation angle of the pipe (needed for images)"""
        ...
    @property
    def dy(self) -> NDArray[float64]: ...
    @dy.setter
    def dy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def gtemp(self) -> NDArray[float64]: ...
    @gtemp.setter
    def gtemp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for fieldsolhr, g-factor"""
        ...
    @property
    def denmid(self) -> NDArray[float64]: ...
    @denmid.setter
    def denmid(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for fieldsolhr"""
        ...
    @property
    def dden(self) -> NDArray[float64]: ...
    @dden.setter
    def dden(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for fieldsolhr"""
        ...
    @property
    def denv(self) -> NDArray[float64]: ...
    @denv.setter
    def denv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for fieldsolhr"""
        ...
    @property
    def rad(self) -> NDArray[float64]: ...
    @rad.setter
    def rad(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for fieldsolhr"""
        ...
    @property
    def deval(self) -> NDArray[float64]: ...
    @deval.setter
    def deval(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for fieldsolhr, Bessel model"""
        ...
    @property
    def besselzero(self) -> NDArray[float64]: ...
    @besselzero.setter
    def besselzero(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Zeros of the Bessel function J0"""
        ...
    @property
    def besselfactor(self) -> NDArray[float64]: ...
    @besselfactor.setter
    def besselfactor(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        (J1(x))^(-2) in which x is a zero of the Bessel
        function J0
        """
        ...
    @property
    def hther(self) -> NDArray[float64]: ...
    @hther.setter
    def hther(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Time"""
        ...
    @property
    def haher(self) -> NDArray[float64]: ...
    @haher.setter
    def haher(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def hapher(self) -> NDArray[float64]: ...
    @hapher.setter
    def hapher(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def hbher(self) -> NDArray[float64]: ...
    @hbher.setter
    def hbher(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def hbpher(self) -> NDArray[float64]: ...
    @hbpher.setter
    def hbpher(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def hxher(self) -> NDArray[float64]: ...
    @hxher.setter
    def hxher(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X centroid in x"""
        ...
    @property
    def hxpher(self) -> NDArray[float64]: ...
    @hxpher.setter
    def hxpher(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X centroid slope"""
        ...
    @property
    def hyher(self) -> NDArray[float64]: ...
    @hyher.setter
    def hyher(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y centroid in y"""
        ...
    @property
    def hypher(self) -> NDArray[float64]: ...
    @hypher.setter
    def hypher(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y centroid slope"""
        ...
    @property
    def hsher(self) -> NDArray[float64]: ...
    @hsher.setter
    def hsher(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Position"""
        ...
    @property
    def hvzher(self) -> NDArray[float64]: ...
    @hvzher.setter
    def hvzher(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Axial velocity"""
        ...
    @property
    def henxher(self) -> NDArray[float64]: ...
    @henxher.setter
    def henxher(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def henyher(self) -> NDArray[float64]: ...
    @henyher.setter
    def henyher(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def hcur(self) -> NDArray[float64]: ...
    @hcur.setter
    def hcur(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def hdq(self) -> NDArray[float64]: ...
    @hdq.setter
    def hdq(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def hden(self) -> NDArray[float64]: ...
    @hden.setter
    def hden(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
