"""
wxypy module
===
Copyright (c) 1990-1998, The Regents of the University of California.

All rights reserved.  See LEGAL.LLNL for full text and disclaimer.

This is the parameter and variable database for package WXY of code WARP

XY - PIC package of xy particle code

Alex Friedman, LLNL, (510)422-0827

David P. Grote, LLNL, (510)423-7194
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

wxy: _Forthon_wxy
"""PIC package of XY particle code."""
fcompname: str
realsize: int

def wxygen(): ...
def wxyexe(): ...
def initdtp(*args):
    """
    initdtp(pgroup:ParticleGroup)
    Initializes dtp
    """
    ...
def initzpxy(*args):
    """
    initzpxy(pgroup:ParticleGroup)
    Optionally sets all z values to zbeam.
    """
    ...
def extebxy(*args):
    """
    extebxy(np,xp:real,yp:real,zp:real,uzp:real,gaminv:real,dtl:real,dtr:real,
            bx:real,by:real,bz:real,ex:real,ey:real,ez:real,
            m:real,q:real,bendres:real,bendradi:real,lexbend:logical,gammabar:real,
            zbeam:real,vbeam:real,dt:real,time:real)
    Sets external E and B fields
    """
    ...
def otherexy(*args):
    """
    otherexy(np,xp:real,yp:real,dedr:real,dexdx:real,deydy:real,dbdr:real,
             ex:real,ey:real,ez:real,
             bx:real,by:real,bz:real)
    Sets external E field
    """
    ...
def padvncxy(*args):
    """
    padvncxy(center:string)
    Advances particles and rho
    """
    ...
def fixrhoxy(*args):
    """
    fixrhoxy(rho:real,nx,ny,nz,periinz:logical,lthick:logical)
    Sums end slices of rho for periodicity
    """
    ...
def bendezxy(*args):
    """
    bendezxy(np,xp:real,zp:real,ez:real,bendres:real,bendradi:real,
              bends:logical,bnezflag:logical,linbend:logical)
    Corrects axial electric field for warped geometry
    """
    ...
def epushxy(*args):
    """
    epushxy(np,uxp:real,uyp:real,uzp:real,ex:real,ey:real,ez:real,q:real,m:real,
            dtp:real,fdt:real)
    Particle velocity advance from E field
    """
    ...
def bpushxy(*args):
    """
    bpushxy(np,uxp:real,uyp:real,uzp:real,gaminv:real,bx:real,by:real,bz:real,
            q:real,m:real,dtp:real,fdt:real,ibpush:integer)
    Particle velocity advance from B field
    """
    ...
def xpushxy(*args):
    """
    xpushxy(np,xp:real,yp:real,zp:real,uxp:real,uyp:real,uzp:real,gaminv:real,
            dtp:real)
    Particle position advance
    """
    ...
def setcurrxy(*args):
    """
    setcurrxy(curr:real,np,zp:real,uzp:real,gaminv:real,q:real,wght:real,
              zbeam:real,dzz:real,zzmin:real,dz:real,lthick:logical)
    Computes current
    """
    ...
def setrhoxy(*args):
    """
    setrhoxy(rho1d:real,np:integer,xp:real,yp:real,zp:real,zgrid:real,
             uzp:real,gaminv:real,q:real,wght:real)
    Computes charge density
    """
    ...
def fieldsolxy(*args):
    """
    fieldsolxy(iwhich:integer)
    Complete field solve
    """
    ...
def vpxy(*args):
    """
    vpxy(iwhich:integer)
    Call field solver
    """
    ...
def loadrhoxy(*args):
    """
    loadrhoxy(pgroup:ParticleGroup,ins:integer,nps:integer,is:integer,
              lzero:logical,lfinalize_rho:logical)
    Simple interface to setrhoxy
    """
    ...
def fetchexy(*args):
    """
    fetchexy(pgroup:ParticleGroup,ipmin:integer,ip:integer,is:integer,
             ex:real,ey:real,ez:real)
    Returns electric field on particles from phi
    """
    ...

class wxyerror(Exception): ...

@type_check_only
class _Forthon_wxy(ForthonObject):
    """
    Forthon type of the singleton object `wxy`.
    This class is for type checking only.
    """
    dtpid: int
    """
    ID in the pid array where the time step size for each
    particle is saved.
    """
    lscale_constant_current: int
    """
    Scales particle weights down as
    beamframe accelerates to conserve
    current in lab frame
    """
    ds: float
    """Axial step size, defaults to vbeam*dt"""
    lvzchang: int
    """
    When true, iterative algorithm is used to
    estimate dt.
    """
    lexactds: int
    niter_dt: int
    """Number of iterations in the calculation of dt"""
    lthick: int
    """
    Sets whether to do thick slice model.
    When false, does thin slice model.
    """
    lvp3d: int
    """Sets whether or not to use the 3-D field solver"""
    ldiag: int
    """When false, no diagnostics are done"""
    lexbend: int
    """
    When true, use exact transformation in bend, when
    false, use same transformation as in 3-D code.
    """
    lcommonz: int
    """
    When true, the z of all particles is set to zbeam
    when they are initially created. Otherwise, the
    z's have an artificial spread.
    """
    lwithez: int
    """
    When true, uses an approximate Ez calculated
    Using the potential from the previous step.
    """
    lzstepcorrection: int
    lwxytimesubs: int
    timewxyinit: float
    timewxyvers: float
    timewxygen: float
    timewxyexe: float
    timewxyfin: float
    timestepxy: float
    timeextebxy: float
    timeotherexy: float
    timepadvncxy: float
    timefixrhoxy: float
    timefixcurrxy: float
    timeepushxy: float
    timebpushxy: float
    timexpushxy: float
    timeinitdtp: float
    timesetdtp: float
    timegetnewdtpwithe: float
    timenextbend: float
    timebendezxy: float
    timeexbendcorxy: float
    timebendcorxy: float
    timesetrhoxy: float
    timesetexy: float
    timeloadrhoxy: float
    timesetcurrxy: float
    timebendfieldsolxy: float
    timefieldsolxy: float
    timevpxy: float
    @property
    def xywork(self) -> NDArray[float64]: ...
    @xywork.setter
    def xywork(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Work array for the 2D FFT solver"""
        ...
    @property
    def xyphisave(self) -> NDArray[float64]: ...
    @xyphisave.setter
    def xyphisave(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Work array for the 2D FFT solver"""
        ...
