"""
f3dpy module
===
Copyright (c) 1990-1998, The Regents of the University of California.

All rights reserved.  See LEGAL.LLNL for full text and disclaimer.

This is the parameter and variable database for package F3D of code WARP6

fieldsolver package and test driver

Alex Friedman, LLNL, (510)422-0827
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

f3d: _Forthon_f3d
"""3D fieldsolver package and test driver."""
fcompname: str
realsize: int

def checkconductors(*args):
    """
    checkconductors(nx:integer,ny:integer,nz:integer,
                    nxlocal:integer,nylocal:integer,nzlocal:integer,
                    dx:real,dy:real,dz:real,
                    conductors:ConductorType,fsdecomp:Decomposition)
    """
    ...
def getmglevels(*args):
    """
    getmglevels(nx:integer,ny:integer,nz:integer,
                nxlocal:integer,nylocal:integer,nzlocal:integer,
                dx:real,dy:real,dz:real,
                conductors:ConductorType,fsdecomp:Decomposition)
    Calculates levels of coarsening. Note that mglevels
    must be zero when calling this routine.
    """
    ...
def applyboundaryconditions3d(*args):
    """
    applyboundaryconditions3d(nx:integer,ny:integer,nz:integer,
                              nxguard:integer,nyguard:integer,nzguard:integer,
                              u:real,ncomp:integer,
                              bounds:integer,lwithdirichlet:logical,
                              lzerodirichlet:logical)
    Applies boundary condition to the potential array
    """
    ...
def multigrid3df(*args):
    """
    multigrid3df(iwhich:integer,nx:integer,ny:integer,nz:integer,
                 nxlocal:integer,nylocal:integer,nzlocal:integer,
                 nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
                 nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
                 dx:real,dy:real,dz:real,
                 phi(-nxguardphi:nxlocal+nxguardphi,
                     -nyguardphi:nylocal+nyguardphi,
                     -nzguardphi:nzlocal+nzguardphi):real,
                 rho(-nxguardrho:nxlocal+nxguardrho,
                     -nyguardrho:nylocal+nyguardrho,
                     -nzguardrho:nzlocal+nzguardrho):real,
                 rstar(-1:nzlocal+1):real,linbend:logical,
                 bound0:integer,boundnz:integer,boundxy:integer,
                 l2symtry:logical,l4symtry:logical,
                 xmmin:real,ymmin:real,zmmin:real)
    Solves Poisson's equation using the multigrid method. This uses variables
    from the f3d package to control the iterations and conductors.
    """
    ...
def multigrid3dsolve(*args):
    """
    multigrid3dsolve(iwhich:integer,nx:integer,ny:integer,nz:integer,
                     nxlocal:integer,nylocal:integer,nzlocal:integer,
                     nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
                     nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
                     dx:real,dy:real,dz:real,
                     phi(-nxguardphi:nxlocal+nxguardphi,
                         -nyguardphi:nylocal+nyguardphi,
                         -nzguardphi:nzlocal+nzguardphi):real,
                     rho(-nxguardrho:nxlocal+nxguardrho,
                         -nyguardrho:nylocal+nyguardrho,
                         -nzguardrho:nzlocal+nzguardrho):real,
                     rstar(-1:nzlocal+1):real,linbend:logical,bounds(0:5):integer,
                     xmmin:real,ymmin:real,zmmin:real,
                     mgparam:real,mgform:integer,mgiters:integer,
                     mgmaxiters:integer,mgmaxlevels:integer,mgerror:real,mgtol:real,
                     mgverbose:integer,
                     downpasses:integer,uppasses:integer,
                     lcndbndy:logical,laddconductor:logical,icndbndy:integer,
                     gridmode:integer,conductors:ConductorType,
                     lprecalccoeffs:logical,fsdecomp:Decomposition)
    Solves Poisson's equation using the multigrid method. All input is
    through the argument list.
    """
    ...
def fullmultigrid3dsolve(*args):
    """
    fullmultigrid3dsolve(iwhich:integer,mglevel:integer,
                         nx:integer,ny:integer,nz:integer,
                         nxlocal:integer,nylocal:integer,nzlocal:integer,
                         nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
                         nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
                         dx:real,dy:real,dz:real,
                         phi(-nxguardphi:nxlocal+nxguardphi,
                             -nyguardphi:nylocal+nyguardphi,
                             -nzguardphi:nzlocal+nzguardphi):real,
                         rho(-nxguardrho:nxlocal+nxguardrho,
                             -nyguardrho:nylocal+nyguardrho,
                             -nzguardrho:nzlocal+nzguardrho):real,
                         rstar(-1:nzlocal+1):real,linbend:logical,
                         bounds(0:5):integer,
                         xmmin:real,ymmin:real,zmmin:real,
                         mgparam:real,mgiters:integer,
                         mgmaxiters:integer,mgmaxvcycles:integer,
                         mgmaxlevels:integer,
                         mgerror:real,mgtol:real,
                         mgverbose:integer,
                         downpasses:integer,uppasses:integer,
                         lcndbndy:logical,laddconductor:logical,icndbndy:integer,
                         gridmode:integer,conductors:ConductorType,
                         lprecalccoeffs:logical,fsdecomp:Decomposition)
    Solves Poisson's equation using the full multigrid method. All input is
    through the argument list.
    """
    ...
def multigrid2dsolve(*args):
    """
    multigrid2dsolve(iwhich:integer,nx:integer,nz:integer,
                     nxlocal:integer,nzlocal:integer,
                     nxguardphi:integer,nzguardphi:integer,
                     nxguardrho:integer,nzguardrho:integer,
                     dx:real,dz:real,
                     phi(-nxguardphi:nxlocal+nxguardphi,
                         -nzguardphi:nzlocal+nzguardphi):real,
                     rho(-nxguardrho:nxlocal+nxguardrho,
                         -nzguardrho:nzlocal+nzguardrho):real,
                     bounds(0:5):integer,
                     xmminlocal:real,
                     mgparam:real,mgform:integer,mgiters:integer,mgmaxiters:integer,
                     mgmaxlevels:integer,mgerror:real,mgtol:real,mgverbose:integer,
                     downpasses:integer,uppasses:integer,
                     lcndbndy:logical,laddconductor:logical,icndbndy:integer,
                     gridmode:integer,conductors:ConductorType,lrz:logical,
                     lmagnetostatic:logical,
                     fsdecomp:Decomposition)
    Solves Poisson's equation in 2D using the multigrid method. All input is
    through the argument list.
    2D slice solver for w3d package
    """
    ...
def multigrid2dslicesolve(*args):
    """
    multigrid2dslicesolve(iwhich:integer,nx:integer,ny:integer,
                          nxlocal:integer,nylocal:integer,
                          nxguardphi:integer,nyguardphi:integer,
                          nxguardrho:integer,nyguardrho:integer,
                          dx:real,dy:real,zgrid:real,
                          phi(-nxguardphi:nxlocal+nxguardphi,
                              -nyguardphi:nylocal+nyguardphi):real,
                          rho(-nxguardrho:nxlocal+nxguardrho,
                              -nyguardrho:nylocal+nyguardrho):real,
                          bounds(0:5):integer,
                          xmminlocal:real,ymminlocal:real,
                          mgparam:real,mgform:integer,mgiters:integer,mgmaxiters:integer,
                          mgmaxlevels:integer,mgerror:real,mgtol:real,mgverbose:integer,
                          downpasses:integer,uppasses:integer,
                          lcndbndy:logical,laddconductor:logical,icndbndy:integer,
                          gridmode:integer,conductors:ConductorType,
                          fsdecomp:Decomposition)
    Solves Poisson's equation in 2D using the multigrid method. All input is
    through the argument list.
    """
    ...
def multigrid2ddielectricsolve(*args):
    """
    multigrid2ddielectricsolve(iwhich:integer,nx:integer,nz:integer,
                     nxlocal:integer,nzlocal:integer,
                     nxguardphi:integer,nzguardphi:integer,
                     nxguardrho:integer,nzguardrho:integer,
                     dx:real,dz:real,
                     phi(-nxguardphi:nxlocal+nxguardphi,
                         -nzguardphi:nzlocal+nzguardphi):real,
                     rho(-nxguardrho:nxlocal+nxguardrho,
                         -nzguardrho:nzlocal+nzguardrho):real,
                     epsilon(0:nxlocal+1,0:nzlocal+1):real,
                     bounds(0:5):integer,xmminlocal:real,
                     mgparam:real,mgiters:integer,mgmaxiters:integer,
                     mgmaxlevels:integer,mgerror:real,mgtol:real,mgverbose:integer,
                     downpasses:integer,uppasses:integer,
                     lcndbndy:logical,laddconductor:logical,
                     gridmode:integer,conductors:ConductorType,lrz:logical,
                     fsdecomp:Decomposition)
    Solves Poisson's equation in 2D with a variable dielectric using the
    multigrid method. All input is through the argument list.
    """
    ...
def multigrid3ddielectricsolve(*args):
    """
    multigrid3ddielectricsolve(iwhich:integer,nx:integer,ny:integer,nz:integer,
                     nxlocal:integer,nylocal:integer,nzlocal:integer,
                     nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
                     nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
                     dx:real,dy:real,dz:real,
                     phi(-nxguardphi:nxlocal+nxguardphi,
                         -nyguardphi:nylocal+nyguardphi,
                         -nzguardphi:nzlocal+nzguardphi):real,
                     rho(-nxguardrho:nxlocal+nxguardrho,
                         -nyguardrho:nylocal+nyguardrho,
                         -nzguardrho:nzlocal+nzguardrho):real,
                     epsilon(0:nxlocal+1,0:nylocal+1,0:nzlocal+1):real,
                     bounds(0:5):integer,xmminlocal:real,ymminlocal:real,
                     mgparam:real,mgiters:integer,mgmaxiters:integer,
                     mgmaxlevels:integer,mgerror:real,mgtol:real,mgverbose:integer,
                     downpasses:integer,uppasses:integer,
                     lcndbndy:logical,laddconductor:logical,
                     gridmode:integer,conductors:ConductorType,
                     fsdecomp:Decomposition)
    Solves Poisson's equation in 3D with a variable dielectric using the
    multigrid method. All input is through the argument list.
    """
    ...
def mgsolveimplicites3d(*args):
    """
    mgsolveimplicites3d(iwhich:integer,nx:integer,ny:integer,nz:integer,
                        nxlocal:integer,nylocal:integer,nzlocal:integer,
                        dx:real,dy:real,dz:real,phi:real,rho:real,
                        ns:integer,qomdt:real,chi0:real,rstar:real,linbend:logical,
                        withbadvance:logical,
                        bounds(0:5):integer,
                        xmminlocal:real,ymminlocal:real,zmminlocal:real,
                        zgrid:real,mgparam:real,
                        mgiters:integer,mgmaxiters:integer,mgmaxlevels:integer,
                        mgerror:real,mgtol:real,mgverbose:integer,
                        downpasses:integer,uppasses:integer,lcndbndy:logical,
                        laddconductor:logical,icndbndy:integer,
                        gridmode:integer,conductors:ConductorType,
                        fsdecomp:Decomposition)
    Solves Poisson's equation in 3D using the multigrid method including
    the implicit susceptability. All input is through the argument list.
    """
    ...
def residual3d(*args):
    """
    residual3d(nxlocal:integer,nylocal:integer,nzlocal:integer,
               nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
               nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
               nxguardres:integer,nyguardres:integer,nzguardres:integer,
               dxsqi:real,dysqi:real,dzsqi:real,
               phi(-nxguardphi:nxlocal+nxguardphi,
                   -nyguardphi:nylocal+nyguardphi,
                   -nzguardphi:nzlocal+nzguardphi):real,
               rho(-nxguardrho:nxlocal+nxguardrho,
                   -nyguardrho:nylocal+nyguardrho,
                   -nzguardrho:nzlocal+nzguardrho):real,
               res(-nxguardres:nxlocal+nxguardres,
                   -nyguardres:nylocal+nyguardres,
                   -nzguardres:nzlocal+nzguardres):real,
               mglevel:integer,bounds(0:5):integer,
               mgparam:real,mgform:integer,mgform2init:logical,
               lcndbndy:logical,icndbndy:integer,conductors:ConductorType,
               lprecalccoeffs:logical)
    Calculates the residual for 3d arrays
    """
    ...
def residual2d(*args):
    """
    residual2d(nxlocal:integer,nzlocal:integer,
               nxguardphi:integer,nzguardphi:integer,
               nxguardrho:integer,nzguardrho:integer,
               nxguardres:integer,nzguardres:integer,
               dxsqi:real,dzsqi:real,
               xminodx:real,lrz:logical,lmagnetostatic:logical,phi:real,rho:real,res:real,
               mglevel:integer,bounds(0:5):integer,mgform:integer,mgform2init:integer,
               lcndbndy:logical,icndbndy:integer,conductors:ConductorType)
    Calculates the residual for 2d arrays
    """
    ...
def residual2dslice(*args):
    """
    residual2dslice(nxlocal:integer,nylocal:integer,
                    nxguardphi:integer,nyguardphi:integer,
                    nxguardrho:integer,nyguardrho:integer,
                    nxguardres:integer,nyguardres:integer,
                    dxsqi:real,dysqi:real,
                    xminodx:real,yminody:real,phi:real,rho:real,res:real,
                    mglevel:integer,bounds(0:5):integer,mgform:integer,mgform2init:integer,
                    lcndbndy:logical,icndbndy:integer,conductors:ConductorType)
    Calculates the residual for 2d arrays
    """
    ...
def residual2ddielectric(*args):
    """
    residual2ddielectric(nxlocal:integer,nzlocal:integer,
               nxguardphi:integer,nzguardphi:integer,
               nxguardrho:integer,nzguardrho:integer,
               nxguardres:integer,nzguardres:integer,
               phi:real,rho:real,epsilon:real,res:real,dx:real,dz:real,
               mglevel:integer,localbounds(0:5):integer,lcndbndy:logical,
               conductors:ConductorType,xminodx:real,lrz:logical)
    Calculates the residual for 3d arrays with dielectric solver
    """
    ...
def residual3ddielectric(*args):
    """
    residual3ddielectric(nxlocal:integer,nylocal:integer,nzlocal:integer,
               nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
               nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
               nxguardres:integer,nyguardres:integer,nzguardres:integer,
               phi:real,rho:real,epsilon:real,res:real,dx:real,dy:real,dz:real,
               mglevel:integer,localbounds(0:5):integer,lcndbndy:logical,
               conductors:ConductorType,xminodx:real,yminodx:real)
    Calculates the residual for 2d arrays with a variable dielectric
    """
    ...
def restrict3d(*args):
    """
    restrict3d(nx:integer,ny:integer,nz:integer,
               nxlocal:integer,nylocal:integer,nzlocal:integer,
               nxguardres:integer,nyguardres:integer,nzguardres:integer,
               res(-nxguardres:nxlocal+nxguardres,
                   -nyguardres:nylocal+nyguardres,
                   -nzguardres:nzlocal+nzguardres):real,
               nxcoarse:integer,nycoarse:integer,nzcoarse:integer,
               nxlocalcoarse:integer,nylocalcoarse:integer,nzlocalcoarse:integer,
               nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
               rhocoarse(-nxguardrho:nxlocalcoarse+nxguardrho,
                         -nyguardrho:nylocalcoarse+nyguardrho,
                         -nzguardrho:nzlocalcoarse+nzguardrho):real,
               ff:real,bounds(0:5):integer,boundscoarse(0:5):integer,
               lxoffset:integer,lyoffset:integer,lzoffset:integer)
    Restricts phi in 3 dimensions
    """
    ...
def expand3d(*args):
    """
    expand3d(nx:integer,ny:integer,nz:integer,
             nxlocal:integer,nylocal:integer,nzlocal:integer,
             nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
             phi(-nxguardphi:nxlocal+nxguardphi,
                 -nyguardphi:nylocal+nyguardphi,
                 -nzguardphi:nzlocal+nzguardphi):real,
             nxcoarse:integer,nycoarse:integer,nzcoarse:integer,
             nxlocalcoarse:integer,nylocalcoarse:integer,nzlocalcoarse:integer,
             phicoarse(-1:nxlocalcoarse+1,
                       -1:nylocalcoarse+1,
                       -1:nzlocalcoarse+1):real,
             bounds(0:5):integer,lxoffset:integer,lyoffset:integer,lzoffset:integer,
             conductors:ConductorType,lprecalccoeffs:logical)
    Expands phi in 3 dimensiosn
    """
    ...
def sorhalfpass3d(*args):
    """
    sorhalfpass3d(parity:integer,mglevel:integer,
                  nxlocal:integer,nylocal:integer,nzlocal:integer,
                  nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
                  nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
                  phi(-nxguardphi:nxlocal+nxguardphi,
                      -nyguardphi:nylocal+nyguardphi,
                      -nzguardphi:nzlocal+nzguardphi):real,
                  rho(-nxguardrho:nxlocal+nxguardrho,
                      -nyguardrho:nylocal+nyguardrho,
                      -nzguardrho:nzlocal+nzguardrho):real,
                  rstar(-1:nzlocal+1):real,dxsqi:real,dysqi:real,dzsqi:real,
                  linbend:logical,bendx(-1:nxlocal):real,bounds(0:5):integer,
                  mgparam:real,mgform:integer,
                  lcndbndy:logical,icndbndy:integer,conductors:ConductorType,
                  lprecalccoeffs:logical)
    Performs one pass of SOR relaxation, either even or odd.
    """
    ...
def cond_potmg(*args):
    """
    cond_potmg(interior:ConductorInteriorType,
               nxlocal:integer,nylocal:integer,nzlocal:integer,
               nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
               phi(-nxguardphi:nxlocal+nxguardphi,
                   -nyguardphi:nylocal+nyguardphi,
                   -nzguardphi:nzlocal+nzguardphi):real,
               mglevel:integer,mgform:integer,mgform2init:logical)
    Sets voltage on interior of conductors
    """
    ...
def cond_zerorhointerior(*args):
    """
    cond_zerorhointerior(interior:ConductorInteriorType,
                         nxlocal:integer,nylocal:integer,nzlocal:integer,
                         nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
                         rho(-nxguardrho:nxlocal+nxguardrho,
                             -nyguardrho:nylocal+nyguardrho,
                             -nzguardrho:nzlocal+nzguardrho):real)
    Sets rho to zero inside conductor points.
    """
    ...
def cond_sumrhointerior(*args):
    """
    cond_sumrhointerior(interior:ConductorInteriorType,
                        nxlocal:integer,nylocal:integer,nzlocal:integer,
                        nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
                        rho(-nxguardrho:nxlocal+nxguardrho,
                            -nyguardrho:nylocal+nyguardrho,
                            -nzguardrho:nzlocal+nzguardrho):real,
                        ixmin:integer,ixmax:integer,iymin:integer,iymax:integer,
                        izmin:integer,izmax:integer)
    """
    ...
def subcond_sumrhointerior(*args):
    """
    subcond_sumrhointerior(rhosum:real,interior:ConductorInteriorType,
                           nxlocal:integer,nylocal:integer,nzlocal:integer,
                           nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
                           rho(-nxguardrho:nxlocal+nxguardrho,
                               -nyguardrho:nylocal+nyguardrho,
                               -nzguardrho:nzlocal+nzguardrho):real,
                           ixmin:integer,ixmax:integer,iymin:integer,iymax:integer,
                           izmin:integer,izmax:integer)
    """
    ...
def setupconductorfielddata(*args):
    """
    setupconductorfielddata(nx:integer,ny:integer,nz:integer,
                            nxlocal:integer,nylocal:integer,nzlocal:integer,
                            dx:real,dy:real,dz:real,
                            conductors:ConductorType,fsdecomp:Decomposition)
    """
    ...
def getefieldatconductorsubgrid(*args):
    """
    getefieldatconductorsubgrid(conductors:ConductorType,
                         dx:real,dy:real,dz:real,
                         nxlocal:integer,nylocal:integer,nzlocal:integer,
                         nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
                         phi(-nxguardphi:nxlocal+nxguardphi,
                             -nyguardphi:nylocal+nyguardphi,
                             -nzguardphi:nzlocal+nzguardphi):real,
                         bounds(0:5):integer)
    """
    ...
def fixefieldatconductorpoints(*args):
    """
    fixefieldatconductorpoints(conductors:ConductorType,
                               dx:real,dy:real,dz:real,
                               nxlocal:integer,nylocal:integer,nzlocal:integer,
                               nxguarde:integer,nyguarde:integer,nzguarde:integer,
                               field(-nxguarde:nxlocal+nxguarde,
                                     -nyguarde:nylocal+nyguarde,
                                     -nzguarde:nzlocal+nzguarde):real)
    Fix the two point finite difference operator at conductor points.
    """
    ...
def sete3dwithconductor(*args):
    """
    sete3dwithconductor(conductors:ConductorType,
                        np:integer,xp(np):real,yp(np):real,zp(np):real,
                        efetch:integer,ex(np):real,ey(np):real,ez(np):real,
                        zgrid:real,xmmin:real,ymmin:real,zmmin:real,
                        dx:real,dy:real,dz:real,
                        nxlocal:integer,nylocal:integer,nzlocal:integer,
                        nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
                        nxguarde:integer,nyguarde:integer,nzguarde:integer,
                        phi(-nxguardphi:nxlocal+nxguardphi,
                            -nyguardphi:nylocal+nyguardphi,
                            -nzguardphi:nzlocal+nzguardphi):real,
                        selfe:real,
                        l2symtry:logical,l4symtry:logical,lcylindrical:logical)
    """
    ...
def sete3dongridwithconductor(*args):
    """
    sete3dongridwithconductor(conductors:ConductorType,phi:real,
                          dx:real,dy:real,dz:real,
                          nx:integer,ny:integer,nz:integer,
                          ex:real,ey:real,ez:real,
                          nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
                          bounds(0:5):integer)
    """
    ...
def multigridbe3df(*args):
    """
    multigridbe3df(iwhich:integer,nx:integer,ny:integer,nzlocal:integer,nz:integer,
                 dx:real,dy:real,dz:real,phi:real,rho:real,
                 rstar:real,linbend:logical,
                 bound0:integer,boundnz:integer,boundxy:integer,
                 l2symtry:logical,l4symtry:logical,
                 xmmin:real,ymmin:real,zmmin:real,
                 iondensity:real,electrontemperature:real,plasmapotential:real,
                 electrondensitymaxscale:real)
    Solves Poisson's equation using the multigrid method, including the
    Boltzmann electron term. This uses variables
    from the f3d package to control the iterations and conductors.
    """
    ...
def multigridbe3dsolve(*args):
    """
    multigridbe3dsolve(iwhich:integer,
                 nx:integer,ny:integer,nz:integer,
                 nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
                 nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
                 dx:real,dy:real,dz:real,phi:real,rho:real,
                 rstar:real,linbend:logical,bounds(0:5):integer,
                 xmmin:real,ymmin:real,zmmin:real,
                 mgparam:real,mgiters:integer,mgmaxiters:integer,
                 mgmaxlevels:integer,mgerror:real,mgtol:real,mgverbose:integer,
                 downpasses:integer,uppasses:integer,
                 lcndbndy:logical,laddconductor:logical,icndbndy:integer,
                 gridmode:integer,conductors:ConductorType,
                 iondensitygrid3d:Grid3dtype,fsdecomp:Decomposition)
    Solves Poisson's equation using the multigrid method, including the
    Boltzmann electron term. All input is through the argument list.
    """
    ...
def setupiondensitygrid3d(*args):
    """
    setupiondensitygrid3d(xmmin:real,ymmin:real,zmmin:real,dx:real,dy:real,dz:real,
                          nx:integer,ny:integer,nzlocal:integer,
                          nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
                          rho:real,iondensitygrid3d:Grid3dtype)
    Sets up the iondensity grid for the 3d Boltzman electron
    field solver.
    """
    ...
def init_bfieldsolver(*args):
    """
    init_bfieldsolver(bfstype:integer)
    Initializes the B-field solver
    """
    ...
def bfieldsol3d(*args):
    """
    bfieldsol3d(iwhich)
    Self B-field solver
    """
    ...
def loadj3d(*args):
    """
    loadj3d(pgroup:ParticleGroup,ins:integer,nps:integer,is:integer,lzero:logical,
            lfinalize_rho:logical)
    Provides a simple interface to the current density
    loading routine setj3d
    """
    ...
def applyjboundaryconditions(*args):
    """
    applyjboundaryconditions(bfield:BFieldGridType,
                             boundxy:integer,bound0:integer,boundnz:integer)
    """
    ...
def setb3d(*args):
    """
    setb3d(b(0:2,0:nxlocal,0:nylocal,0:nzlocal):real,
           np:integer,xp:real,yp:real,zp:real,zgrid:real,
           bx:real,by:real,bz:real,nxlocal:integer,nylocal:integer,nzlocal:integer,
           nxguardb:integer,nyguardb:integer,nzguardb:integer,
           dx:real,dy:real,dz:real,xmmin:real,ymmin:real,zmmin:real,
           l2symtry:logical,l4symtry:logical,lcylindrical:logical)
    """
    ...
def fetchafrompositions3d(*args):
    """
    fetchafrompositions3d(a(0:2,-nxguarda:nxlocal+nxguarda,
                                -nyguarda:nylocal+nyguarda,
                                -nzguarda:nzlocal+nzguarda):real,
                          np:integer,
                          xp(np):real,yp(np):real,zp(np):real,ap(0:2,np):real,
                          zgrid:real,
                          nxlocal:integer,nylocal:integer,nzlocal:integer,
                          nxguarda:integer,nyguarda:integer,nzguarda:integer,
                          dx:real,dy:real,dz:real,xmmin:real,ymmin:real,zmmin:real,
                          l2symtry:logical,l4symtry:logical,lcylindrical:logical)
    """
    ...
def getbfroma3d(*args):
    """
    getbfroma3d(a(0:2,-nxguarda:nxlocal+nxguarda,
                      -nyguarda:nylocal+nyguarda,
                      -nzguarda:nzlocal+nzguarda):real,
                b(0:2,-nxguardb:nxlocal+nxguardb,
                      -nyguardb:nylocal+nyguardb,
                      -nzguardb:nzlocal+nzguardb):real,
                nxlocal:integer,nylocal:integer,nzlocal:integer,
                nxguarda:integer,nyguarda:integer,nzguarda:integer,
                nxguardb:integer,nyguardb:integer,nzguardb:integer,
                dx:real,dy:real,dz:real,
                xmmin:real,lcylindrical:logical,lusevectorpotential:logical)
    """
    ...
def curl3d(*args):
    """
    curl3d(a:real,b:real,nx:integer,ny:integer,nzlocal:integer,
           nxguarda:integer,nyguarda:integer,nzguarda:integer,
           nxguardb:integer,nyguardb:integer,nzguardb:integer,
           dx:real,dy:real,dz:real,
           xmmin:real,lcylindrical:logical)
    Calculates the curl of the input array a, putting
    the result into b.
    """
    ...
def setj3d(*args):
    """
    setj3d(j(0:2,-nxguardj:nxlocal+nxguardj,
                 -nyguardj:nylocal+nyguardj,
                 -nzguardj:nzlocal+nzguardj):real,
           j1d:real,np:integer,xp:real,yp:real,zp:real,
           zgrid:real,uxp:real,uyp:real,uzp:real,gaminv:real,q:real,w:real,
           nw:integer,wghtp:real,depos:string,
           nxlocal:integer,nylocal:integer,nzlocal:integer,
           nxguardj:integer,nyguardj:integer,nzguardj:integer,
           dx:real,dy:real,dz:real,xmmin:real,ymmin:real,zmmin:real,
           l2symtry:logical,l4symtry:logical,lcylindrical:logical)
    Computes current density
    """
    ...
def getjforfieldsolve(): ...
def setjforfieldsolve3d(*args):
    """
    setjforfieldsolve3d(nxlocal:integer,nylocal:integer,nzlocal:integer,
                        j(0:2,-nxguardj:nxlocal+nxguardj,
                              -nyguardj:nylocal+nyguardj,
                              -nzguardj:nzlocal+nzguardj):real,
                        nxp:integer,nyp:integer,nzp:integer,
                        jp(0:2,-nxguardj:nxp+nxguardj,
                               -nyguardj:nyp+nyguardj,
                               -nzguardj:nzp+nzguardj):real,
                        nxguardj:integer,nyguardj:integer,nzguardj:integer,
                        fsdecomp:Decomposition,ppdecomp:Decomposition)
    """
    ...
def setupbfieldsforparticles3d(*args):
    """
    setupbfieldsforparticles3d(ns:integer,ndts:integer,it:integer,
                               bfield:BFieldGridType,bfieldp:BFieldGridType)
    """
    ...
def fetchb3dfrompositions(*args):
    """
    fetchb3dfrompositions(jsid:integer,ndts:integer,n:integer,x(n):real,y(n):real,z(n):real,
                          bx(n):real,by(n):real,bz(n):real)
    """
    ...
def fetcha(*args):
    """fetcha(n:integer,x(n):real,y(n):real,z(n):real,a(n):real)"""
    ...
def getbforparticles(): ...
def bvp3d(*args):
    """bvp3d(iwhich:integer,bfstype:integer)"""
    ...
def getanalyticbtheta(*args):
    """
    getanalyticbtheta(b(0:2,-nxguardb:nxlocal+nxguardb,
                            -nyguardb:nylocal+nyguardb,
                            -nzguardb:nzlocal+nzguardb):real,
                      j(0:2,-nxguardj:nxlocal+nxguardj,
                            -nyguardj:nylocal+nyguardj,
                            -nzguardj:nzlocal+nzguardj):real,
                      nxlocal:integer,nylocal:integer,nzlocal:integer,
                      nxguardb:integer,nyguardb:integer,nzguardb:integer,
                      nxguardj:integer,nyguardj:integer,nzguardj:integer,
                      dx:real,xmmin:real)
    Calculate and analytic Btheta
    """
    ...
def vpoisrzb(*args):
    """
    vpoisrzb(iwhich:integer,a:real,kzsq:real,attz:real,filt:real,
             lr:real,lz:real,nr:integer,nz:integer,
             rfsmat:real,scrtch2:real,axis:integer)
    FFT/tridiag Poisson solver for B fields
    """
    ...
def gathersourcefromchild(*args):
    """
    gathersourcefromchild(rho:real,nc:integer,ng:integer,nn:integer,
                          childrho:real,cnn:integer,
                          l:integer,u:integer,fulllower:integer,
                          childlower:integer,childupper:integer,
                          r:integer,weights:real,
                          radius:real,cradius:real,lcylinderical:logical)
    """
    ...
def gatherpotentialfromparents(*args):
    """
    gatherpotentialfromparents(potential:real,nc:integer,ng:integer,nn:integer,
                               l:integer,u:integer,fulllower:integer,
                               parentpotential:real,pnn:integer,
                               parentlower:integer,r:integer)
    """
    ...
def vpois3d(*args):
    """
    vpois3d(iwhich:integer,a:real,ak:real,kxsq:real,kysq:real,kzsq:real,
            attx:real,atty:real,attz:real,filt:real,
            lx:real,ly:real,lz:real,nx:integer,ny:integer,nzlocal:integer,
            nz:integer,
            nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
            w:real,xywork:real,zwork:real,ibc:integer,
            l2symtry:logical,l4symtry:logical,
            bound0:integer,boundnz:integer,boundxy:integer)
    The 3d Poisson solver
    """
    ...
def vp3x(*args):
    """
    vp3x(iwhich)
    Python-level interface to VPOIS3d, using FS3 database variables
    The user program should declare a similar subroutine w/ its vars.
    """
    ...
def vpois2d(*args):
    """
    vpois2d(iwhich,a:real,ak:real,kxsq:real,kysq:real,attx:real,atty:real,
            filt:real,lx:real,ly:real,nx:integer,ny:integer,
            nxguardphi:integer,nyguardphi:integer,
            work:real,xywork:real,ibc,
            l2symtry:logical,l4symtry:logical)
    The 2d Sine-Sine Poisson solver
    """
    ...
def vsftx(*args):
    """
    vsftx(a:real,work:real,cp:real,cm:real,nx:integer,ny:integer,
          nxguardphi:integer,nyguardphi:integer,isetup)
    Vectorized Sine Fourier Transform in X
    """
    ...
def vsfty(*args):
    """
    vsfty(a:real,work:real,cp:real,cm:real,nx:integer,ny:integer,
          nxguardphi:integer,nyguardphi:integer,isetup)
    Vectorized Sine Fourier Transform in Y
    """
    ...
def vpftx(*args):
    """
    vpftx(nx:integer,ny:integer,nz:integer,
          nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
          a:real,norm:real,esx:integer,esy:integer,xywork:real)
    Vectorized Real Periodic Fourier Transform in X
    """
    ...
def vpfty(*args):
    """
    vpfty(nx:integer,ny:integer,nz:integer,
          nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
          a:real,norm:real,esx:integer,esy:integer,xywork:real)
    Vectorized Real Periodic Fourier Transform in Y
    """
    ...
def vpftz(*args):
    """
    vpftz(nx:integer,ny:integer,nz:integer,
          nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
          a:real,norm:real,esx:integer,esy:integer,zwork:real)
    Vectorized Real Periodic Fourier Transform in Z
    """
    ...
def vpftxi(*args):
    """
    vpftxi(nx:integer,ny:integer,nz:integer,
           nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
           a:real,norm:real,esx:integer,esy:integer,xywork:real)
    Vectorized Real Periodic Fourier Transform in X
    """
    ...
def vpftyi(*args):
    """
    vpftyi(nx:integer,ny:integer,nz:integer,
           nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
           a:real,norm:real,esx:integer,esy:integer,xywork:real)
    Vectorized Real Periodic Fourier Transform in Y
    """
    ...
def vpftzi(*args):
    """
    vpftzi(nx:integer,ny:integer,nz:integer,
           nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
           a:real,norm:real,esx:integer,esy:integer,zwork:real)
    Vectorized Real Periodic Fourier Transform in Z
    """
    ...
def cosqx(*args):
    """
    cosqx(a:real,w:real,c:real,nx:integer,ny:integer,
          nxguardphi:integer,nyguardphi:integer,
          isetup:integer,isign:integer)
    """
    ...
def cosqy(*args):
    """
    cosqy(a:real,w:real,c:real,nx:integer,ny:integer,
          nxguardphi:integer,nyguardphi:integer,
          isetup:integer,isign:integer)
    """
    ...
def vrpft2(*args):
    """
    vrpft2(a:real, b:real, n:integer, incp:integer, lenv:integer, lfd:integer)
    Vectorized Real Periodic Fourier Transform, 2 at a time
    """
    ...
def vrpfti2(*args):
    """
    vrpfti2(a:real, b:real, n:integer, incp:integer, lenv:integer, lfd:integer)
    Vectorized Real Periodic Fourier Transform Inverse, 2 at a time
    """
    ...
def vcpft(*args):
    """
    vcpft(r:real,i:real,n:integer,incp:integer,signp:integer,lenv:integer,
          lfd:integer)
    """
    ...
def attenuate(*args):
    """
    attenuate(nx:integer,ny:integer,nz:integer,
              nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
              a:real,
              attx:real,atty:real,attz:real,
              ikxmin:integer,ikymin:integer,esx:integer,esy:integer,esz:integer)
    """
    ...
def unattenuate(*args):
    """
    unattenuate(nx:integer,ny:integer,nz:integer,
                nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
                a:real,
                attx:real,atty:real,attz:real,
                ikxmin:integer,ikymin:integer,esx:integer,esy:integer,esz:integer)
    """
    ...
def rhotophi(*args):
    """
    rhotophi(nx:integer,ny:integer,nz:integer,
             nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
             a:real,kxsq:real,kysq:real,kzsq:real,
             ikxmin:integer,ikymin:integer,esx:integer,esy:integer,esz:integer)
    """
    ...
def phitorho(*args):
    """
    phitorho(nx:integer,ny:integer,nz:integer,
             nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
             a:real,kxsq:real,kysq:real,kzsq:real,
             ikxmin:integer,ikymin:integer,esx:integer,esy:integer,esz:integer)
    """
    ...
def pipe3df(*args):
    """
    pipe3df(iwhich,pipeshpe:real,rho:real,phi:real,kxsq:real,kysq:real,
            kzsq:real,attx:real,atty:real,attz:real,filt:real,
            xlen:real,ylen:real,zlen:real,nx:integer,ny:integer,nzlocal:integer,
            nz:integer,
            nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
            scrtch:real,
            l2symtry:logical,l4symtry:logical)
    External interface to capacity field solver
    """
    ...
def pipest3d(*args):
    """
    pipest3d(pipeshpe:real,cap:real,phi:real,kxsq:real,kysq:real,kzsq:real,
             attx:real,atty:real,attz:real,filt:real,xlen:real,
             ylen:real,zlen:real,
             nx:integer,ny:integer,nzlocal:integer,nz:integer,
             nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
             scrtch:real,piperadi:real,
             pipen:real,pipe8th:real,pipex:real,pipey:real,cap3d:real,kpvt:integer,
             l2symtry:logical,l4symtry:logical)
    Sets up capacity matrix
    """
    ...
def setcap3d(*args):
    """
    setcap3d(ncndpts,quadx:real,quady:real,quadz:real,quadcap:real,kpvt:integer,
             nx:integer,ny:integer,nzlocal:integer,nz:integer,
             nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
             phi:real,work:real,kxsq:real,kysq:real,kzsq:real,attx:real,atty:real,
             attz:real,xlen:real,ylen:real,zlen:real,filt:real,
             l2symtry:logical,l4symtry:logical)
    Sets up 3-d cap matrix
    """
    ...
def capfs(*args):
    """
    capfs(iwhich,nx:integer,ny:integer,nzlocal:integer,nz:integer,
          nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
          nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
          phi:real,rho:real,xlen:real,ylen:real,zlen:real,
          kxsq:real,kysq:real,kzsq:real,attx:real,atty:real,attz:real,
          filt:real,work:real,workz:real,xmmax:real,
          pipeshpe:string,periinz:logical,l2symtry:logical,l4symtry:logical)
    3-d field solve using cap matrices
    """
    ...
def cndctr3d(*args):
    """
    cndctr3d(nx:integer,ny:integer,xmmax:real,dx:real,dy:real,
             quadradi:real,quadcent:real,ncndpts,
             quadx:real,quady:real,quadz:real,quadv:real,nzpts,nendquad,nzquad,
             qdslclen:real,pipeshpe:string,loadquad:logical)
    Finds points on quadrupole conductor surfaces
    """
    ...
def findqdnd(*args):
    """
    findqdnd(nquad:integer,quadzs:real,quadde:real,quadvx:real,quadvy:real,
             zmmin:real,zgrid:real,nz:integer,dz:real,
             numends:integer,nendmax:integer,quadend:real,quadvlt:real,
             vshift:real,quadcent:real,quadradi:real)
    Finds starts of quads that are on main grid
    """
    ...
def vcap3d(*args):
    """
    vcap3d(iwhich,rho:real,phi:real,kxsq:real,kysq:real,kzsq:real,attx:real,
           atty:real,attz:real,filt:real,xlen:real,ylen:real,zlen:real,
           nx:integer,ny:integer,nzlocal:integer,nz:integer,
           nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
           nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
           scrtch:real,xmmax:real,zmmin:real,zgrid:real,
           pipeshpe:string,periinz:logical,l2symtry:logical,l4symtry:logical)
    External routine for capacity matrix field solve
    """
    ...
def conductordelfromintercepts(*args):
    """
    conductordelfromintercepts(intercepts:ConductorInterceptType,
                               conductors:ConductorType,
                               dfill:real,fuzz:real,neumann:logical)
    """
    ...
def intercepts_or(*args):
    """
    intercepts_or(ileft:ConductorInterceptType,iright:ConductorInterceptType,
                  iresult:ConductorInterceptType)
    """
    ...
def intercepts_and(*args):
    """
    intercepts_and(ileft:ConductorInterceptType,iright:ConductorInterceptType,
                   iresult:ConductorInterceptType)
    """
    ...
def intercepts_not(*args):
    """
    intercepts_not(ileft:ConductorInterceptType,
                   iresult:ConductorInterceptType)
    """
    ...
def zplaneconductorfnew(*args):
    """
    zplaneconductorfnew(z0:real,zsign:real,xcent:real,ycent:real,zcent:real,
                        intercepts:ConductorInterceptType,fuzz:real)
    """
    ...
def planeconductorfnew(*args):
    """
    planeconductorfnew(z0:real,zsign:real,theta:real,phi:real,
                       xcent:real,ycent:real,zcent:real,
                       intercepts:ConductorInterceptType,fuzz:real)
    """
    ...
def zcylinderconductorfnew(*args):
    """
    zcylinderconductorfnew(rad:real,length:real,xcent:real,ycent:real,zcent:real,
                           intercepts:ConductorInterceptType,fuzz:real)
    """
    ...
def zroundedcylinderconductorfnew(*args):
    """
    zroundedcylinderconductorfnew(rad:real,length:real,rad2:real,
                                  xcent:real,ycent:real,zcent:real,
                           intercepts:ConductorInterceptType,fuzz:real)
    """
    ...
def zcylinderoutconductorfnew(*args):
    """
    zcylinderoutconductorfnew(rad:real,length:real,xcent:real,ycent:real,zcent:real,
                           intercepts:ConductorInterceptType,fuzz:real)
    """
    ...
def zroundedcylinderoutconductorfnew(*args):
    """
    zroundedcylinderoutconductorfnew(rad:real,length:real,rad2:real,
                                     xcent:real,ycent:real,zcent:real,
                           intercepts:ConductorInterceptType,fuzz:real)
    """
    ...
def boxconductorfnew(*args):
    """
    boxconductorfnew(xsize:real,ysize:real,zsize:real,
                     xcent:real,ycent:real,zcent:real,
                     intercepts:ConductorInterceptType,fuzz:real)
    """
    ...
def sphereconductorfnew(*args):
    """
    sphereconductorfnew(rad:real,xcent:real,ycent:real,zcent:real,
                        intercepts:ConductorInterceptType,fuzz:real)
    """
    ...
def cylinderconductorfnew(*args):
    """
    cylinderconductorfnew(rad:real,length:real,theta:real,phi:real,
                          xcent:real,ycent:real,zcent:real,
                          intercepts:ConductorInterceptType,fuzz:real)
    """
    ...
def coneconductorfnew(*args):
    """
    coneconductorfnew(r_zmin:real,r_zmax:real,length:real,theta:real,phi:real,
                          xcent:real,ycent:real,zcent:real,
                          intercepts:ConductorInterceptType,fuzz:real)
    """
    ...
def zsrfrvconductorfnew(*args):
    """
    zsrfrvconductorfnew(nn:integer,rsrf(nn):real,zsrf(nn):real,
                        rad(nn-1):real,rc(nn-1):real,zc(nn-1):real,
                        xcent:real,ycent:real,zcent:real,
                        intercepts:ConductorInterceptType,fuzz:real)
    """
    ...
def trianglesconductorfnew(*args):
    """
    trianglesconductorfnew(ntriangles:integer,triangles(3,3,ntriangles):real,
                           xcent:real,ycent:real,zcent:real,
                           intercepts:ConductorInterceptType,fuzz:real)
    """
    ...
def trianglesconductord(*args):
    """
    trianglesconductord(ntriangles:integer,triangles(3,3,ntriangles):real,
                        xcent:real,ycent:real,zcent:real,
                        n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def trianglesintercept(*args):
    """
    trianglesintercept(ntriangles:integer,triangles(3,3,ntriangles):real,
                       xcent:real,ycent:real,zcent:real,
                       n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
                       xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def zsrfrvintercept(*args):
    """
    zsrfrvintercept(nn:integer,rsrf(nn):real,zsrf(nn):real,
                    rad(nn-1):real,rc(nn-1):real,zc(nn-1):real,
                    xcent:real,ycent:real,zcent:real,
                    n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
                    xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def solvequartic(*args):
    """solvequartic(a0:real,a1:real,a2:real,a3:real,x1:complex,x2:complex,x3:complex,x4:complex)"""
    ...
def setconductorparity(*args):
    """
    setconductorparity(nn:integer,ix:integer,iy:integer,iz:integer,
                       dels:real,parity:integer,fuzz0:real,fuzz1:real,fuzzsign:integer,
                       dfill:real)
    """
    ...
def zplaneconductorf(*args):
    """
    zplaneconductorf(z0:real,zsign:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def zplaneconductord(*args):
    """
    zplaneconductord(z0:real,zsign:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def zplaneintercept(*args):
    """
    zplaneintercept(z0:real,zsign:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def planeconductorf(*args):
    """
    planeconductorf(z0:real,zsign:real,theta:real,phi:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def planeconductord(*args):
    """
    planeconductord(z0:real,zsign:real,theta:real,phi:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def planeintercept(*args):
    """
    planeintercept(z0:real,zsign:real,theta:real,phi:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def boxconductorf(*args):
    """
    boxconductorf(xsize:real,ysize:real,zsize:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def boxconductord(*args):
    """
    boxconductord(xsize:real,ysize:real,zsize:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def boxintercept(*args):
    """
    boxintercept(xsize:real,ysize:real,zsize:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def cylinderconductorf(*args):
    """
    cylinderconductorf(rad:real,length:real,theta:real,phi:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def cylinderconductord(*args):
    """
    cylinderconductord(rad:real,length:real,theta:real,phi:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def cylinderintercept(*args):
    """
    cylinderintercept(rad:real,length:real,theta:real,phi:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def cylindersconductorf(*args):
    """
    cylindersconductorf(ncylinders:integer,rad:real,length:real,theta:real,phi:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def cylindersconductord(*args):
    """
    cylindersconductord(ncylinders:integer,rad:real,length:real,theta:real,phi:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def cylindersintercept(*args):
    """
    cylindersintercept(ncylinders:integer,rad:real,length:real,theta:real,phi:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def zcylinderconductorf(*args):
    """
    zcylinderconductorf(rad:real,length:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def zcylinderconductord(*args):
    """
    zcylinderconductord(rad:real,length:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def zcylinderintercept(*args):
    """
    zcylinderintercept(rad:real,length:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def zroundedcylinderconductorf(*args):
    """
    zroundedcylinderconductorf(rad:real,length:real,rad2:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def zroundedcylinderconductord(*args):
    """
    zroundedcylinderconductord(rad:real,length:real,rad2:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def zroundedcylinderintercept(*args):
    """
    zroundedcylinderintercept(rad:real,length:real,rad2:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def zcylinderoutconductorf(*args):
    """
    zcylinderoutconductorf(rad:real,length:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def zcylinderoutconductord(*args):
    """
    zcylinderoutconductord(rad:real,length:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def zcylinderoutintercept(*args):
    """
    zcylinderoutintercept(rad:real,length:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def zroundedcylinderoutconductorf(*args):
    """
    zroundedcylinderoutconductorf(rad:real,length:real,rad2:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def zroundedcylinderoutconductord(*args):
    """
    zroundedcylinderoutconductord(rad:real,length:real,rad2:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def zroundedcylinderoutintercept(*args):
    """
    zroundedcylinderoutintercept(rad:real,length:real,rad2:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def sphereconductorf(*args):
    """
    sphereconductorf(rad:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def sphereconductord(*args):
    """
    sphereconductord(rad:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def sphereintercept(*args):
    """
    sphereintercept(rad:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def coneconductorf(*args):
    """
    coneconductorf(r_zmin:real,r_zmax:real,length:real,theta:real,phi:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def coneconductord(*args):
    """
    coneconductord(r_zmin:real,r_zmax:real,length:real,theta:real,phi:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def coneintercept(*args):
    """
    coneintercept(r_zmin:real,r_zmax:real,length:real,theta:real,phi:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def conesconductorf(*args):
    """
    conesconductorf(ncones:integer,r_zmin:real,r_zmax:real,length:real,
            theta:real,phi:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def conesconductord(*args):
    """
    conesconductord(ncones:integer,r_zmin:real,r_zmax:real,length:real,
            theta:real,phi:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def conesintercept(*args):
    """
    conesintercept(ncones:integer,r_zmin:real,r_zmax:real,length:real,
            theta:real,phi:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def annulusconductorf(*args):
    """
    annulusconductorf(rmin:real,rmax:real,length:real,theta:real,phi:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def annulusconductord(*args):
    """
    annulusconductord(rmin:real,rmax:real,length:real,theta:real,phi:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def annulusintercept(*args):
    """
    annulusintercept(rmin:real,rmax:real,length:real,theta:real,phi:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def ztorusconductorf(*args):
    """
    ztorusconductorf(r1:real,r2:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def ztorusconductord(*args):
    """
    ztorusconductord(r1:real,r2:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def ztorusintercept(*args):
    """
    ztorusintercept(r1:real,r2:real,xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def zgridconductorf(*args):
    """
    zgridconductorf(xcellsize:real,ycellsize:real,length:real,thickness:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def zgridconductord(*args):
    """
    zgridconductord(xcellsize:real,ycellsize:real,length:real,thickness:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def zgridintercept(*args):
    """
    zgridintercept(xcellsize:real,ycellsize:real,length:real,thickness:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def beamletplateconductorf(*args):
    """
    beamletplateconductorf(za:real,zb:real,z0:real,thickness:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def beamletplateconductord(*args):
    """
    beamletplateconductord(za:real,zb:real,z0:real,thickness:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def beamletplateintercept(*args):
    """
    beamletplateintercept(za:real,zb:real,z0:real,thickness:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def zsrfrvconductord(*args):
    """
    zsrfrvconductord(nn:integer,rsrf(nn):real,zsrf(nn):real,
            rad(nn-1):real,rc(nn-1):real,zc(nn-1):real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def zsrfrvoutconductorf(*args):
    """
    zsrfrvoutconductorf(lrofzfunc:logical,zmin:real,zmax:real,rmax:real,griddz:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def zsrfrvoutconductord(*args):
    """
    zsrfrvoutconductord(lrofzfunc:logical,zmin:real,zmax:real,rmax:real,griddz:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def zsrfrvoutintercept(*args):
    """
    zsrfrvoutintercept(lrofzfunc:logical,zmin:real,zmax:real,rmax:real,griddz:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def zsrfrvinconductorf(*args):
    """
    zsrfrvinconductorf(lrofzfunc:logical,zmin:real,zmax:real,rmin:real,griddz:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def zsrfrvinconductord(*args):
    """
    zsrfrvinconductord(lrofzfunc:logical,zmin:real,zmax:real,rmin:real,griddz:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def zsrfrvinintercept(*args):
    """
    zsrfrvinintercept(lrofzfunc:logical,zmin:real,zmax:real,rmin:real,griddz:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def zsrfrvinoutconductorf(*args):
    """
    zsrfrvinoutconductorf(lrminofz:logical,lrmaxofz:logical,zmin:real,zmax:real,
            griddz:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,delmx(n):real,delpx(n):real,
            delmy(n):real,delpy(n):real,delmz(n):real,delpz(n):real,
            fuzz:real)
    """
    ...
def zsrfrvinoutconductord(*args):
    """
    zsrfrvinoutconductord(lrminofz:logical,lrmaxofz:logical,zmin:real,zmax:real,
            griddz:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,distance(n):real)
    """
    ...
def zsrfrvinoutintercept(*args):
    """
    zsrfrvinoutintercept(lrminofz:logical,lrmaxofz:logical,zmin:real,zmax:real,
            griddz:real,
            xcent:real,ycent:real,zcent:real,
            n:integer,x(n):real,y(n):real,z(n):real,vx:real,vy:real,vz:real,
            xi:real,yi:real,zi:real,itheta:real,iphi:real)
    """
    ...
def srfrv_f(*args):
    """
    srfrv_f(zz:real,lrofzfunc:logical,icase:integer,izflag:integer)
    Function used to calculate r of z given some input.
    """
    ...
def getconductorfacets(*args):
    """
    getconductorfacets(nc:integer,icnd:integer,dels:real,
                       gridn:integer,griddd:real,gridmin:real)
    """
    ...
def getconductorsnewfacet(*args):
    """
    getconductorsnewfacet(ix:integer,iy:integer,iz:integer,oo:integer,
                          parity:integer,gridn:integer,iii:integer,nc:integer,
                          dels:real,gridmin:real,griddd:real,pp:real,npp:integer)
    """
    ...
def conductorsmoothshading(): ...

class f3derror(Exception): ...

def ConductorInteriorType() -> _Forthon_ConductorInteriorType:
    """Creates a new instance of fortran derived type ConductorInteriorType"""
    ...
@type_check_only
class _Forthon_ConductorInteriorType(ForthonObject):
    """
    Forthon derived type of instances made by the `ConductorInteriorType()` constructor.
    This class is for type checking only.
    """
    nmax: int
    """Maximum number of points in conductor"""
    n: int
    """Number of points within conductors"""
    @property
    def indx(self) -> NDArray[int64]: ...
    @indx.setter
    def indx(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Coordinates of points in conductor"""
        ...
    @property
    def volt(self) -> NDArray[float64]: ...
    @volt.setter
    def volt(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Voltage of points in conductor"""
        ...
    @property
    def numb(self) -> NDArray[int64]: ...
    @numb.setter
    def numb(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of the conductor the points are in"""
        ...
    @property
    def ilevel(self) -> NDArray[int64]: ...
    @ilevel.setter
    def ilevel(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Coarseness level at which the point is on grid"""
        ...
    @property
    def istart(self) -> NDArray[int64]: ...
    @istart.setter
    def istart(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Start of the conductor points for each MG level"""
        ...

def ConductorSubGridType() -> _Forthon_ConductorSubGridType:
    """Creates a new instance of fortran derived type ConductorSubGridType"""
    ...
@type_check_only
class _Forthon_ConductorSubGridType(ForthonObject):
    """
    Forthon derived type of instances made by the `ConductorSubGridType()` constructor.
    This class is for type checking only.
    """
    nmax: int
    """Maximum number of points for sub-grid boundaries"""
    n: int
    """Number of points for sub-grid boundaries"""
    @property
    def prevphi(self) -> NDArray[float64]: ...
    @prevphi.setter
    def prevphi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Saves phi for sub-grid boundaries"""
        ...
    @property
    def indx(self) -> NDArray[int64]: ...
    @indx.setter
    def indx(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Location of points for sub-grid boundaries"""
        ...
    @property
    def dels(self) -> NDArray[float64]: ...
    @dels.setter
    def dels(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Distances to the surface - stored in the order
        mx, px, my, py, mz, pz
        """
        ...
    @property
    def volt(self) -> NDArray[float64]: ...
    @volt.setter
    def volt(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Voltage of points for sub-grid boundaries"""
        ...
    @property
    def numb(self) -> NDArray[int64]: ...
    @numb.setter
    def numb(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """ID of the conductor the points are in"""
        ...
    @property
    def efield0(self) -> NDArray[float64]: ...
    @efield0.setter
    def efield0(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """E-field at the point"""
        ...
    @property
    def efieldd(self) -> NDArray[float64]: ...
    @efieldd.setter
    def efieldd(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """E-field along each of the six axis directions"""
        ...
    @property
    def ilevel(self) -> NDArray[int64]: ...
    @ilevel.setter
    def ilevel(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Coarseness level at which the point is on grid"""
        ...
    @property
    def istart(self) -> NDArray[int64]: ...
    @istart.setter
    def istart(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Start of the conductor data for each MG level"""
        ...

def MGCoefficients() -> _Forthon_MGCoefficients:
    """Creates a new instance of fortran derived type MGCoefficients"""
    ...
@type_check_only
class _Forthon_MGCoefficients(ForthonObject):
    """
    Forthon derived type of instances made by the `MGCoefficients()` constructor.
    This class is for type checking only.
    """
    nx: int
    ny: int
    nz: int
    coarser: _Forthon_MGCoefficients
    finer: _Forthon_MGCoefficients
    @property
    def data(self) -> NDArray[float64]: ...
    @data.setter
    def data(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore

def ConductorType() -> _Forthon_ConductorType:
    """Creates a new instance of fortran derived type ConductorType"""
    ...
@type_check_only
class _Forthon_ConductorType(ForthonObject):
    """
    Forthon derived type of instances made by the `ConductorType()` constructor.
    This class is for type checking only.
    """
    interior: _Forthon_ConductorInteriorType
    """Interior of the conductors"""
    evensubgrid: _Forthon_ConductorSubGridType
    """Even subgrid data for conductors"""
    oddsubgrid: _Forthon_ConductorSubGridType
    """Odd subgrid data for conductors"""
    levels: int
    """Number of coarsening levels"""
    fuzzsign: int
    """
    When -1, subgrid points with distances == 1 are
    skipped, when +1 not skipped.
    """
    lcorrectede: int
    """
    When true, the E field near conductors is
    calculated using a reduced finite
    difference. This only works when using the
    MultiGrid3D field solver that is created and
    registered in python. It will not work with
    fstype=7 or any of the FFT solvers.
    """
    nxct: int
    nyct: int
    nzct: int
    coeffs: _Forthon_MGCoefficients
    """
    Precalculated coefficients, used when
    lprecalccoeffs is true.
    """
    @property
    def levelix(self) -> NDArray[int64]: ...
    @levelix.setter
    def levelix(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """List of ix for the levels of coarsening"""
        ...
    @property
    def leveliy(self) -> NDArray[int64]: ...
    @leveliy.setter
    def leveliy(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """List of iy for the levels of coarsening"""
        ...
    @property
    def leveliz(self) -> NDArray[int64]: ...
    @leveliz.setter
    def leveliz(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """List of iz for the levels of coarsening"""
        ...
    @property
    def levelnx(self) -> NDArray[int64]: ...
    @levelnx.setter
    def levelnx(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """List of nx for the levels of coarsening"""
        ...
    @property
    def levelny(self) -> NDArray[int64]: ...
    @levelny.setter
    def levelny(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """List of ny for the levels of coarsening"""
        ...
    @property
    def levelnz(self) -> NDArray[int64]: ...
    @levelnz.setter
    def levelnz(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """List of nz for the levels of coarsening"""
        ...
    @property
    def levellx(self) -> NDArray[float64]: ...
    @levellx.setter
    def levellx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """List of coarsening factors in x"""
        ...
    @property
    def levelly(self) -> NDArray[float64]: ...
    @levelly.setter
    def levelly(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """List of coarsening factors in y"""
        ...
    @property
    def levellz(self) -> NDArray[float64]: ...
    @levellz.setter
    def levellz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """List of coarsening factors in z"""
        ...
    @property
    def icgrid(self) -> NDArray[int64]: ...
    @icgrid.setter
    def icgrid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Used to determine which conductor
        point is at each grid point when lcorrectede is on.
        """
        ...

def BFieldGridType() -> _Forthon_BFieldGridType:
    """Creates a new instance of fortran derived type BFieldGridType"""
    ...
@type_check_only
class _Forthon_BFieldGridType(ForthonObject):
    """
    Forthon derived type of instances made by the `BFieldGridType()` constructor.
    This class is for type checking only.
    """
    nx: int
    """Number of grid cells in x in B grid"""
    ny: int
    """Number of grid cells in y in B grid"""
    nz: int
    """Number of grid cells in z in B grid"""
    nxlocal: int
    """Number of grid cells in x in B grid"""
    nylocal: int
    """Number of grid cells in y in B grid"""
    nzlocal: int
    """Number of grid cells in z in B grid"""
    nxguarda: int
    """Number of guard cells in x for the potential"""
    nyguarda: int
    """Number of guard cells in y for the potential"""
    nzguarda: int
    """Number of guard cells in z for the potential"""
    nxguardj: int
    """Number of guard cells in x for the current density"""
    nyguardj: int
    """Number of guard cells in y for the current density"""
    nzguardj: int
    """Number of guard cells in z for the current density"""
    nxguardb: int
    """Number of guard cells in x for the B field"""
    nyguardb: int
    """Number of guard cells in y for the B field"""
    nzguardb: int
    """Number of guard cells in z for the B field"""
    dx: float
    """x grid cell size in B grid"""
    dy: float
    """y grid cell size in B grid"""
    dz: float
    """z grid cell size in B grid"""
    xmmin: float
    """X lower limit of mesh"""
    xmmax: float
    """X upper limit of mesh"""
    ymmin: float
    """Y lower limit of mesh"""
    ymmax: float
    """Y upper limit of mesh"""
    zmmin: float
    """Z lower limit of mesh"""
    zmmax: float
    """Z upper limit of mesh"""
    xmminlocal: float
    """Local value of xmmin"""
    xmmaxlocal: float
    """Local value of xmmax"""
    ymminlocal: float
    """Local value of ymmin"""
    ymmaxlocal: float
    """Local value of ymmax"""
    zmminlocal: float
    """Local value of zmmin"""
    zmmaxlocal: float
    """Local value of zmmax"""
    lcndbndy: int
    """Turns on sub-grid boundaries"""
    icndbndy: int
    """
    Type of interpolant to use for sub-grid boundaries
    1 egun style
    2 EBC style (non-centered finite-difference)
    """
    laddconductor: int
    """
    When true, the python function
    calladdconductor is called at the beginning of the
    field solve.
    """
    lcylindrical: int
    """
    When true, signifies that cylindrical
    coordinates are being used, which means
    that 0 is r, 1 is theta, and 2 is z.
    """
    lusevectorpotential: int
    """
    When true, the vector potential A is
    solver for, solving del^2 A = -mu0 J.
    Otherwise solve del^2 B = -mu0 curl J.
    """
    lanalyticbtheta: int
    """
    When true, Btheta is calculated from Jz
    using Btheta = mu0*Iz(r)/(2*pi*r) where
    Iz(r) is the total current inside the
    radius r.
    Warning: this option seems to give
    unstable results.
    """
    nxold: int
    """Number of grid cells in x in B grid"""
    nyold: int
    """Number of grid cells in y in B grid"""
    nzold: int
    """Number of grid cells in z in B grid"""
    nsjtmp: int
    nsndtsj: int
    conductors: _Forthon_ConductorType
    """Default data structure for conductor data"""
    @property
    def mgparam(self) -> NDArray[float64]: ...
    @mgparam.setter
    def mgparam(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Acceleration parameter for multigrid solver"""
        ...
    @property
    def mgmaxiters(self) -> NDArray[int64]: ...
    @mgmaxiters.setter
    def mgmaxiters(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Maximum number of multigrid iterations"""
        ...
    @property
    def mgmaxlevels(self) -> NDArray[int64]: ...
    @mgmaxlevels.setter
    def mgmaxlevels(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Minimum grid size in x-y to coarsen to"""
        ...
    @property
    def mgiters(self) -> NDArray[int64]: ...
    @mgiters.setter
    def mgiters(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Actual number of multigrid iterations"""
        ...
    @property
    def mgtol(self) -> NDArray[float64]: ...
    @mgtol.setter
    def mgtol(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Absolute tolerance in change in last iteration"""
        ...
    @property
    def mgerror(self) -> NDArray[float64]: ...
    @mgerror.setter
    def mgerror(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Maximum error after convergence"""
        ...
    @property
    def mgform(self) -> NDArray[int64]: ...
    @mgform.setter
    def mgform(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        When 1, MG operates on phi (and rho),
        when 2, MG operates on error (and residual)
        """
        ...
    @property
    def mgverbose(self) -> NDArray[int64]: ...
    @mgverbose.setter
    def mgverbose(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Level of verbosity of bfield MG solver"""
        ...
    @property
    def downpasses(self) -> NDArray[int64]: ...
    @downpasses.setter
    def downpasses(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of downpasses"""
        ...
    @property
    def uppasses(self) -> NDArray[int64]: ...
    @uppasses.setter
    def uppasses(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of uppasses"""
        ...
    @property
    def bounds(self) -> NDArray[int64]: ...
    @bounds.setter
    def bounds(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Boundary conditions on grid surfaces"""
        ...
    @property
    def j(self) -> NDArray[float64]: ...
    @j.setter
    def j(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Current density"""
        ...
    @property
    def b(self) -> NDArray[float64]: ...
    @b.setter
    def b(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """B field, calculated from B = del cross A"""
        ...
    @property
    def a(self) -> NDArray[float64]: ...
    @a.setter
    def a(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Magnetic vector potential"""
        ...
    @property
    def aold(self) -> NDArray[float64]: ...
    @aold.setter
    def aold(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Magnetic vector potential, calculated from del sq A = J"""
        ...
    @property
    def attx(self) -> NDArray[float64]: ...
    @attx.setter
    def attx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Attenuation factor as fcn. of kx"""
        ...
    @property
    def atty(self) -> NDArray[float64]: ...
    @atty.setter
    def atty(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Attenuation factor as fcn. of ky"""
        ...
    @property
    def attz(self) -> NDArray[float64]: ...
    @attz.setter
    def attz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Attenuation factor as fcn. of kz"""
        ...
    @property
    def kxsq(self) -> NDArray[float64]: ...
    @kxsq.setter
    def kxsq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Discrete analog to kx^2/4Pi"""
        ...
    @property
    def kysq(self) -> NDArray[float64]: ...
    @kysq.setter
    def kysq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Discrete analog to ky^2/4Pi"""
        ...
    @property
    def kzsq(self) -> NDArray[float64]: ...
    @kzsq.setter
    def kzsq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Discrete analog to kz^2/4Pi"""
        ...
    @property
    def rstar(self) -> NDArray[float64]: ...
    @rstar.setter
    def rstar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Radius of curv of reference orbit"""
        ...
    @property
    def scrtch(self) -> NDArray[float64]: ...
    @scrtch.setter
    def scrtch(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Scratch for fieldsolve"""
        ...
    @property
    def xywork(self) -> NDArray[float64]: ...
    @xywork.setter
    def xywork(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Work space for transverse FFTs"""
        ...
    @property
    def zwork(self) -> NDArray[float64]: ...
    @zwork.setter
    def zwork(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Work space used to optimize vsftz"""
        ...
    @property
    def jsjtmp(self) -> NDArray[int64]: ...
    @jsjtmp.setter
    def jsjtmp(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def jtmp(self) -> NDArray[float64]: ...
    @jtmp.setter
    def jtmp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temporary copy of the current density from the particles."""
        ...

def ConductorInterceptType() -> _Forthon_ConductorInterceptType:
    """Creates a new instance of fortran derived type ConductorInterceptType"""
    ...
@type_check_only
class _Forthon_ConductorInterceptType(ForthonObject):
    """
    Forthon derived type of instances made by the `ConductorInterceptType()` constructor.
    This class is for type checking only.
    """
    mglevel: int
    xmmin: float
    ymmin: float
    zmmin: float
    dx: float
    dy: float
    dz: float
    nx: int
    ny: int
    nz: int
    ix: int
    iy: int
    iz: int
    nxicpt: int
    nyicpt: int
    nzicpt: int
    @property
    def xintercepts(self) -> NDArray[float64]: ...
    @xintercepts.setter
    def xintercepts(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def yintercepts(self) -> NDArray[float64]: ...
    @yintercepts.setter
    def yintercepts(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def zintercepts(self) -> NDArray[float64]: ...
    @zintercepts.setter
    def zintercepts(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def xvoltages(self) -> NDArray[float64]: ...
    @xvoltages.setter
    def xvoltages(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def yvoltages(self) -> NDArray[float64]: ...
    @yvoltages.setter
    def yvoltages(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def zvoltages(self) -> NDArray[float64]: ...
    @zvoltages.setter
    def zvoltages(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def xcondids(self) -> NDArray[int64]: ...
    @xcondids.setter
    def xcondids(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def ycondids(self) -> NDArray[int64]: ...
    @ycondids.setter
    def ycondids(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def zcondids(self) -> NDArray[int64]: ...
    @zcondids.setter
    def zcondids(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore

@type_check_only
class _Forthon_f3d(ForthonObject):
    """
    Forthon type of the singleton object `f3d`.
    This class is for type checking only.
    """
    lx: float
    """System length in x (arbitrary units)"""
    ly: float
    """System length in y (arbitrary units)"""
    lz: float
    """System length in z (arbitrary units)"""
    ibc: int
    """Boundary conditions-future use"""
    nx: int
    """Mesh points are 0,...,nx"""
    ny: int
    """Mesh points are 0,...,ny"""
    nz: int
    """Mesh points are 0,...,nz"""
    phi_trnspsnx: int
    phi_trnspsny: int
    phi_trnspsnz: int
    phi_trnspsnxguardphi: int
    phi_trnspsnyguardphi: int
    phi_trnspsnzguardphi: int
    nc3dmax: int
    """Maximum number of points in conductors"""
    nc3d: int
    """Number of points within conductors"""
    nc3dz: int
    """Number of z grid points (generally = w3d.nz)"""
    nc3dz2: int
    """
    Number of matrices minus 1 (for capacity
    matrices in kz space)
    For serial, nc3dz2 = nz/2 (takes advantage
    of equality of matrices for slices iz and nz-iz).
    For parallel, nc3dz2 = nz-1.
    """
    piperadi: float
    """Radius of pipe"""
    pipenz: int
    """Length of pipe grid"""
    pipenz2: int
    """Length of pipe grid (see comments on nc3dz2)"""
    pipen: int
    """Number of points on conductor in each kz slice"""
    pipe8th: int
    """Number of points in each eighth plus one"""
    qdslclen: float
    """length of quad z slice"""
    quadcent: float
    """distance of quad centers from pipe center"""
    quadradi: float
    """radius of quad conductors"""
    loadquad: int
    """should quad points be loaded?"""
    nzquad: int
    """number of z slices in conductor"""
    nzpts: int
    """number of points per z slice in conductor"""
    nendquad: int
    """number of points in ends of conductor"""
    ncndpts: int
    """number of points in one conductor"""
    numends: int
    """number of starts of quads in grid"""
    nendmax: int
    """max number of starts of quads in grid"""
    conductors: _Forthon_ConductorType
    """Default data structure for conductor data"""
    lcndbndy: int
    """Turns on sub-grid boundaries"""
    icndbndy: int
    """
    Type of interpolant to use for sub-grid boundaries
    1 egun style
    2 EBC style (non-centered finite-difference)
    """
    lcorrectede: int
    """
    When true, the E field near conductors is
    calculated using a reduced finite
    difference. This only works when using the
    MultiGrid3D field solver that is created and
    registered in python. It will not work with
    fstype=7 or any of the FFT solvers.
    """
    laddconductor: int
    """
    When true, the python function
    calladdconductor is called at the beginning of the
    field solve.
    """
    lprecalccoeffs: int
    """
    When true, the finite difference coefficients
    are precalculated and saved on a mesh. This
    is faster but uses more memory.
    """
    mglevels: int
    """Number of coarsening levels"""
    lprintmgphimaxchange: int
    """
    When true, prints the maximum change in phi
    at each level of the multigrid field solver.
    """
    lprintmgarraysumdiagnostic: int
    gridmode: int
    """
    Mode of grid motion. In most cases this will be
    autoset. Use with care.
    if 0, then grid is assumed to be moving, and the
    conductor information is regenerated every time step.
    This is an expensive operation and should be turned
    off is not needed.
    if 1, then grid is assumed not to move. The
    conductor information is only generated once.
    """
    mgparam: float
    """
    Acceleration parameter for multigrid fieldsolver.
    This can be automatically set by calling
    find_mgparam(). It must be greater than zero and
    less than two.
    """
    mgmaxiters: int
    """Maximum number of V-cycle iterations"""
    mgmaxlevels: int
    """Maximum numer of levels of coarsening"""
    mgiters: int
    """Actual number of iterations"""
    mgtol: float
    """
    Absolute tolerance in change in last iteration
    Note that this has units of volts.
    """
    mgerror: float
    """Maximum error after convergence"""
    mgform: int
    """
    Do not use - not fully supported
    When 1, MG operates on phi (and rho),
    when 2, MG operates on error (and residual)
    """
    downpasses: int
    """Number of downpasses, autoset by find_mgparam()"""
    uppasses: int
    """Number of uppasses, autoset by find_mgparam()"""
    mgverbose: int
    """Level of verbosity of multigrid solver"""
    mgntverbose: int
    """
    Time step period when convergence information
    is printed
    """
    mgscaleserial: float
    """Do not use - still being tested"""
    mggrid_overlap: int
    """
    When 1, extra overlap is taken advantage of to
    reduce the amount of parallel communication
    Do not use, except for special purposes.
    """
    mgcoarsening: int
    """
    Amount of coarsening to do for each multigrid level
    Not fully supported. 2 is almost always the best
    value anyway.
    """
    mgusempistate: int
    bfield: _Forthon_BFieldGridType
    bfieldp: _Forthon_BFieldGridType
    ljfinalized: int
    """
    Flags whether the boundary conditions and other processing
    of bfield.j has been done, so that its ready to be used in a
    field solve. Anytime bfieldp.j is changed, this flag is set
    to false. Just before a field solve, the flag is checked,
    and if needed, the appropriate operations done.
    """
    srfrv_pernz: int
    """Number of points per nz for tablized data"""
    srfrv_z: float
    """Value of z passed to srfrv_f"""
    srfrv_r: float
    """Value of r returned by srfrv_f"""
    lsrlinr: int
    """Use piecewise-linear curve"""
    npnts_sr: int
    """Number points in piecewise-linear curve"""
    lsrminlinr: int
    """Use piecewise-linear curve for rmin"""
    npnts_srmin: int
    """Number points in piecewise-linear curve"""
    lsrmaxlinr: int
    """Use piecewise-linear curve for rmax"""
    npnts_srmax: int
    """Number points in piecewise-linear curve"""
    lsrfindrextremum: int
    """
    When true, an extra search is
    done to find an r extremum that lies between grid points. Set this to true
    if there are structures taller than dr but shorter than dz.
    """
    nxlan: int
    nylan: int
    nzlan: int
    nzlocallan: int
    nxtranlan: int
    nytranlan: int
    nztranlan: int
    maxtriangles: int
    ntriangles: int
    maxpoints: int
    npoints: int
    lf3dtimesubs: int
    timemultigrid3dsolve: float
    timefullmultigrid3dsolve: float
    timemultigrid2dsolve: float
    timemultigrid2dslicesolve: float
    timemultigridrzsolve: float
    timegathersourcefromchild: float
    timegatherpotentialfromparents: float
    timegatherafromparents: float
    timegatherjfromchild: float
    timecheckconductors: float
    timevcycle: float
    timerestrict2d: float
    timerestrict3d: float
    timeexpand2d: float
    timeexpand3d: float
    timesorpass3d: float
    timesorhalfpass3d: float
    timesorhalfpass3d1: float
    timesorhalfpass3d2: float
    timesorhalfpass3d3: float
    timesorhalfpass3d4: float
    timesorhalfpass3d5: float
    timemgsor_loop_bend: float
    timecond_potmg: float
    timecond_potmgres: float
    timecond_zerorhointerior: float
    timecond_sumrhointerior: float
    timesubcond_sumrhointerior: float
    timecondbndymg: float
    timecondbndymgint: float
    timecondbndyres: float
    timeresidual: float
    timeexchange_phi: float
    timetranspose: float
    timetransposei: float
    timelantzsolver: float
    timegeneraltridiag: float
    timeparalleltridiag: float
    timeparallelgatherall: float
    timemgdividenz: float
    timemggetexchangepes: float
    timegetmessagedata: float
    timemgexchange_phi: float
    timemgexchange_phi_periodic: float
    timemgexchange_res: float
    timemgexchange_phiupdate: float
    timeprintarray3d: float
    timepera3d: float
    timeperj3d: float
    timesetb3d: float
    timefetchafrompositions3d: float
    timegetbfroma3d: float
    timesetj3d: float
    timeloadj3d: float
    timefetchb3dfrompositions: float
    timebfieldsol3d: float
    timebvp3d: float
    timegetbforparticles3d: float
    timegetaforfields3d: float
    timegetbfieldsongrid3d: float
    timegetcoefficientsimplicites3d: float
    timegetcoefficientssubgridimplicites3d: float
    timemgsolveimplicites3d: float
    timevcycleimplicites3d: float
    timerelaximplicites3d: float
    timeresidualimplicites3d: float
    timeaverageperiodicphi3d: float
    timeapplyboundaryconditions3d: float
    timeapplyparallelboundaryconditions3d: float
    ncalculate: int
    @property
    def filt(self) -> NDArray[float64]: ...
    @filt.setter
    def filt(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Spatial filtering coefficients"""
        ...
    @property
    def a(self) -> NDArray[float64]: ...
    @a.setter
    def a(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """2d charge density, potential array"""
        ...
    @property
    def b(self) -> NDArray[float64]: ...
    @b.setter
    def b(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Charge density, potential array"""
        ...
    @property
    def bsav(self) -> NDArray[float64]: ...
    @bsav.setter
    def bsav(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """'Save' array for b"""
        ...
    @property
    def attx(self) -> NDArray[float64]: ...
    @attx.setter
    def attx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Attenuation factor as fcn. of kx"""
        ...
    @property
    def atty(self) -> NDArray[float64]: ...
    @atty.setter
    def atty(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Attenuation factor as fcn. of ky"""
        ...
    @property
    def attz(self) -> NDArray[float64]: ...
    @attz.setter
    def attz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Attenuation factor as fcn. of kz"""
        ...
    @property
    def kxsq(self) -> NDArray[float64]: ...
    @kxsq.setter
    def kxsq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Discrete analog to kx^2/4Pi"""
        ...
    @property
    def kysq(self) -> NDArray[float64]: ...
    @kysq.setter
    def kysq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Discrete analog to ky^2/4Pi"""
        ...
    @property
    def kzsq(self) -> NDArray[float64]: ...
    @kzsq.setter
    def kzsq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Discrete analog to kz^2/4Pi"""
        ...
    @property
    def work(self) -> NDArray[float64]: ...
    @work.setter
    def work(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Workspace for sine transforms"""
        ...
    @property
    def work2d(self) -> NDArray[float64]: ...
    @work2d.setter
    def work2d(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Workspace for 2d fieldsolver
        Note: should be ((nx+2)*(ny+2)-7), but MAC produces bad code !
        """
        ...
    @property
    def zwork(self) -> NDArray[float64]: ...
    @zwork.setter
    def zwork(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Workspace to optimize vpftz"""
        ...
    @property
    def phi_trnsps(self) -> NDArray[float64]: ...
    @phi_trnsps.setter
    def phi_trnsps(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def xcond3d(self) -> NDArray[float64]: ...
    @xcond3d.setter
    def xcond3d(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X coordinate of points in conductors"""
        ...
    @property
    def ycond3d(self) -> NDArray[float64]: ...
    @ycond3d.setter
    def ycond3d(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y coordinate of points in conductors"""
        ...
    @property
    def zcond3d(self) -> NDArray[float64]: ...
    @zcond3d.setter
    def zcond3d(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z coordinate of points in conductors"""
        ...
    @property
    def vcond3d(self) -> NDArray[float64]: ...
    @vcond3d.setter
    def vcond3d(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """voltage of points in conductors"""
        ...
    @property
    def pcond3d(self) -> NDArray[float64]: ...
    @pcond3d.setter
    def pcond3d(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        actual potential on points in conductors
        (auto set)
        """
        ...
    @property
    def qcond3d(self) -> NDArray[float64]: ...
    @qcond3d.setter
    def qcond3d(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        induced charge on points in conductors
        (auto set)
        """
        ...
    @property
    def cmat3d(self) -> NDArray[float64]: ...
    @cmat3d.setter
    def cmat3d(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Capacity matrix (auto set)"""
        ...
    @property
    def kpvt3d(self) -> NDArray[int64]: ...
    @kpvt3d.setter
    def kpvt3d(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Pivot points for matrix solve (auto set)"""
        ...
    @property
    def pipex(self) -> NDArray[float64]: ...
    @pipex.setter
    def pipex(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X coordinates of points"""
        ...
    @property
    def pipey(self) -> NDArray[float64]: ...
    @pipey.setter
    def pipey(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y coordinates of points"""
        ...
    @property
    def pipephi(self) -> NDArray[float64]: ...
    @pipephi.setter
    def pipephi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Potential at each point"""
        ...
    @property
    def pipeq(self) -> NDArray[float64]: ...
    @pipeq.setter
    def pipeq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """induced charge at each point"""
        ...
    @property
    def cap3d(self) -> NDArray[float64]: ...
    @cap3d.setter
    def cap3d(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Capacity matrix for kz slices
        Reduced in size by using eight fold symmetry of circle in square
        """
        ...
    @property
    def kpvt(self) -> NDArray[int64]: ...
    @kpvt.setter
    def kpvt(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Pivot points for matrix solve"""
        ...
    @property
    def quadx(self) -> NDArray[float64]: ...
    @quadx.setter
    def quadx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """x locations of four conductors"""
        ...
    @property
    def quady(self) -> NDArray[float64]: ...
    @quady.setter
    def quady(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """y locations of four conductors"""
        ...
    @property
    def quadz(self) -> NDArray[float64]: ...
    @quadz.setter
    def quadz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """z locations of conductors"""
        ...
    @property
    def quadv(self) -> NDArray[float64]: ...
    @quadv.setter
    def quadv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """relative sign of voltage"""
        ...
    @property
    def quadrho(self) -> NDArray[float64]: ...
    @quadrho.setter
    def quadrho(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """induced charges on conductors"""
        ...
    @property
    def quadcap(self) -> NDArray[float64]: ...
    @quadcap.setter
    def quadcap(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """capacity matrix, in form of reduced inverse"""
        ...
    @property
    def quadend(self) -> NDArray[float64]: ...
    @quadend.setter
    def quadend(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """locations of quad starts"""
        ...
    @property
    def quadvlt(self) -> NDArray[float64]: ...
    @quadvlt.setter
    def quadvlt(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """voltage of quad"""
        ...
    @property
    def vshift(self) -> NDArray[float64]: ...
    @vshift.setter
    def vshift(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """shift in focusing voltage"""
        ...
    @property
    def kkkk(self) -> NDArray[int64]: ...
    @kkkk.setter
    def kkkk(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Pivot points for matrix solve"""
        ...
    @property
    def mglevelsnx(self) -> NDArray[int64]: ...
    @mglevelsnx.setter
    def mglevelsnx(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """List of nx for the levels of coarsening"""
        ...
    @property
    def mglevelsny(self) -> NDArray[int64]: ...
    @mglevelsny.setter
    def mglevelsny(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """List of ny for the levels of coarsening"""
        ...
    @property
    def mglevelsnz(self) -> NDArray[int64]: ...
    @mglevelsnz.setter
    def mglevelsnz(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """List of nz for the levels of coarsening"""
        ...
    @property
    def mglevelsix(self) -> NDArray[int64]: ...
    @mglevelsix.setter
    def mglevelsix(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """List of ix for the levels of coarsening"""
        ...
    @property
    def mglevelsiy(self) -> NDArray[int64]: ...
    @mglevelsiy.setter
    def mglevelsiy(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """List of iy for the levels of coarsening"""
        ...
    @property
    def mglevelsiz(self) -> NDArray[int64]: ...
    @mglevelsiz.setter
    def mglevelsiz(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """List of iz for the levels of coarsening"""
        ...
    @property
    def mglevelslx(self) -> NDArray[float64]: ...
    @mglevelslx.setter
    def mglevelslx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """List of coarsening factors in x"""
        ...
    @property
    def mglevelsly(self) -> NDArray[float64]: ...
    @mglevelsly.setter
    def mglevelsly(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """List of coarsening factors in y"""
        ...
    @property
    def mglevelslz(self) -> NDArray[float64]: ...
    @mglevelslz.setter
    def mglevelslz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """List of coarsening factors in z"""
        ...
    @property
    def mglevelspart(self) -> NDArray[int64]: ...
    @mglevelspart.setter
    def mglevelspart(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        List of flags for whether full or partial
        coarsening is done: 0 is full, 1 is partial
        """
        ...
    @property
    def bounds(self) -> NDArray[int64]: ...
    @bounds.setter
    def bounds(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Type of boundaries at edge of mesh, in order of
        lower, upper for x, y, z. This is generally
        autoset, but can be changed for special purposes.
        """
        ...
    @property
    def mggoodnumbers(self) -> NDArray[int64]: ...
    @mggoodnumbers.setter
    def mggoodnumbers(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        This is no longer relevant and should not be used.
        This array is only keep for legacy purposes.
        """
        ...
    @property
    def z_sr(self) -> NDArray[float64]: ...
    @z_sr.setter
    def z_sr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z of points in piecewise-linear curve"""
        ...
    @property
    def r_sr(self) -> NDArray[float64]: ...
    @r_sr.setter
    def r_sr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """R of points in piecewise-linear curve"""
        ...
    @property
    def rad_sr(self) -> NDArray[float64]: ...
    @rad_sr.setter
    def rad_sr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Radius of curvature of curve arc"""
        ...
    @property
    def zc_sr(self) -> NDArray[float64]: ...
    @zc_sr.setter
    def zc_sr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z center of circle"""
        ...
    @property
    def rc_sr(self) -> NDArray[float64]: ...
    @rc_sr.setter
    def rc_sr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """R center of circle"""
        ...
    @property
    def z_srmin(self) -> NDArray[float64]: ...
    @z_srmin.setter
    def z_srmin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z of points in piecewise-linear curve"""
        ...
    @property
    def r_srmin(self) -> NDArray[float64]: ...
    @r_srmin.setter
    def r_srmin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """R of points in piecewise-linear curve"""
        ...
    @property
    def rad_srmin(self) -> NDArray[float64]: ...
    @rad_srmin.setter
    def rad_srmin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Radius of curvature of curve arc"""
        ...
    @property
    def zc_srmin(self) -> NDArray[float64]: ...
    @zc_srmin.setter
    def zc_srmin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z center of circle"""
        ...
    @property
    def rc_srmin(self) -> NDArray[float64]: ...
    @rc_srmin.setter
    def rc_srmin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """R center of circle"""
        ...
    @property
    def z_srmax(self) -> NDArray[float64]: ...
    @z_srmax.setter
    def z_srmax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z of points in piecewise-linear curve"""
        ...
    @property
    def r_srmax(self) -> NDArray[float64]: ...
    @r_srmax.setter
    def r_srmax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """R of points in piecewise-linear curve"""
        ...
    @property
    def rad_srmax(self) -> NDArray[float64]: ...
    @rad_srmax.setter
    def rad_srmax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Radius of curvature of curve arc"""
        ...
    @property
    def zc_srmax(self) -> NDArray[float64]: ...
    @zc_srmax.setter
    def zc_srmax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z center of circle"""
        ...
    @property
    def rc_srmax(self) -> NDArray[float64]: ...
    @rc_srmax.setter
    def rc_srmax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """R center of circle"""
        ...
    @property
    def alan(self) -> NDArray[float64]: ...
    @alan.setter
    def alan(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def blan(self) -> NDArray[float64]: ...
    @blan.setter
    def blan(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def clan(self) -> NDArray[float64]: ...
    @clan.setter
    def clan(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def atranlan(self) -> NDArray[float64]: ...
    @atranlan.setter
    def atranlan(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def btranlan(self) -> NDArray[float64]: ...
    @btranlan.setter
    def btranlan(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ctranlan(self) -> NDArray[float64]: ...
    @ctranlan.setter
    def ctranlan(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def dtranlan(self) -> NDArray[float64]: ...
    @dtranlan.setter
    def dtranlan(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def triangles(self) -> NDArray[float64]: ...
    @triangles.setter
    def triangles(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def normals(self) -> NDArray[float64]: ...
    @normals.setter
    def normals(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def connections(self) -> NDArray[int64]: ...
    @connections.setter
    def connections(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def points(self) -> NDArray[float64]: ...
    @points.setter
    def points(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def pnormals(self) -> NDArray[float64]: ...
    @pnormals.setter
    def pnormals(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def rrr(self) -> NDArray[float64]: ...
    @rrr.setter
    def rrr(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ppp(self) -> NDArray[float64]: ...
    @ppp.setter
    def ppp(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def qqq(self) -> NDArray[float64]: ...
    @qqq.setter
    def qqq(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
