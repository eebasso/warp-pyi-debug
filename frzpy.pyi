"""
frzpy module
===
Copyright (c) 1990-1998, The Regents of the University of California.

All rights reserved.  See LEGAL.LLNL for full text and disclaimer.

This is the parameter and variable database for package FRZ of code WARP6

FRZ - fieldsolver package and test driver

Alex Friedman, LLNL, (510)422-0827

Debbie Callahan, LLNL, (510)423-5926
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

frz: _Forthon_frz
"""RZ fieldsolver package and test driver."""
fcompname: str
realsize: int

def init_gridinit(): ...
def vpoisrz(*args):
    """
    vpoisrz(iwhich, a:real, ak:real, kzsq:real,schrg:real, eta:real,
              phikold:real, taurc:real,
             attz:real, filt:real, dt:real, vbeam:real,
             lr:real, lz:real, nr, nz, rfsmat:real,
             scrtch:real, scrtch2:real, ibc)
    The RZ Poisson solver
    """
    ...
def vprzx(*args):
    """
    vprzx(iwhich,dt:real)
    Python-level interface to VPOISRZ, using FRZ database variables
    The user program should declare a similar subroutine w/ its vars.
    """
    ...
def advsc(*args):
    """
    advsc(schrg:real,eta:real,a:real,kzsq:real,dt:real,dr:real,dz:real,
              nr,nz,phikold:real,taurc:real)
    Routine that advances the surface charge from time t
    to time t+dt in Fourier space
    """
    ...
def advect(*args):
    """
    advect(schrg:real, vbeam:real, dt:real, nz, dz, tmp:real)
    Advects surface charge with the moving window.
    """
    ...
def multigridrzf(*args):
    """
    multigridrzf(iwhich:integer,phi:real,rho:real,nx:integer,nz:integer)
    Multigrid Poisson solver (using 'full-multigrid' method, i.e. the
    solution is calculatedd at each level using a multigrid procedure
    and used as an approximated solution to start the calculation at
    the next level)
    """
    ...
def solve_mgridrz(*args):
    """
    solve_mgridrz(grid:GRIDtype,accuracy:real,fromup:logical)
    Deeper interface to the RZ multigrid solver. This is called by
    multigridrzf.
    """
    ...
def setmglevels_rz(*args):
    """
    setmglevels_rz(grid:GRIDtype)
    set mglevels in f3d arrays from RZ solver structure
    """
    ...
def get_cond_rz(*args):
    """
    get_cond_rz(igrid:integer)
    get internal conductors locations from RZ multigrid solver
    """
    ...
def get_cond_rz_grid(*args):
    """
    get_cond_rz_grid(grid:GRIDtype,conductors:ConductorType)
    get internal conductors locations from RZ multigrid solver
    """
    ...
def get_cond_rz_level(*args):
    """
    get_cond_rz_level(grid:integer,level:integer)
    get internal conductors locations from RZ multigrid solver
    """
    ...
def setconductorvoltagerz(*args):
    """
    setconductorvoltagerz(volt:real,nz:integer,zmmin:real,dz:real,discrete:logical,
                          condid:integer)
    set voltage on conductors from a z-grid
    """
    ...
def setconductorvoltagerz_grid(*args):
    """
    setconductorvoltagerz_grid(grid:GRIDtype,volt:real,nz:integer,zmmin:real,
                               dz:real,discrete:logical,condid:integer)
    set voltage on conductors from a z-grid for grid
    """
    ...
def setconductorvoltagerz_id(*args):
    """
    setconductorvoltagerz_id(id:integer,volt:real)
    set voltage on conductor given its ID
    """
    ...
def setconductorvoltagerz_id_grid(*args):
    """
    setconductorvoltagerz_id_grid(grid:GRIDtype,id:integer,volt:real)
    set voltage on conductor given its ID for grid
    """
    ...
def cond_sumrhointerior2d(*args):
    """
    cond_sumrhointerior2d(rhosum:real,grid:GRIDtype,nx:integer,nz:integer,
                          rho(0:nx,0:nz):real,ixmin:integer,ixmax:integer,
                          izmin:integer,izmax:integer,dr:real,rmmin:real)
    Sums rho in the interior of the conductor
    """
    ...
def calcfact_deform(*args):
    """
    calcfact_deform(dz:real,zmin:real,
                    xfact:real,yfact:real,nz:integer,ns:integer,is:integer,
                    ins:integer,nps:integer,ws:real,zgrid:real)
    computes factors for elliptical deformation in X and Y planes
    """
    ...
def init_base(*args):
    """
    init_base(nr:integer,nz:integer,dr:real,dz:real,rmin:real,zmin:real,l_parallel:logical)
    initializes the base grid for RZ solver
    """
    ...
def init_gridrz(*args):
    """
    init_gridrz(grid:GRIDtype,nr:integer,nz:integer,dr:real,dz:real,rmin:real,
                zmin:real,l_parallel:logical,
                boundxy:integer,bound0:integer,boundnz:integer)
    initializes a grid for RZ solver
    """
    ...
def del_base():
    """removes the base grid"""
    ...
def set_basegrid(): ...
def nullify_basegrid(): ...
def mk_grids_ptr(): ...
def add_subgrid(*args):
    """
    add_subgrid(id:integer,nr:integer,nz:integer,dr:real,dz:real,
                rmin:real,zmin:real,
                transit_min_r:integer,transit_max_r:integer,
                transit_min_z:integer,transit_max_z:integer)
    add a subgrid to the grid id
    """
    ...
def add_patch(*args):
    """
    add_patch(id:integer,
                rmin:real,rmax:real,zmin:real,zmax:real,refx:integer,refy:integer,
                transit_min_r:integer,transit_max_r:integer,
                transit_min_z:integer,transit_max_z:integer)
    add a patch to the grid id
    """
    ...
def del_subgrid(*args):
    """
    del_subgrid(id:integer)
    delete a subgrid and all its 'children'
    """
    ...
def init_gridbnd(*args):
    """
    init_gridbnd(g:GRIDtype)
    Initialize the boundary instance
    """
    ...
def del_conductors():
    """delete all conductors data on RZ grids"""
    ...
def get_phi_subgrid(*args):
    """
    get_phi_subgrid(id:integer,phi:real,nr:integer,nz:integer)
    get the potential of grid id
    """
    ...
def set_rho_rz(*args):
    """
    set_rho_rz(rho:real,nr:integer,nz:integer,id:integer)
    set rho of grid id
    """
    ...
def mix_rho_rz(*args):
    """
    mix_rho_rz(rho:real,nr:integer,nz:integer,id:integer,fmix:real)
    set rho of grid id
    """
    ...
def get_rho_rz(*args):
    """
    get_rho_rz(rho:real,nr:integer,nz:integer,id:integer,rhop:integer)
    get rho of grid id
    """
    ...
def reset_rzmgrid_rho():
    """sets rho to zero."""
    ...
def rhoweightr(*args):
    """
    rhoweightr(xp(np):real,yp(np):real,np:integer,q:real,nx:integer,dx:real,xmmin:real)
    deposit charge on radial grid
    """
    ...
def rhoweightz(*args):
    """
    rhoweightz(zp(np):real,np:integer,q:real,nz:integer,dz:real,zmin:real)
    deposit charge on 1D grid
    """
    ...
def rhoweightz_weight(*args):
    """
    rhoweightz_weight(zp(np):real,wp(np):real,np:integer,q:real,nz:integer,dz:real,zmin:real)
    deposit charge on 1D grid
    """
    ...
def rhoweightrz(*args):
    """
    rhoweightrz(xp:real,yp:real,zp:real,np:integer,q:real,nr:integer,nz:integer,
                dr:real,dz:real,rgrid:real,zgrid:real)
    """
    ...
def rhoweightrz_weights(*args):
    """
    rhoweightrz_weights(xp:real,yp:real,zp:real,w:real,np:integer,q:real,nr:integer,nz:integer,
                dr:real,dz:real,rgrid:real,zgrid:real)
    """
    ...
def rhoweightrzgrid(*args):
    """
    rhoweightrzgrid(grid:GRIDtype,xp(np):real,yp(np):real,zp(np):real,np:integer,
                    q:real,nr:integer,nz:integer,dr:real,dz:real,
                    rgrid:real,zgrid:real)
    deposits rho on the specified grid object
    """
    ...
def rhoweightrzgrid_weights(*args):
    """
    rhoweightrzgrid_weights(grid:GRIDtype,xp(np):real,yp(np):real,zp(np):real,
                            w(np):real,np:integer,
                            q:real,nr:integer,nz:integer,dr:real,dz:real,
                            rgrid:real,zgrid:real)
    deposits rho from weighted particles on the specified grid object
    """
    ...
def fieldweightr(*args):
    """fieldweightr(xp(np):real,yp(np):real,ex(np):real,ey(np):real,np:integer)"""
    ...
def fieldweightz(*args):
    """fieldweightz(zp:real,ez:real,np:integer,zgrid:real)"""
    ...
def fieldweightzb(*args):
    """fieldweightzb(zp:real,ez:real,np:integer,zgrid:real)"""
    ...
def fieldweightrz(*args):
    """fieldweightrz(xp:real,yp:real,zp:real,ex:real,ey:real,ez:real,np:integer,zgrid:real,efetch:integer)"""
    ...
def fieldweightxz(*args):
    """fieldweightxz(xp:real,zp:real,ex:real,ez:real,np:integer,zgrid:real,efetch:integer)"""
    ...
def fieldweightxzb(*args):
    """fieldweightxzb(xp:real,zp:real,bx:real,bz:real,np:integer,zgrid:real,efetch:integer)"""
    ...
def dep_rho_rz(*args):
    """
    dep_rho_rz(is:integer,rho:real,nr:integer,nz:integer,dr:real,dz:real,
               xmin:real,zmin:real)
    makes rho deposition on RZ grid
    """
    ...
def distribute_rho_rz():
    """recursively distributes rho from fine patches to coarse patches"""
    ...
def find_mgparam_rz(*args):
    """
    find_mgparam_rz(lsavephi:logical)
    RZ version of find_mgparam. Does the search for each subgrid.
    """
    ...
def find_mgparam_rz_1g(*args):
    """
    find_mgparam_rz_1g(grid:GRIDtype)
    RZ version of find_mgparam for one grid only.
    """
    ...
def gchange_rhop_phip_rz():
    """reallocate rhop and phip arrays"""
    ...
def install_conductors_rz(*args):
    """
    install_conductors_rz(conductors:ConductorType,grid:GRIDtype)
    install conductors data into RZ arrays
    """
    ...
def set_basegrid_phi():
    """set phi on basegrid using w3d.phi"""
    ...
def setbnd_subgrid_to_inj_d():
    """
    set indices for force gathering (locpart) to coarser grid
    when grid point more than inj_d*grid%dz away from emitting surface
    """
    ...
def clean_conductor_interior():
    """removes conductor interior points from calculation"""
    ...
def build_vlocs(): ...
def set_patches_around_emitter(*args):
    """
    set_patches_around_emitter(id:integer,np:integer,ij:integer,nz:integer,
                transit_min_r:integer,transit_max_r:integer,
                transit_min_z:integer,transit_max_z:integer)
    add patches around emitter
    """
    ...
def test_subgrid_rz(): ...
def test_subgrid_xz(): ...
def sum_neighbors(*args):
    """
    sum_neighbors(fin:integer,fout:integer,nx:integer,ny:integer)
    returns sum of neighboring cells (inculding itself)
    """
    ...
def adjust_lpfd(*args):
    """
    adjust_lpfd(f:integer,nr:integer,nz:integer,rmin:real,rmax:real,zmin:real,zmax:real)
    adjust loc_part_fd arrays according to array (f) used to generate grids.
    """
    ...
def setphirz(*args):
    """
    setphirz(np:integer,xp:real,yp:real,zp:real,p:real,zgrid:real)
    get phi in p from RZ grid at locations [x,y,z]
    """
    ...
def setphixz(*args):
    """
    setphixz(np:integer,xp:real,yp:real,zp:real,p:real,zgrid:real)
    get phi in p from XZ grid at locations [x,y,z]
    """
    ...
def multigridberzsolve(*args):
    """
    multigridberzsolve(nx:integer,nz:integer,nxlocal:integer,nzlocal:integer,dx:real,dz:real,phi:real,rho:real,
                       bounds(0:5):integer,xmminlocal:real,zmminlocal:real,
                       mgparam:real,mgiters:integer,mgmaxiters:integer,
                       mgmaxlevels:integer,mgerror:real,mgtol:real,mgverbose:integer,
                       downpasses:integer,uppasses:integer,
                       lrz:logical,lcndbndy:logical,laddconductor:logical,icndbndy:integer,
                       gridmode:integer,conductors:ConductorType,lapplyphiclamp:logical,fsdecomp:Decomposition)
    Solver the Poisson-Boltzmann system
    """
    ...
def init_bworkgrid(*args):
    """
    init_bworkgrid(nr:integer,nz:integer,dr:real,dz:real,rmin:real,zmin:real,
                   bounds(0:5):integer,l_parallel:logical)
    Sets up the GRDItype object used during the RZ magnetic field solve.
    """
    ...
def multigridrzb(*args):
    """
    multigridrzb(iwhich:integer,iaxis:integer,u0(0:nr0+2,0:nz0+2):real,
                 rho0(nr0+1,nz0+1):real,nr0:integer,nz0:integer,accuracy:real)
    Does one part of the RZ magnetic field solve
    """
    ...
def lphiberz(*args):
    """
    lphiberz(nx:integer,nzlocal:integer,nz:integer,dxsqi:real,dzsqi:real,
             phi:real,res:real,mglevel:integer,bounds:integer,mgparam:integer,
             lcndbndy:logical,icndbndy:integer,conductors:ConductorType,
             iondensity:real,electrontemperature:real,plasmapotential:real,
             electrondensitymaxscale:real,epsilon:real,epszfacdzsqi:real,
             inormtoavboltzfac:logical)
    """
    ...
def getanalyticbtheta(*args):
    """
    getanalyticbtheta(bfield:BFieldGridType)
    Performs and optional ananlytic calculation of Btheta
    """
    ...
def updateguardcells2d():
    """update guard cells of 2D multigrid solver"""
    ...
def setrhopandphiprz(): ...
def getallfieldsfromphip(): ...
def get_rho_from_rhop(*args):
    """get_rho_from_rhop(grid:GRIDtype)"""
    ...
def getphiforparticlesrz(): ...
def mgsolveimplicites2d(*args):
    """
    mgsolveimplicites2d(iwhich:integer,nx:integer,nz:integer,
                        nxlocal:integer,nzlocal:integer,
                        dx:real,dz:real,
                        nxguardphi:integer,nzguardphi:integer,
                        nxguardrho:integer,nzguardrho:integer,
                        phi:real,rho:real,ns:integer,
                        qomdt:real,chi0:real,withbadvance:logical,bounds:integer,
                        xmminlocal:real,zmminlocal:real,zgrid:real,
                        mgparam:real,mgiters:integer,mgmaxiters:integer,
                        mgmaxlevels:integer,mgerror:real,mgtol:real,
                        mgverbose:integer,
                        downpasses:integer,uppasses:integer,
                        lcndbndy:logical,laddconductor:logical,icndbndy:integer,
                        gridmode:integer,conductors:ConductorType,lrz:logical,
                        fsdecomp:Decomposition)
    """
    ...

class frzerror(Exception): ...

def CONDtype() -> _Forthon_CONDtype:
    """Creates a new instance of fortran derived type CONDtype"""
    ...
@type_check_only
class _Forthon_CONDtype(ForthonObject):
    """
    Forthon derived type of instances made by the `CONDtype()` constructor.
    This class is for type checking only.
    """
    ncond: int
    """number of nodes inside conductor"""
    nbbnd: int
    """number of 'red' nodes near conductor (for red-black gauss-seidel)"""
    nbbndred: int
    """number of nodes inside conductor"""
    next: _Forthon_CONDtype
    """next conductor element in linked list"""
    prev: _Forthon_CONDtype
    """previous conductor element in linked list"""
    @property
    def voltage(self) -> NDArray[float64]: ...
    @voltage.setter
    def voltage(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """conductors voltage"""
        ...
    @property
    def condid(self) -> NDArray[int64]: ...
    @condid.setter
    def condid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """conductors ID"""
        ...
    @property
    def cf0(self) -> NDArray[float64]: ...
    @cf0.setter
    def cf0(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """stencil coefficients for relaxation iteration at node"""
        ...
    @property
    def cfxm(self) -> NDArray[float64]: ...
    @cfxm.setter
    def cfxm(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """stencil coefficients for relaxation iteration at j-1"""
        ...
    @property
    def cfxp(self) -> NDArray[float64]: ...
    @cfxp.setter
    def cfxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """stencil coefficients for relaxation iteration at j+1"""
        ...
    @property
    def cfzm(self) -> NDArray[float64]: ...
    @cfzm.setter
    def cfzm(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """stencil coefficients for relaxation iteration at l-1"""
        ...
    @property
    def cfzp(self) -> NDArray[float64]: ...
    @cfzp.setter
    def cfzp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """stencil coefficients for relaxation iteration at l+1"""
        ...
    @property
    def dt(self) -> NDArray[float64]: ...
    @dt.setter
    def dt(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """overall coefficient for relaxation"""
        ...
    @property
    def phi0(self) -> NDArray[float64]: ...
    @phi0.setter
    def phi0(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """phi in conductor at j,l"""
        ...
    @property
    def phi0xm(self) -> NDArray[float64]: ...
    @phi0xm.setter
    def phi0xm(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """phi in conductor at j-1 (phi0xm=cfxm*volt0xm)"""
        ...
    @property
    def phi0xp(self) -> NDArray[float64]: ...
    @phi0xp.setter
    def phi0xp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """phi in conductor at j+1 (phi0xp=cfxp*volt0xp)"""
        ...
    @property
    def phi0zm(self) -> NDArray[float64]: ...
    @phi0zm.setter
    def phi0zm(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """phi in conductor at l-1 (phi0zm=cfzm*volt0zm)"""
        ...
    @property
    def phi0zp(self) -> NDArray[float64]: ...
    @phi0zp.setter
    def phi0zp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """phi in conductor at l+1 (phi0zp=cfzp*volt0zp)"""
        ...
    @property
    def volt0xm(self) -> NDArray[float64]: ...
    @volt0xm.setter
    def volt0xm(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """voltage in conductor at j-1"""
        ...
    @property
    def volt0xp(self) -> NDArray[float64]: ...
    @volt0xp.setter
    def volt0xp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """voltage in conductor at j+1"""
        ...
    @property
    def volt0zm(self) -> NDArray[float64]: ...
    @volt0zm.setter
    def volt0zm(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """voltage in conductor at l-1"""
        ...
    @property
    def volt0zp(self) -> NDArray[float64]: ...
    @volt0zp.setter
    def volt0zp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """voltage in conductor at l+1"""
        ...
    @property
    def condidxm(self) -> NDArray[int64]: ...
    @condidxm.setter
    def condidxm(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """conductor ID at j-1"""
        ...
    @property
    def condidxp(self) -> NDArray[int64]: ...
    @condidxp.setter
    def condidxp(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """conductor ID at j+1"""
        ...
    @property
    def condidzm(self) -> NDArray[int64]: ...
    @condidzm.setter
    def condidzm(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """conductor ID at l-1"""
        ...
    @property
    def condidzp(self) -> NDArray[int64]: ...
    @condidzp.setter
    def condidzp(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """conductor ID at l+1"""
        ...
    @property
    def dxm(self) -> NDArray[float64]: ...
    @dxm.setter
    def dxm(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """distance from node to conductor at j-1"""
        ...
    @property
    def dxp(self) -> NDArray[float64]: ...
    @dxp.setter
    def dxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """distance from node to conductor at j+1"""
        ...
    @property
    def dzm(self) -> NDArray[float64]: ...
    @dzm.setter
    def dzm(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """distance from node to conductor at l-1"""
        ...
    @property
    def dzp(self) -> NDArray[float64]: ...
    @dzp.setter
    def dzp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """distance from node to conductor at l+1"""
        ...
    @property
    def jj(self) -> NDArray[int64]: ...
    @jj.setter
    def jj(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """location node in x points near conductor"""
        ...
    @property
    def kk(self) -> NDArray[int64]: ...
    @kk.setter
    def kk(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """location node in z points near conductor"""
        ...
    @property
    def docalc(self) -> NDArray[int64]: ...
    @docalc.setter
    def docalc(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """performs calculation if set to .true."""
        ...
    @property
    def jcond(self) -> NDArray[int64]: ...
    @jcond.setter
    def jcond(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """location node in x points in conductor"""
        ...
    @property
    def kcond(self) -> NDArray[int64]: ...
    @kcond.setter
    def kcond(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """location node in z points in conductor"""
        ...

def BNDtype() -> _Forthon_BNDtype:
    """Creates a new instance of fortran derived type BNDtype"""
    ...
@type_check_only
class _Forthon_BNDtype(ForthonObject):
    """
    Forthon derived type of instances made by the `BNDtype()` constructor.
    This class is for type checking only.
    """
    nb_conductors: int
    nr: int
    nz: int
    nvlocs: int
    nvlocsred: int
    izlbnd: int
    izrbnd: int
    nworkpproc: int
    l_powerof2: int
    l_merged: int
    dr: float
    dz: float
    zmin: float
    zmax: float
    cndfirst: _Forthon_CONDtype
    cndlast: _Forthon_CONDtype
    next: _Forthon_BNDtype
    prev: _Forthon_BNDtype
    @property
    def v(self) -> NDArray[int64]: ...
    @v.setter
    def v(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def vlocs_j(self) -> NDArray[int64]: ...
    @vlocs_j.setter
    def vlocs_j(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def vlocs_k(self) -> NDArray[int64]: ...
    @vlocs_k.setter
    def vlocs_k(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore

def OVERLAPtype() -> _Forthon_OVERLAPtype:
    """Creates a new instance of fortran derived type OVERLAPtype"""
    ...
@type_check_only
class _Forthon_OVERLAPtype(ForthonObject):
    """
    Forthon derived type of instances made by the `OVERLAPtype()` constructor.
    This class is for type checking only.
    """
    rmin: float
    rmax: float
    zmin: float
    zmax: float
    index: int
    nr: int
    nz: int
    next: _Forthon_OVERLAPtype
    @property
    def gid(self) -> NDArray[int64]: ...
    @gid.setter
    def gid(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def rho(self) -> NDArray[float64]: ...
    @rho.setter
    def rho(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore

def GRIDtype() -> _Forthon_GRIDtype:
    """Creates a new instance of fortran derived type GRIDtype"""
    ...
@type_check_only
class _Forthon_GRIDtype(ForthonObject):
    """
    Forthon derived type of instances made by the `GRIDtype()` constructor.
    This class is for type checking only.
    """
    nguardx: int
    nguardz: int
    levelref: int
    nlevels: int
    nr: int
    nz: int
    nzp: int
    nrb: int
    nzpb: int
    nrpar: int
    nzpar: int
    jmin: int
    jmax: int
    lmin: int
    lmax: int
    ixlbnd: int
    ixrbnd: int
    izlbnd: int
    izrbnd: int
    rmin: float
    rmax: float
    xmin: float
    xmax: float
    zmin: float
    zmax: float
    dr: float
    dz: float
    invdr: float
    invdz: float
    zminp: float
    rhominr: int
    rhomaxr: int
    rhominz: int
    rhomaxz: int
    npre: int
    npost: int
    ncycles: int
    ncmax: int
    npmin: int
    transit_min_r: int
    transit_max_r: int
    transit_min_z: int
    transit_max_z: int
    mgparam: float
    lmagnetostatic: int
    """When true, includes extra terms in the Poisson equations for Ar and Atheta"""
    l_parallel: int
    """If false, grid is not decomposed among processors"""
    bndfirst: _Forthon_BNDtype
    bndlast: _Forthon_BNDtype
    next: _Forthon_GRIDtype
    prev: _Forthon_GRIDtype
    down: _Forthon_GRIDtype
    up: _Forthon_GRIDtype
    neighbors: _Forthon_OVERLAPtype
    parents: _Forthon_OVERLAPtype
    children: _Forthon_OVERLAPtype
    @property
    def gid(self) -> NDArray[int64]: ...
    @gid.setter
    def gid(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def invvol(self) -> NDArray[float64]: ...
    @invvol.setter
    def invvol(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def rho(self) -> NDArray[float64]: ...
    @rho.setter
    def rho(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def phi(self) -> NDArray[float64]: ...
    @phi.setter
    def phi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """potential"""
        ...
    @property
    def rhop(self) -> NDArray[float64]: ...
    @rhop.setter
    def rhop(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def phip(self) -> NDArray[float64]: ...
    @phip.setter
    def phip(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def erp(self) -> NDArray[float64]: ...
    @erp.setter
    def erp(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ezp(self) -> NDArray[float64]: ...
    @ezp.setter
    def ezp(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def brp(self) -> NDArray[float64]: ...
    @brp.setter
    def brp(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bzp(self) -> NDArray[float64]: ...
    @bzp.setter
    def bzp(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def loc_part(self) -> NDArray[int64]: ...
    @loc_part.setter
    def loc_part(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def loc_part_fd(self) -> NDArray[int64]: ...
    @loc_part_fd.setter
    def loc_part_fd(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore

def GRDPTRtype() -> _Forthon_GRDPTRtype:
    """Creates a new instance of fortran derived type GRDPTRtype"""
    ...
@type_check_only
class _Forthon_GRDPTRtype(ForthonObject):
    """
    Forthon derived type of instances made by the `GRDPTRtype()` constructor.
    This class is for type checking only.
    """
    grid: _Forthon_GRIDtype

@type_check_only
class _Forthon_frz(ForthonObject):
    """
    Forthon type of the singleton object `frz`.
    This class is for type checking only.
    """
    ibc: int
    """Boundary conditions-future use"""
    lr: float
    """System length in r (arbitrary units)"""
    lz: float
    """System length in z (arbitrary units)"""
    eta: float
    """Resistivity of wall (ohm/m)"""
    taurc: float
    """RC time"""
    vbeam: float
    """Beam velocity"""
    nr: int
    """Mesh points are 0,...,nr"""
    nz: int
    """Mesh points are 0,...,nz"""
    mgridrz_accuracy: float
    """average accuracy of multigrid solver"""
    mgridrz_ncmax: int
    """
    maximum number of full multigrid
    cycles
    """
    mgridrz_npre: int
    """
    number of relaxations steps before
    coarsening, in multigrid solver
    """
    mgridrz_npost: int
    """
    number of relaxations steps after
    coarsening, in multigrid solver
    """
    mgridrz_ncycles: int
    """number of multigrid cycles per level"""
    mgridrz_nlevels_max: int
    """maximum number of multigrid levels"""
    mgridrz_levels_min: int
    """lowest level of coarsening"""
    mgridrz_nmeshmin: int
    """minimum number of meshes in each direction at coarsest level"""
    mgridrz_mgparam: float
    """SOR parameter"""
    mgridrz_workfact: int
    """weight factor for grid merging/procs"""
    mgridrz_mgiters: float
    """actual number of iterations for a solve"""
    mgridrz_sub_accuracy: float
    """average accuracy for a sublevel"""
    mgridrz_deform: int
    """flag for use of elliptic deformation"""
    mgridrz_nx: int
    mgridrz_ny: int
    mgridrz_nz: int
    mgridrz_ngrids: int
    """number of grids (useful when using mesh refinement)"""
    ngrids: int
    """number of grids (includes base grid + patches)"""
    lverbose: int
    """level of verbosity (0=no output; 1=low; 2=medium; 3=high)"""
    l_change_grid: int
    """change grid patches during step if true"""
    ngrids_cg: int
    """nb grid patches to change"""
    l_change_loc_part: int
    """if true, loc_part is changed according to array rmc at next step"""
    nz_rmc: int
    """size array rmc"""
    l_get_field_from_base: int
    """if true, gather field from base grid only"""
    l_get_injphi_from_base: int
    """if true, gather injphi from base grid only"""
    l_get_fields_on_grid: int
    """if true, get fields on grid before scatter to particles"""
    l_dep_rho_on_base: int
    """if true, deposit rho on base grid only"""
    l_distribute: int
    """if true, distribute rho between high level to low level patches"""
    l_bgrid: int
    nguardx: int
    """number of guard cell in x/r"""
    nguardz: int
    """number of guard cell in z"""
    grids_nids: int
    """number of grid IDs"""
    n_avail_ids: int
    """number of available IDs"""
    level_del_grid: int
    """level of deleted grid"""
    l_mgridrz_debug: int
    l_timing_rz: int
    restrictwbnd: int
    vlocs: int
    l_print_timing: int
    l_jump: int
    t_relax: float
    t_restrict: float
    t_expand: float
    t_before: float
    t_apply_voltage: float
    t_updateguard: float
    t_allocate: float
    inveps0: float
    bndy_allocated: int
    """flag set to true if bndy is allocated"""
    ixlbndi: int
    ixrbndi: int
    izlbndi: int
    izrbndi: int
    ixlbnd: int
    ixrbnd: int
    izlbnd: int
    izrbnd: int
    bnd_method: int
    nlevels: int
    """number of multigrid levels"""
    level: int
    """current multigrid level"""
    nb_iters: int
    """actual number of iterations used for a solve"""
    maxerr: float
    """convergence error for a solve"""
    basegrid: _Forthon_GRIDtype
    """primary grid for RZ solver"""
    bworkgrid: _Forthon_GRIDtype
    """Working grid for the RZ B field solver"""
    inj_phi_eq: float
    """Electrostatic potential at the emitting surface at equilibrium."""
    v_max: float
    l_find_rise_time: int
    afact: float
    calc_a: int
    """determines way of calculating voltage factor for rise time"""
    lfrztimesubs: int
    timemultigridberzsolve: float
    timemgsolveimplicites2d: float
    @property
    def filt(self) -> NDArray[float64]: ...
    @filt.setter
    def filt(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Spatial filtering coefficients"""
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
    def schrg(self) -> NDArray[float64]: ...
    @schrg.setter
    def schrg(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Surface charge for resistive wall"""
        ...
    @property
    def attz(self) -> NDArray[float64]: ...
    @attz.setter
    def attz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Attenuation factor as fcn. of kz"""
        ...
    @property
    def kzsq(self) -> NDArray[float64]: ...
    @kzsq.setter
    def kzsq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Discrete analog to dr*dr*kz^2"""
        ...
    @property
    def r(self) -> NDArray[float64]: ...
    @r.setter
    def r(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """radial distance"""
        ...
    @property
    def rfsmat(self) -> NDArray[float64]: ...
    @rfsmat.setter
    def rfsmat(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Tridi solve matrix"""
        ...
    @property
    def scrtch(self) -> NDArray[float64]: ...
    @scrtch.setter
    def scrtch(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """workspace for resistive wall"""
        ...
    @property
    def scrtch2(self) -> NDArray[float64]: ...
    @scrtch2.setter
    def scrtch2(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """workspace for resistive wall"""
        ...
    @property
    def phikold(self) -> NDArray[float64]: ...
    @phikold.setter
    def phikold(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """FT of phi at old time step for C"""
        ...
    @property
    def err1(self) -> NDArray[float64]: ...
    @err1.setter
    def err1(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def mgridrz_xfact(self) -> NDArray[float64]: ...
    @mgridrz_xfact.setter
    def mgridrz_xfact(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """array for deformation factor in X"""
        ...
    @property
    def mgridrz_yfact(self) -> NDArray[float64]: ...
    @mgridrz_yfact.setter
    def mgridrz_yfact(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """array for deformation factor in Y"""
        ...
    @property
    def mgridrz_phi3d(self) -> NDArray[float64]: ...
    @mgridrz_phi3d.setter
    def mgridrz_phi3d(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """array containing '3D' phi"""
        ...
    @property
    def mgridrz_grid_is(self) -> NDArray[int64]: ...
    @mgridrz_grid_is.setter
    def mgridrz_grid_is(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """array id grid associated with grid species"""
        ...
    @property
    def nrg(self) -> NDArray[int64]: ...
    @nrg.setter
    def nrg(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """number of mesh in R for each grid"""
        ...
    @property
    def nzg(self) -> NDArray[int64]: ...
    @nzg.setter
    def nzg(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """number of mesh in Z for each grid"""
        ...
    @property
    def drg(self) -> NDArray[float64]: ...
    @drg.setter
    def drg(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """number of mesh in R for each grid"""
        ...
    @property
    def dzg(self) -> NDArray[float64]: ...
    @dzg.setter
    def dzg(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """number of mesh in Z for each grid"""
        ...
    @property
    def id_cg(self) -> NDArray[int64]: ...
    @id_cg.setter
    def id_cg(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """IDs grid patches to change"""
        ...
    @property
    def nr_cg(self) -> NDArray[int64]: ...
    @nr_cg.setter
    def nr_cg(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """new nr grid patch change"""
        ...
    @property
    def nz_cg(self) -> NDArray[int64]: ...
    @nz_cg.setter
    def nz_cg(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """new nz grid patch change"""
        ...
    @property
    def dr_cg(self) -> NDArray[float64]: ...
    @dr_cg.setter
    def dr_cg(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """new dr grid patch change"""
        ...
    @property
    def dz_cg(self) -> NDArray[float64]: ...
    @dz_cg.setter
    def dz_cg(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """new dz grid patch change"""
        ...
    @property
    def rmin_cg(self) -> NDArray[float64]: ...
    @rmin_cg.setter
    def rmin_cg(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """new rmin grid patch change"""
        ...
    @property
    def zmin_cg(self) -> NDArray[float64]: ...
    @zmin_cg.setter
    def zmin_cg(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """new zmin grid patch change"""
        ...
    @property
    def transit_min_r_cg(self) -> NDArray[int64]: ...
    @transit_min_r_cg.setter
    def transit_min_r_cg(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """new min guard in r grid patch change (helps reduce spurious force)"""
        ...
    @property
    def transit_max_r_cg(self) -> NDArray[int64]: ...
    @transit_max_r_cg.setter
    def transit_max_r_cg(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """new max guard in r grid patch change (helps reduce spurious force)"""
        ...
    @property
    def transit_min_z_cg(self) -> NDArray[int64]: ...
    @transit_min_z_cg.setter
    def transit_min_z_cg(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """new min guard in z grid patch change (helps reduce spurious force)"""
        ...
    @property
    def transit_max_z_cg(self) -> NDArray[int64]: ...
    @transit_max_z_cg.setter
    def transit_max_z_cg(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """new max guard in z grid patch change (helps reduce spurious force)"""
        ...
    @property
    def rmc(self) -> NDArray[int64]: ...
    @rmc.setter
    def rmc(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """minimum radius for field gathering"""
        ...
    @property
    def avail_ids(self) -> NDArray[int64]: ...
    @avail_ids.setter
    def avail_ids(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """array of grid IDs"""
        ...
    @property
    def o_line(self) -> NDArray[bytes_]: ...
    @o_line.setter
    def o_line(self, value: _ArrayBytes_co) -> None: # type: ignore
        """line for output"""
        ...
    @property
    def coeffs1(self) -> NDArray[float64]: ...
    @coeffs1.setter
    def coeffs1(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def chi01(self) -> NDArray[float64]: ...
    @chi01.setter
    def chi01(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
