"""
envpy module
===
Copyright (c) 1990-1998, The Regents of the University of California.

All rights reserved.  See LEGAL.LLNL for full text and disclaimer.

This is the parameter and variable database for package ENV of the WARP code.

Envelope data generated from this package can be used in WARP3d.

ENV - envelope code

Alex Friedman, LLNL, (510) 422-0827  friedman@hif.llnl.gov

Dave Grote,    LLNL, (510) 423-7194  dave@hif.llnl.gov

Steve Lund,    LLNL, (510) 423-4463  lund@hif.llnl.gov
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

env: _Forthon_env
"""
Envelope code.
Envelope data generated from this package can be used in WARP3d.
"""
fcompname: str
realsize: int

def mtchinit():
    """
    Routine to initialize mtch and mtcherrs
    Must be called before call to envmatch
    """
    ...
def envmatch():
    """Routine to do the search"""
    ...
def envgen(): ...
def envexe(): ...
def envx():
    """Python-level interface to ENVELOPE, using ENV database variables."""
    ...
def envxport(*args):
    """
    envxport(np,z(np):real,a(np):real,ap(np):real,b(np):real,bp(np):real,
             x(np):real,xp(np):real,y(np):real,yp(np):real,vz(np):real,
             emitx(np):real,emity(np):real,ibeam(np):real)
    Export routine with envelope data at z(1:np)
    """
    ...
def RK4HillSolve(*args):
    """
    RK4HillSolve(karray(2*numsteps+1):real,si:real,sf:real,xi:real,xpi:real,
                 numsteps:integer,xxparray(numsteps+1,2):real)
    Solves Hill's Equation on interval [si,sf] subject to initial
    conditions xi and xpi via the RK4 method
    """
    ...
def kappax(*args):
    """
    kappax(z:real)
    x-plane lattice focusing function
    """
    ...
def kappay(*args):
    """
    kappay(z:real)
    y-plane lattice focusing function
    """
    ...
def kappaxvec(*args):
    """
    kappaxvec(zarray(n):real,karray(n):real,n:integer)
    Calculates kappax at each point in zarray and stores those values
    in karray
    """
    ...
def kappayvec(*args):
    """
    kappayvec(zarray(n):real,karray(n):real,n:integer)
    Calculates kappay at each point in zarray and stores those values
    in karray
    """
    ...
def ludcmp(*args):
    """
    ludcmp(a(np,np):real,n:integer,np:integer,indx(n):integer,d:real)
    Performs LU decomposition on matrix a
    """
    ...
def lubksb(*args):
    """
    lubksb(a(np,np):real,n:integer,np:integer,indx(n):integer,b(n):real)
    Performs LU backsubstitution on the LU decomposition of a
    """
    ...
def matinv(*args):
    """
    matinv(a(np,np):real,n:integer,np:integer,indx(n):integer,d:real,
             y(np,np):real)
    Computes the inverse of matrix a using ludcmp and lubksb
    """
    ...
def matprod(*args):
    """
    matprod(a(i,j):real,b(j,k):real,c(i,k):real,i:integer,j:integer,k:integer)
    Multiplies matrices a and b to yield matrix c
    """
    ...
def matvecprod(*args):
    """
    matvecprod(a(i,j):real,b(j):real,c(i):real,i:integer,j:integer)
    Multiplies matrix a and vector b to yield vector c
    """
    ...

class enverror(Exception): ...

@type_check_only
class _Forthon_env(ForthonObject):
    """
    Forthon type of the singleton object `env`.
    This class is for type checking only.
    """
    dzenv: float
    """Step size in envelope calculation"""
    zl: float
    """Starting z for envelope calc"""
    zu: float
    """Maximum z for envelope calc"""
    tunezs: float
    """
    Start of region over which tune is calculated;
    defaults to zl
    """
    tuneze: float
    """
    End of region over which tune is calculated;
    defaults to zl+tunelen
    """
    sig0x: float
    """Undepressed particle x-phase advance over tunezs -> tuneze"""
    sigx: float
    """Depressed particle x-phase advance over tunezs -> tuneze"""
    sig0y: float
    """Undepressed particle y-phase advance over tunezs -> tuneze"""
    sigy: float
    """Depressed particle y-phase advance over tunezs -> tuneze"""
    deltaa: float
    """Change in a over tunezs -> tuneze"""
    deltaap: float
    """Change in ap over tunezs -> tuneze"""
    deltab: float
    """Change in b over tunezs -> tuneze"""
    deltabp: float
    """Change in bp over tunezs -> tuneze"""
    genprv: float
    """Beam generalized perveance"""
    nenv: int
    """Number of envelope points - 1"""
    lenvout: int
    """Sets whether data is printed out after an env step"""
    envtime: float
    """CPU time for envelope calculation"""
    llarmorframe: int
    """
    Determines whether envelope radii, angles,
    and phase advances are in Larmor frame
    """
    iesemltq: int
    """Obsolete"""
    iesemltu: int
    """Obsolete"""
    imsmmltq: int
    """Obsolete"""
    lefofz: int
    """
    Sets whether any variables are specified as a
    function of z.
    """
    dzefofz: float
    """Mesh cell size, defaults to dzenv"""
    nzefofz: int
    """Number of mesh points, defaults to nenv"""
    zlefofz: float
    """Lower bound of mesh, defaults to zl."""
    zuefofz: float
    """Upper bound of mesh, defaults to zu."""
    libeame_z: int
    """Sets whether current varies as a function of z"""
    lemitne_z: int
    """
    Sets whether normalized emittance varies
    as function of z
    """
    astart: float
    """Size of X envelope at tunezs"""
    apstart: float
    """Angle of X envelope at tunezs"""
    aend: float
    """Size of X envelope at tuneze"""
    apend: float
    """Angle of X envelope at tuneze"""
    bstart: float
    """Size of Y envelope at tunezs"""
    bpstart: float
    """Angle of Y envelope at tunezs"""
    bend: float
    """Size of Y envelope at tuneze"""
    bpend: float
    """Angle of Y envelope at tuneze"""
    x1start: float
    """Position of x-orbit 1 (with space charge) at tunezs"""
    xp1start: float
    """Angle of x-orbit 1 (with space charge) at tunezs"""
    x1end: float
    """Position of x-orbit 1 (with space charge) at tuneze"""
    xp1end: float
    """Angle of x-orbit 1 (with space charge) at tuneze"""
    x2start: float
    """Position of x-orbit 2 (with space charge) at tunezs"""
    xp2start: float
    """Angle of x-orbit 2 (with space charge) at tunezs"""
    x2end: float
    """Position of x-orbit 2 (with space charge) at tuneze"""
    xp2end: float
    """Angle of x-orbit 2 (with space charge) at tuneze"""
    x01start: float
    """Position of x-orbit 3 (without space charge) at tunezs"""
    x0p1start: float
    """Angle of x-orbit 3 (without space charge) at tunezs"""
    x01end: float
    """Position of x-orbit 3 (without space charge) at tuneze"""
    x0p1end: float
    """Angle of x-orbit 3 (without space charge) at tuneze"""
    x02start: float
    """Position of x-orbit 4 (without space charge) at tunezs"""
    x0p2start: float
    """Angle of x-orbit 4 (without space charge) at tunezs"""
    x02end: float
    """Position of x-orbit 4 (without space charge) at tuneze"""
    x0p2end: float
    """Angle of x-orbit 4 (without space charge) at tuneze"""
    y1start: float
    """Position of y-orbit 1 (with space charge) at tunezs"""
    yp1start: float
    """Angle of y-orbit 1 (with space charge) at tunezs"""
    y1end: float
    """Position of y-orbit 1 (with space charge) at tuneze"""
    yp1end: float
    """Angle of y-orbit 1 (with space charge) at tuneze"""
    y2start: float
    """Position of y-orbit 2 (with space charge) at tunezs"""
    yp2start: float
    """Angle of y-orbit 2 (with space charge) at tunezs"""
    y2end: float
    """Position of y-orbit 2 (with space charge) at tuneze"""
    yp2end: float
    """Angle of y-orbit 2 (with space charge) at tuneze"""
    y01start: float
    """Position of y-orbit 3 (without space charge) at tunezs"""
    y0p1start: float
    """Angle of y-orbit 3 (without space charge) at tunezs"""
    y01end: float
    """Position of y-orbit 3 (without space charge) at tuneze"""
    y0p1end: float
    """Angle of y-orbit 3 (without space charge) at tuneze"""
    y02start: float
    """Position of y-orbit 4 (without space charge) at tunezs"""
    y0p2start: float
    """Angle of y-orbit 4 (without space charge) at tunezs"""
    y02end: float
    """Position of y-orbit 4 (without space charge) at tuneze"""
    y0p2end: float
    """Angle of y-orbit 4 (without space charge) at tuneze"""
    mtch_tol: float
    """Minimal allowed change in values in mtch"""
    sig_desr: float
    """Desired value of depressed tune shift, sigma"""
    wdeltaa: float
    """Weight of deltaa in calculating error"""
    wdeltab: float
    """Weight of deltab in calculating error"""
    wdeltaap: float
    """Weight of deltaap in calculating error"""
    wdeltabp: float
    """Weight of deltabp in calculating error"""
    wsig: float
    """Weight of (sigma-sig_desr) in calculating error"""
    mtchiter: int
    """Maximum number of allowed iterations"""
    @property
    def aenv(self) -> NDArray[float64]: ...
    @aenv.setter
    def aenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Computed beam width in x"""
        ...
    @property
    def apenv(self) -> NDArray[float64]: ...
    @apenv.setter
    def apenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Computed slope in x"""
        ...
    @property
    def benv(self) -> NDArray[float64]: ...
    @benv.setter
    def benv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Computed beam width in y"""
        ...
    @property
    def bpenv(self) -> NDArray[float64]: ...
    @bpenv.setter
    def bpenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Computed slope in y"""
        ...
    @property
    def vzenv(self) -> NDArray[float64]: ...
    @vzenv.setter
    def vzenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Computed axial velocity"""
        ...
    @property
    def fqxenv(self) -> NDArray[float64]: ...
    @fqxenv.setter
    def fqxenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Quad X-focusing force"""
        ...
    @property
    def fqyenv(self) -> NDArray[float64]: ...
    @fqyenv.setter
    def fqyenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Quad Y-focusing force"""
        ...
    @property
    def fuxenv(self) -> NDArray[float64]: ...
    @fuxenv.setter
    def fuxenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Uniform X-focusing force"""
        ...
    @property
    def fuyenv(self) -> NDArray[float64]: ...
    @fuyenv.setter
    def fuyenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Uniform Y-focusing force"""
        ...
    @property
    def xenv(self) -> NDArray[float64]: ...
    @xenv.setter
    def xenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X centroid of envelope"""
        ...
    @property
    def yenv(self) -> NDArray[float64]: ...
    @yenv.setter
    def yenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y centroid of envelope"""
        ...
    @property
    def xpenv(self) -> NDArray[float64]: ...
    @xpenv.setter
    def xpenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X' centroid of envelope"""
        ...
    @property
    def ypenv(self) -> NDArray[float64]: ...
    @ypenv.setter
    def ypenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y' centroid of envelope"""
        ...
    @property
    def xorb(self) -> NDArray[float64]: ...
    @xorb.setter
    def xorb(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X of main particle orbit"""
        ...
    @property
    def xporb(self) -> NDArray[float64]: ...
    @xporb.setter
    def xporb(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X' of main particle orbit"""
        ...
    @property
    def yorb(self) -> NDArray[float64]: ...
    @yorb.setter
    def yorb(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y of main particle orbit"""
        ...
    @property
    def yporb(self) -> NDArray[float64]: ...
    @yporb.setter
    def yporb(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y' of main particle orbit"""
        ...
    @property
    def xxenv(self) -> NDArray[float64]: ...
    @xxenv.setter
    def xxenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Average value of XX w.r.t. beam centroid"""
        ...
    @property
    def xxpenv(self) -> NDArray[float64]: ...
    @xxpenv.setter
    def xxpenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Average value of XX' w.r.t. beam centroid"""
        ...
    @property
    def xpxpenv(self) -> NDArray[float64]: ...
    @xpxpenv.setter
    def xpxpenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Average value of X'X' w.r.t. beam centroid"""
        ...
    @property
    def yyenv(self) -> NDArray[float64]: ...
    @yyenv.setter
    def yyenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Average value of YY w.r.t. beam centroid"""
        ...
    @property
    def yypenv(self) -> NDArray[float64]: ...
    @yypenv.setter
    def yypenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Average value of YY' w.r.t. beam centroid"""
        ...
    @property
    def ypypenv(self) -> NDArray[float64]: ...
    @ypypenv.setter
    def ypypenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Average value of Y'Y' w.r.t. beam centroid"""
        ...
    @property
    def xyenv(self) -> NDArray[float64]: ...
    @xyenv.setter
    def xyenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Average value of XY w.r.t. beam centroid"""
        ...
    @property
    def xpyenv(self) -> NDArray[float64]: ...
    @xpyenv.setter
    def xpyenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Average value of X'Y w.r.t. beam centroid"""
        ...
    @property
    def xypenv(self) -> NDArray[float64]: ...
    @xypenv.setter
    def xypenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Average value of XY' w.r.t. beam centroid"""
        ...
    @property
    def xpypenv(self) -> NDArray[float64]: ...
    @xpypenv.setter
    def xpypenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Average value of X'Y' w.r.t. beam centroid"""
        ...
    @property
    def bphenv(self) -> NDArray[float64]: ...
    @bphenv.setter
    def bphenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Skew-coupled beam phase angle"""
        ...
    @property
    def rxenv(self) -> NDArray[float64]: ...
    @rxenv.setter
    def rxenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """x-plane beam edge radius in rotating frame"""
        ...
    @property
    def ryenv(self) -> NDArray[float64]: ...
    @ryenv.setter
    def ryenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """y-plane beam edge radius in rotating frame"""
        ...
    @property
    def emitxenv(self) -> NDArray[float64]: ...
    @emitxenv.setter
    def emitxenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """x-plane emittance"""
        ...
    @property
    def emityenv(self) -> NDArray[float64]: ...
    @emityenv.setter
    def emityenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """y-plane emittance"""
        ...
    @property
    def emitnxenv(self) -> NDArray[float64]: ...
    @emitnxenv.setter
    def emitnxenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """normalized x-plane emittance"""
        ...
    @property
    def emitnyenv(self) -> NDArray[float64]: ...
    @emitnyenv.setter
    def emitnyenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """normalized y-plane emittance"""
        ...
    @property
    def emitngenv(self) -> NDArray[float64]: ...
    @emitngenv.setter
    def emitngenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """normalized emittance-like invariant"""
        ...
    @property
    def emitnhenv(self) -> NDArray[float64]: ...
    @emitnhenv.setter
    def emitnhenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """normalized emittance-like invariant"""
        ...
    @property
    def zenv(self) -> NDArray[float64]: ...
    @zenv.setter
    def zenv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z coordinate of envelope point"""
        ...
    @property
    def ibeame_z(self) -> NDArray[float64]: ...
    @ibeame_z.setter
    def ibeame_z(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Current as a function of z."""
        ...
    @property
    def emitnxe_z(self) -> NDArray[float64]: ...
    @emitnxe_z.setter
    def emitnxe_z(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Normalized X-Emittance as a function of z"""
        ...
    @property
    def emitnye_z(self) -> NDArray[float64]: ...
    @emitnye_z.setter
    def emitnye_z(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Normalized Y-Emittance as a function of z"""
        ...
    @property
    def mtchdlta(self) -> NDArray[float64]: ...
    @mtchdlta.setter
    def mtchdlta(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Initial deltas (fractional change) in the
        order a0, ap0, b0, bp0, ibeam, emit
        """
        ...
    @property
    def mtch(self) -> NDArray[float64]: ...
    @mtch.setter
    def mtch(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Seven values for which the envelope is solved"""
        ...
    @property
    def mtcherrs(self) -> NDArray[float64]: ...
    @mtcherrs.setter
    def mtcherrs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Error in each of the seven cases"""
        ...
