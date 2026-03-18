"""
cirpy module
===
Copyright (c) 1999, The Regents of the University of California.

All rights reserved.  See LEGAL.LLNL for full text and disclaimer.

This is the parameter and variable database for CIRCE.

Dave Grote,    LLNL, (510) 423-7194  dave@hif.llnl.gov

Bill Sharp,    LLNL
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

cir: _Forthon_cir
"""CIRCE envelope/fluid model."""
fcompname: str
realsize: int

def cirinit(): ...
def cirgen(): ...
def cirexe(): ...
def cirx():
    """Python-level interface to CIRCE"""
    ...
def initbeam():
    """Calls setbeam using WARP database"""
    ...
def cirrun(*args):
    """
    cirrun(nit:integer,y:real,zlcir:real,zucir:real,dscir:real,nscir:integer,
           aion:real,zion:real,
           icharge:integer,lezbeam:logical,lperveance:logical,lemittance:logical,
           lallez:logical,llinear:logical,limage:logical,lendzero:logical,
           lsavehist:logical,lfixed:logical)
    Runs CIRCE kernel
    """
    ...
def setstep(*args):
    """
    setstep(s:real,ds:real,zlcir:real,zucir:real,dscir:real)
    Sets step size, looking for beginning of the next element
    """
    ...
def extebcir(*args):
    """
    extebcir(z:real,dz:real,y:real,nit:integer)
    Gather applied fields
    """
    ...
def derivs(*args):
    """
    derivs(s:real,ds:real,dsfrac:real,y:real,dy:real,nit:integer,
           aion:real,zion:real,
           icharge:integer,lezbeam,lperveance,lemittance,lallez,llinear,
           limage:logical,lendzero:logical,lfixed:logical)
    Calculates new envelope quantities based using applied and self fields
    """
    ...
def integrt(*args):
    """
    integrt(y:real,yt:real,dy1:real,dy2:real,dy3:real,nit:integer,s:real,ds:real,
            aion:real,zion:real,
            icharge:integer,lezbeam,lperveance,lemittance,lallez,llinear,
            limage:logical,lendzero:logical,lfixed:logical)
    Complete Runga-Kutta integration step
    """
    ...
def circegetimage(*args):
    """
    circegetimage(y:real,nit:integer,llinear,limage:logical,lendzero:logical)
    Calculate images fields from surrounding pipe
    """
    ...
def getezbeam(*args):
    """
    getezbeam(nit:integer,y:real,eval:real,rpipe:real,icharge:integer,
              lezbeam:logical,lendzero:logical,lfixed:logical,lfailed:logical)
    Calculates self axial field
    """
    ...
def savehistcir(*args):
    """
    savehistcir(s:real,y:real,nit:integer,nscir:integer,lsavehist:logical)
    Checks if history needs to be save and saves it
    """
    ...
def savehistcir1(*args):
    """
    savehistcir1(s:real,y:real,nit:integer)
    Copies data into history arrays (experts only)
    """
    ...
def setcur(*args):
    """
    setcur(nit:integer,y:real,
           curmax:real,currise:real,curfall:real,deltbeam:real,footrise:real,
           tfoot:real,curfoot:real,
           icurload:integer,iprofile:integer,
           beta0:real,tilt:real,tiltmid:real,tiltlen:real,
           ivelload:integer)
    Loads a current (and velocity) based on the given profile and tilts.
    Calls setbeta to load the velocity
    """
    ...
def setbeta(*args):
    """
    setbeta(beta0:real,y:real,nit:integer,
            tilt:real,tiltmid:real,tiltlen:real,
            ivelload:integer)
    Loads a velocity based on the given tilt
    """
    ...
def settval(*args):
    """
    settval(nit:integer,y:real,deltbeam:real,time0:real,igrid:integer)
    Loads the initial time values
    """
    ...
def getphase(*args):
    """
    getphase(sig0:real,sig1:real,hlp:real,betaval:real,curval:real,tval:real,
             sval:real,emitx:real,emity:real,aion:real,zion:real,
             lperveance:logical)
    Calculates sig0 and sig at one slice
    """
    ...
def getphaset(*args):
    """
    getphaset(nit:integer,sig0:real,sig1:real,hlp:real,sval:real,y:real,
              aion:real,zion:real,lperveance:logical)
    Calculates sig0 and sig at each slice
    """
    ...
def setears(*args):
    """
    setears(nit:integer,y:real,ntval:integer,earval:real,tval:real,z:real,
            iearset:integer,iearform:integer,icharge:integer,ieargap:integer,
            lendzero:logical,lfailed:logical)
    Calculates the ear field
    """
    ...
def setemit(*args):
    """
    setemit(nit:integer,y:real,iemload:integer,lperveance:logical)
    Sets emittance
    """
    ...
def getlen(*args):
    """
    getlen(nit:integer,y:real,beamlen:real)
    Get beam length
    """
    ...
def gettemp(*args):
    """
    gettemp(nit:integer,y:real,s:real,beamtemp:real,delv:real,aion:real,zion:real,
            icharge:integer,lezbeam:logical,lperveance:logical,lemittance:logical,
            lallez:logical,llinear:logical,limage:logical,lendzero:logical,lfixed:logical)
    Get beam temperature
    """
    ...
def resetbeta(*args):
    """
    resetbeta(nit:integer,y:real,inout:string)
    Adjust axial velocity in entrance and exit of a dipole
    """
    ...
def setbeam(*args):
    """
    setbeam(nit:integer,y:real,a0:real,b0:real,ap0:real,bp0:real,
            x0:real,y0:real,xp0:real,yp0:real,
            ibeam:real,currise:real,curfall:real,deltbeam:real,
            footrise:real,tfoot:real,curfoot:real,
            beta:real,gammabar:real,tilt:real,tiltmid:real,tiltlen:real,
            emitx:real,emity:real,time:real,zbeam:real,aion:real,zion:real,
            icurload:integer,iprofile:integer,ivelload:integer,igrid:integer,
            iemload:integer,lperveance:logical,lendzero:logical)
    Loads all of the data needed for a beam.
    """
    ...
def setacc(*args):
    """
    setacc(schedule:string,nit:integer,y:real,ekinstart:real,ekinend:real,
           zlcir:real,zucir:real,deltbeam:real,curmax:real,currise:real,
           curfall:real,footrise:real,tfoot:real,curfoot:real,icurload:integer,
           iprofile:integer,beta0:real,tilt:real,tiltmid:real,tiltlen:real,
           ivelload:integer,lperveance:logical,aion:real,zion:real)
    Sets accelerating schedules for the gaps
    """
    ...

class cirerror(Exception): ...

@type_check_only
class _Forthon_cir(ForthonObject):
    """
    Forthon type of the singleton object `cir`.
    This class is for type checking only.
    """
    dscir: float
    """Step size in envelope calculation"""
    zlcir: float
    """Starting z for CIRCE calc"""
    zucir: float
    """Maximum z for CIRCE calc"""
    nscir: int
    """Total number of time steps"""
    nit: int
    """Number of point along beam"""
    lcirout: int
    """Print diagnostic output"""
    cirtime: float
    """Total runtime"""
    footrise: float
    tfoot: float
    curfoot: float
    tiltmid: float
    tiltlen: float
    ltdependent: int
    """
    When true, CIRCE uses follows a beam
    using time as the independent variable
    instead of position
    """
    icharge: int
    """
    The space-charge model...
    1: uses simple g-factor space-charge model
    2: includes envelope variation in space-charge model
    3: includes end effects in space-charge model
    4: uses a more accurate model of end effects
    5: uses a Bessel-series model of end effects
    """
    lezbeam: int
    """Turns on use of axial self-field"""
    lperveance: int
    """Turns on use of perveance (transverse self-field)"""
    lemittance: int
    """Turns on use of emittance"""
    lallez: int
    """Turns on use of all axial fields"""
    llinear: int
    """Only includes linear turns in bends"""
    limage: int
    """Turns on use of image fields"""
    lendzero: int
    """
    If true, a zero radius at the first and last
    slice is kept zero
    """
    lsavehist: int
    """Turns on saving of history of envelope"""
    icurload: int
    """
    current-load flag
    0 sets up line-charge profile as function of time
    1 sets up line-charge profile as function of s
    """
    iprofile: int
    """
    line-charge profile flag
    0 uses hyperbolic-tangent profile
    1 uses flat-top profile with linear fall-off
    2 uses flat-top profile with quadratic fall-off
    3 uses flat-top profile with cubic fall-off
    4 uses flat-top profile with Gaussian fall-off
    5 uses flat-top profile with Fermi-function fall-off
    """
    ivelload: int
    """
    velocity-tilt flag
    0 sets up an initial tilt in beam velocity vs time
    1 sets up an initial tilt in beam velocity vs position
    """
    igrid: int
    """
    controls initial spacing of arrival-time values
    0 uniform layout
    1 cell size decreasing near ends
    """
    iemload: int
    """
    emittance-load flag
    0 gives uniform emittance
    1 gives uniform transverse temperature
    2 gives uniform charge density
    3 gives uniform beam radius
    """
    lfixed: int
    """if true, the correct expression for d(lambda)/dz is used"""
    nitfield: int
    """Size of arrays"""
    yflderr: float
    bendcurv: float
    ipipetype: int
    rpipe: float
    xpipeerr: float
    ypipeerr: float
    sinrot: float
    cosrot: float
    nitvartmp: int
    nittmp: int
    varfract: float
    varstepmin: float
    nitmatch: int
    nmax: int
    """besszero real /2.408255577/"""
    lhcir: int
    nhcir: int
    nithist: int
    """Number of slices whose history is saved"""
    jhcir: int
    nitacc: int
    betamid_set: float
    deltbeam_set: float
    iaccl: int
    @property
    def acir(self) -> NDArray[float64]: ...
    @acir.setter
    def acir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Width in x (1)[0]"""
        ...
    @property
    def apcir(self) -> NDArray[float64]: ...
    @apcir.setter
    def apcir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Slope in x (2)[1]"""
        ...
    @property
    def bcir(self) -> NDArray[float64]: ...
    @bcir.setter
    def bcir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Width in y (3)[2]"""
        ...
    @property
    def bpcir(self) -> NDArray[float64]: ...
    @bpcir.setter
    def bpcir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Slope in y (4)[3]"""
        ...
    @property
    def xcir(self) -> NDArray[float64]: ...
    @xcir.setter
    def xcir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Centroid in x (5)[4]"""
        ...
    @property
    def xpcir(self) -> NDArray[float64]: ...
    @xpcir.setter
    def xpcir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Centroid slope in x (6)[5]"""
        ...
    @property
    def ycir(self) -> NDArray[float64]: ...
    @ycir.setter
    def ycir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Centroid in y (7)[6]"""
        ...
    @property
    def ypcir(self) -> NDArray[float64]: ...
    @ypcir.setter
    def ypcir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Centroid slope in y (8)[7]"""
        ...
    @property
    def tcir(self) -> NDArray[float64]: ...
    @tcir.setter
    def tcir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Time (9)[8]"""
        ...
    @property
    def vzcir(self) -> NDArray[float64]: ...
    @vzcir.setter
    def vzcir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Axial velocity over clight (10)[9]"""
        ...
    @property
    def enxcir(self) -> NDArray[float64]: ...
    @enxcir.setter
    def enxcir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Normalized X emittance (11)[10]"""
        ...
    @property
    def enycir(self) -> NDArray[float64]: ...
    @enycir.setter
    def enycir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Normalized Y emittance (12)[11]"""
        ...
    @property
    def cur(self) -> NDArray[float64]: ...
    @cur.setter
    def cur(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Current (13)[12]"""
        ...
    @property
    def dq(self) -> NDArray[float64]: ...
    @dq.setter
    def dq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Charge per slice (14)[13]"""
        ...
    @property
    def den(self) -> NDArray[float64]: ...
    @den.setter
    def den(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Line-charge density times clight (15)[14]"""
        ...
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
        """From dipole"""
        ...
    @property
    def ey(self) -> NDArray[float64]: ...
    @ey.setter
    def ey(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """From dipole"""
        ...
    @property
    def ez(self) -> NDArray[float64]: ...
    @ez.setter
    def ez(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """From accelation gap"""
        ...
    @property
    def ears(self) -> NDArray[float64]: ...
    @ears.setter
    def ears(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """From axially confining ear field"""
        ...
    @property
    def bx(self) -> NDArray[float64]: ...
    @bx.setter
    def bx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """From dipole"""
        ...
    @property
    def by(self) -> NDArray[float64]: ...
    @by.setter
    def by(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """From dipole"""
        ...
    @property
    def bz(self) -> NDArray[float64]: ...
    @bz.setter
    def bz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """(Unused)"""
        ...
    @property
    def dedx(self) -> NDArray[float64]: ...
    @dedx.setter
    def dedx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """From quadrupole"""
        ...
    @property
    def dbdx(self) -> NDArray[float64]: ...
    @dbdx.setter
    def dbdx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """From quadrupole"""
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
    def ezbeam(self) -> NDArray[float64]: ...
    @ezbeam.setter
    def ezbeam(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Self axial electric field"""
        ...
    @property
    def yt(self) -> NDArray[float64]: ...
    @yt.setter
    def yt(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def dy1(self) -> NDArray[float64]: ...
    @dy1.setter
    def dy1(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def dy2(self) -> NDArray[float64]: ...
    @dy2.setter
    def dy2(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def dy3(self) -> NDArray[float64]: ...
    @dy3.setter
    def dy3(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def gtemp(self) -> NDArray[float64]: ...
    @gtemp.setter
    def gtemp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for getezbeam, G-factor"""
        ...
    @property
    def curmid(self) -> NDArray[float64]: ...
    @curmid.setter
    def curmid(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for getezbeam"""
        ...
    @property
    def denmid(self) -> NDArray[float64]: ...
    @denmid.setter
    def denmid(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for getezbeam"""
        ...
    @property
    def dden(self) -> NDArray[float64]: ...
    @dden.setter
    def dden(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for getezbeam"""
        ...
    @property
    def denv(self) -> NDArray[float64]: ...
    @denv.setter
    def denv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for getezbeam"""
        ...
    @property
    def rad(self) -> NDArray[float64]: ...
    @rad.setter
    def rad(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for getezbeam"""
        ...
    @property
    def zeta(self) -> NDArray[float64]: ...
    @zeta.setter
    def zeta(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for getezbeam"""
        ...
    @property
    def sum0(self) -> NDArray[float64]: ...
    @sum0.setter
    def sum0(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for getezbeam"""
        ...
    @property
    def sum1(self) -> NDArray[float64]: ...
    @sum1.setter
    def sum1(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for getezbeam"""
        ...
    @property
    def dlna(self) -> NDArray[float64]: ...
    @dlna.setter
    def dlna(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for getezbeam"""
        ...
    @property
    def dlnb(self) -> NDArray[float64]: ...
    @dlnb.setter
    def dlnb(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for getezbeam"""
        ...
    @property
    def etemp(self) -> NDArray[float64]: ...
    @etemp.setter
    def etemp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for getezbeam"""
        ...
    @property
    def ftemp(self) -> NDArray[float64]: ...
    @ftemp.setter
    def ftemp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for getezbeam"""
        ...
    @property
    def ezval(self) -> NDArray[float64]: ...
    @ezval.setter
    def ezval(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for setears"""
        ...
    @property
    def dummy(self) -> NDArray[float64]: ...
    @dummy.setter
    def dummy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temp space for setears"""
        ...
    @property
    def varold(self) -> NDArray[float64]: ...
    @varold.setter
    def varold(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def varnew(self) -> NDArray[float64]: ...
    @varnew.setter
    def varnew(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def del(self) -> NDArray[float64]: ...
    @del.setter
    def del(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def der(self) -> NDArray[float64]: ...
    @der.setter
    def der(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def delvar(self) -> NDArray[float64]: ...
    @delvar.setter
    def delvar(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ratio(self) -> NDArray[float64]: ...
    @ratio.setter
    def ratio(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def besszeros(self) -> NDArray[float64]: ...
    @besszeros.setter
    def besszeros(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bessdenom(self) -> NDArray[float64]: ...
    @bessdenom.setter
    def bessdenom(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def hscir(self) -> NDArray[float64]: ...
    @hscir.setter
    def hscir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Beam location"""
        ...
    @property
    def hacir(self) -> NDArray[float64]: ...
    @hacir.setter
    def hacir(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def hapcir(self) -> NDArray[float64]: ...
    @hapcir.setter
    def hapcir(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def hbcir(self) -> NDArray[float64]: ...
    @hbcir.setter
    def hbcir(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def hbpcir(self) -> NDArray[float64]: ...
    @hbpcir.setter
    def hbpcir(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def hxcir(self) -> NDArray[float64]: ...
    @hxcir.setter
    def hxcir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X centroid in x"""
        ...
    @property
    def hxpcir(self) -> NDArray[float64]: ...
    @hxpcir.setter
    def hxpcir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X centroid slope"""
        ...
    @property
    def hycir(self) -> NDArray[float64]: ...
    @hycir.setter
    def hycir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y centroid in y"""
        ...
    @property
    def hypcir(self) -> NDArray[float64]: ...
    @hypcir.setter
    def hypcir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y centroid slope"""
        ...
    @property
    def htcir(self) -> NDArray[float64]: ...
    @htcir.setter
    def htcir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Time"""
        ...
    @property
    def hvzcir(self) -> NDArray[float64]: ...
    @hvzcir.setter
    def hvzcir(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Axial velocity"""
        ...
    @property
    def henxcir(self) -> NDArray[float64]: ...
    @henxcir.setter
    def henxcir(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def henycir(self) -> NDArray[float64]: ...
    @henycir.setter
    def henycir(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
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
    @property
    def ct0(self) -> NDArray[float64]: ...
    @ct0.setter
    def ct0(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ctold(self) -> NDArray[float64]: ...
    @ctold.setter
    def ctold(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ctnext(self) -> NDArray[float64]: ...
    @ctnext.setter
    def ctnext(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def betinit(self) -> NDArray[float64]: ...
    @betinit.setter
    def betinit(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def betaold(self) -> NDArray[float64]: ...
    @betaold.setter
    def betaold(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def betanext(self) -> NDArray[float64]: ...
    @betanext.setter
    def betanext(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def curinit(self) -> NDArray[float64]: ...
    @curinit.setter
    def curinit(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def sumslice(self) -> NDArray[float64]: ...
    @sumslice.setter
    def sumslice(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def tout(self) -> NDArray[float64]: ...
    @tout.setter
    def tout(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def accout(self) -> NDArray[float64]: ...
    @accout.setter
    def accout(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def earout(self) -> NDArray[float64]: ...
    @earout.setter
    def earout(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
