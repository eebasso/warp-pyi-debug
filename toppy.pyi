"""
toppy module
===
Copyright (c) 1990-1998, The Regents of the University of California.

All rights reserved.  See LEGAL.LLNL for full text and disclaimer.

This is the parameter and variable database for package TOP of code WARP

TOP - all variables and code which are needed by more than one package.

--> These common blocks are available to all packages <--

Alex Friedman,  LLNL, (510)422-0827

David P. Grote, LLNL, (510)423-7194
"""
from typing import Any, type_check_only
from numpy import bytes_, int64, float64, complex128
from numpy.typing import NDArray
from numpy._typing import (
    _ArrayLikeInt_co,
    _ArrayLikeFloat_co,
    _ArrayLikeComplex_co,
    _ArrayLikeStr_co,
    _ArrayLikeBytes_co,
)
from ._forthon_typeshed import _ForthonObject

top: _Forthon_top
"""
TOP - all variables and code which are needed by more than one package.
These common blocks are available to all packages.
"""
fcompname: str
realsize: int

def calculatebsqgrad():
    """Calculates bsqgrad from the current B fields"""
    ...
def particlesortbyindex(*args):
    """
    particlesortbyindex(pgroup:ParticleGroup,pindex(np):integer,pindexmin:integer,
                        ipmin:integer,np:integer,
                        nn:integer,npblock(nn):integer)
    Sorts particles based on an inputted index
    """
    ...
def applyboundaryconditionsonfgrid2d2v(*args):
    """
    applyboundaryconditionsonfgrid2d2v(nvx:integer,nvz:integer,
                                       nx:integer,nz:integer,
                                       nxguard:integer,nzguard:integer,
                                       fgrid(-1:nvx+1,-1:nvz+1,
                                          -nxguard:nx+1,-nzguard:nz+1):real,
                                       pbounds(0:5):integer,
                                       flost:real,lcellcentered:logical)
    """
    ...
def applyminmaxboundaryconditions2d(*args):
    """
    applyminmaxboundaryconditions2d(nx:integer,nz:integer,v(-1:nx+1,-1:nz+1):real,
                                    pbounds(0:5):integer,lmax:logical)
    """
    ...
def createparticlesfromfgrid(*args):
    """
    createparticlesfromfgrid(pgroup:ParticleGroup,js:integer,geometry:integer,
                             zbeam:real,vbeam:real,pbounds(0:5):integer)
    """
    ...
def enforcepositivity2d(*args):
    """
    enforcepositivity2d(nx:integer,nz:integer,fgrid(-1:nx+1,-1:nz+1):real,
                        threshold:real)
    """
    ...
def enforcepositivity2d2v(*args):
    """
    enforcepositivity2d2v(nvx:integer,nvz:integer,nx:integer,nz:integer,
                          nxguard:integer,nzguard:integer,
                          fgrid(-1:nvx+1,-1:nvz+1,
                                -nxguard:nx+1,-nzguard:nz+1):real,
                          threshold:real,lcellcentered:logical)
    """
    ...
def findminmaxongrid2d2v(*args):
    """
    findminmaxongrid2d2v(np:integer,x(np):real,z(np):real,vx(np):real,vz(np):real,
                         nx:integer,nz:integer,
                         nxguard:integer,nzguard:integer,
                         xmin:real,dx:real,zmin:real,dz:real,
                         vxmin(-nxguard:nx+1,-nzguard:nz+1):real,
                         vxmax(-nxguard:nx+1,-nzguard:nz+1):real,
                         vzmin(-nxguard:nx+1,-nzguard:nz+1):real,
                         vzmax(-nxguard:nx+1,-nzguard:nz+1):real,
                         lcellcentered:logical)
    """
    ...
def loadfgridguassian(*args):
    """
    loadfgridguassian(nz:integer,density(0:nz):real,radius(0:nz):real,
                      vthermalperp:real,vthermalparallel:real,
                      lcellcentered:logical)
    """
    ...
def remapparticles2d2v(*args):
    """
    remapparticles2d2v(pgroup:ParticleGroup,geometry:integer,zbeam:real,
                       l4symtry:logical,l2symtry:logical)
    """
    ...
def setgrid2dmodbspline2w(*args):
    """
    setgrid2dmodbspline2w(np:integer,x(np):real,z(np):real,w(np):real,
               nx:integer,nz:integer,grid(-1:nx+1,-1:nz+1):real,
               xmin:real,xmax:real,zmin:real,zmax:real)
    Deposits weighted particles on a 2-D grid using a modified
    second order B-spline. This is intended for use with the
    Forward Semi-Lagrange algorithm.
    """
    ...
def setgrid2d2vmodbspline2w(*args):
    """
    setgrid2d2vmodbspline2w(np:integer,x(np):real,z(np):real,
                            vx(np):real,vz(np):real,w(np):real,
                            nvx:integer,nvz:integer,nx:integer,nz:integer,
                            nxguard:integer,nzguard:integer,
                            grid(-1:nvx+1,-1:nvz+1,
                                 -nxguard:nx+1,-nzguard:nz+1):real,
                            vxmin(-nxguard:nx+1,-nzguard:nz+1):real,dvx:real,
                            vzmin(-nxguard:nx+1,-nzguard:nz+1):real,dvz:real,
                            xmin:real,dx:real,zmin:real,dz:real,
                            lcellcentered:logical)
    Deposits weighted particles on a 2-D-2-V grid using a modified
    second order B-spline. This is intended for use with the
    Forward Semi-Lagrange algorithm.
    """
    ...
def sumfondomainboundaries(*args):
    """
    sumfondomainboundaries(nvx:integer,nvz:integer,nx:integer,nz:integer,
                           nxguard:integer,nzguard:integer,
                           fgrid(-1:nvx+1,-1:nvz+1,
                                 -nxguard:nx+1,-nzguard:nz+1):real,
                           localpbounds(0:5):integer)
    """
    ...
def setupSubcycling(*args):
    """
    setupSubcycling(pgroup:ParticleGroup)
    Sets up data for particle subcycling
    """
    ...
def getnsndtsforsubcycling():
    """Get number of ndts groups to loop over"""
    ...
def setupSelfB(*args):
    """
    setupSelfB(pgroup:ParticleGroup)
    Sets up data for particle requiring self B correction
    """
    ...
def setupImplicit(*args):
    """
    setupImplicit(pgroup:ParticleGroup)
    Sets up the bookkeepping for implicit particle species
    """
    ...
def derivqty():
    """Calculates global derived qtys."""
    ...
def getzmmnt(*args):
    """
    getzmmnt(np,xp(np):real,yp(np):real,zp(np):real,
             uxp(np):real,uyp(np):real,uzp(np):real,gaminv(np):real,
             q:real,m:real,w:real,dt:real,dtscale:real,itask,nplive,
             uxpo(np):real,uypo(np):real,uzpo(np):real,
             is:integer,isid:integer,ismax:integer,
             maxp:real,minp:real,zmmnts0:real,zmmnts:real)
    Sets moments as a function of z for species 1
    """
    ...
def getzmmnt_weights(*args):
    """
    getzmmnt_weights(np,xp(np):real,yp(np):real,zp(np):real,
             uxp(np):real,uyp(np):real,uzp(np):real,gaminv(np):real,
             wp(np):real,q:real,m:real,w:real,dt:real,dtscale:real,itask,nplive,
             uxpo:real,uypo:real,uzpo:real,is:integer,isid:integer,ismax:integer,
             maxp:real,minp:real,zmmnts0:real,zmmnts:real)
    Sets moments as a function of z for species 1 with variables weights
    """
    ...
def get_zmmnts_stations(*args):
    """
    get_zmmnts_stations(ns:integer,jslist(ns):integer,pgroup:ParticleGroup,
                     nstations:integer,zmin:real,zmax:real,vfrm:real,
                     pnum(nstations):real,xbar(nstations):real,ybar(nstations):real,
                     xpbar(nstations):real,ypbar(nstations):real,
                     x2(nstations):real,y2(nstations):real,
                     xp2(nstations):real,yp2(nstations):real,
                     xxp(nstations):real,yyp(nstations):real)
    gather moments data at regularly spaced stations
    """
    ...
def getlabwn():
    """Gets the lab window moments from the z moments"""
    ...
def getvzofz(): ...
def setgamma(*args):
    """
    setgamma(pgroup:ParticleGroup,lrelativ:logical)
    Converts v to u, sets gammainv for all ptcls
    """
    ...
def gammaadv(*args):
    """
    gammaadv(np,gaminv(np):real,uxp(np):real,uyp(np):real,uzp(np):real,
             gamadv:string,lrelativ)
    Advances gamma
    """
    ...
def setu_in_boosted_frame3d(*args):
    """
    setu_in_boosted_frame3d(np,uxp(np):real,uyp(np):real,uzp(np):real,gaminv(np):real,
                               uxf(np):real,uyf(np):real,uzf(np):real,gammaf(np):real)
    applies relativistic velocity addition due to boost {uxf,uyf,ufz}
    """
    ...
def setu_in_uzboosted_frame3d(*args):
    """
    setu_in_uzboosted_frame3d(np,uxp(np):real,uyp(np):real,uzp(np):real,
                                 gaminv(np):real,uzf:real,gammaf:real)
    applies relativistic velocity addition due to boost uzf,gammaf
    """
    ...
def resetlat():
    """Resizes lattice arrays to their true lengths"""
    ...
def resetlatdrft():
    """Resizes drft lattice arrays to their true lengths"""
    ...
def resetlatbend():
    """Resizes bend lattice arrays to their true lengths"""
    ...
def resetlatdipo():
    """Resizes dipo lattice arrays to their true lengths"""
    ...
def resetlatquad():
    """Resizes quad lattice arrays to their true lengths"""
    ...
def resetlatsext():
    """Resizes sext lattice arrays to their true lengths"""
    ...
def resetlathele():
    """Resizes hele lattice arrays to their true lengths"""
    ...
def resetlataccl():
    """Resizes accl lattice arrays to their true lengths"""
    ...
def resetlatemlt():
    """Resizes emlt lattice arrays to their true lengths"""
    ...
def resetlatmmlt():
    """Resizes mmlt lattice arrays to their true lengths"""
    ...
def resetlategrd():
    """Resizes egrd lattice arrays to their true lengths"""
    ...
def resetlatbgrd():
    """Resizes bgrd lattice arrays to their true lengths"""
    ...
def resetlatpgrd():
    """Resizes pgrd lattice arrays to their true lengths"""
    ...
def resetlatbsqgrad():
    """Resizes bsqgrad lattice arrays to their true lengths"""
    ...
def resetlatpyelem():
    """Resizes pyelem lattice arrays to their true lengths"""
    ...
def setlatt():
    """Sets lattice pointers for the current beam location"""
    ...
def setlattzt(*args):
    """
    setlattzt(zbeam:real,time:real)
    Sets lattice pointers at zbeam and time
    """
    ...
def applymmlt(*args):
    """
    applymmlt(np:integer,xp(np):real,yp(np):real,npz:integer,zp(npz):real,
              dtl:real,dtr:real,dt:real,lslice:logical,
              bx(np):real,by(np):real,bz(np):real)
    Calculates the B field components from mmlt elements
    at the given locations.
    """
    ...
def applydipo(*args):
    """
    applydipo(np:integer,npz:integer,zp(np):real,uzp(np):real,gaminv(np):real,
              dtl:real,dtr:real,dt:real,lslice:logical,
              ex(np):real,ey(np):real,bx(np):real,by(np):real)
    Calculates the B field components from mmlt elements
    at the given locations.
    """
    ...
def getbend(*args):
    """
    getbend(np:integer,npz:integer,zp(npz):real,uzp(npz):real,gaminv(npz):real,
            bendres(np):real,bendradi(np):real,dtl:real,dtr:real,lslice:logical)
    Get residence factor and raduis for bends
    """
    ...
def species():
    """Sets species related arrays."""
    ...
def zgapcorr(*args):
    """
    zgapcorr(np:integer,zp(np):real,xp(np):real,uzp(np):real,gaminv(np):real,
             dtl:real,dtr:real,dt:real,m:real,q:real,time:real)
    Adds z correction term for accelerating gap residence
    correction.
    """
    ...
def acclbfrm(*args):
    """
    acclbfrm(zcorrection)
    Gets the acceleration residence correction for
    the beam frame
    """
    ...
def logicalsheath(*args):
    """
    logicalsheath(nionslost:integer,ionslost(nionslost):integer,
                  nelectronslost:integer,electronslost(nelectronslost):integer,
                  nz:integer,lostgrid(0:nz):integer,zmin:real,zmax:real,
                  npmax:integer,z(npmax),gaminv(npmax))
    Implements the logical sheath algorhithm, only
    removing as many electrons as ions.
    """
    ...
def setgrid1d(*args):
    """
    setgrid1d(np:integer,x(np):real,nx:integer,grid(0:nx):real,xmin:real,xmax:real)
    Deposits data onto a 1-D grid using linear weighting.
    """
    ...
def setgrid1dngp(*args):
    """
    setgrid1dngp(np:integer,x(np):real,nx:integer,grid(0:nx):real,xmin:real,xmax:real)
    Deposits data onto a 1-D grid using nearest grid point weighting.
    """
    ...
def setgrid1dw(*args):
    """
    setgrid1dw(np:integer,x(np):real,w(np):real,nx:integer,grid(0:nx):real,xmin:real,xmax:real)
    Deposits data onto a 1-D grid using linear weighting.
    """
    ...
def deposgrid1d(*args):
    """
    deposgrid1d(itask:integer,np:integer,x(np):real,z(np):real,nx:integer,
                grid(0:nx):real,gridcount(0:nx):real,xmin:real,xmax:real)
    Deposits data onto a 1-D grid using linear weighting.
    """
    ...
def deposgrid1dngp(*args):
    """
    deposgrid1dngp(itask:integer,np:integer,x(np):real,z(np):real,
                nx:integer,grid(0:nx):real,gridcount(0:nx):real,
                xmin:real,xmax:real)
    Deposits data onto a 1-D grid using nearest grid point weighting.
    """
    ...
def deposgrid1dw(*args):
    """
    deposgrid1dw(itask:integer,np:integer,x(np):real,z(np):real,w(np):real,
                 nx:integer,
                 grid(0:nx):real,gridcount(0:nx):real,xmin:real,xmax:real)
    Deposits weighted data onto a 1-D grid using linear weighting.
    """
    ...
def getgrid1d(*args):
    """
    getgrid1d(np:integer,x(np):real,z(np):real,nx:integer,grid(0:nx):real,
              xmin:real,xmax:real)
    Gathers data from a 1-D grid using linear weighting.
    """
    ...
def getgrid1dcubic(*args):
    """
    getgrid1dcubic(np:integer,x(np):real,z(np):real,nx:integer,grid(0:nx):real,
              xmin:real,xmax:real)
    Gathers data from a 1-D grid using cubic weighting.
    """
    ...
def getgridngp1d(*args):
    """
    getgridngp1d(np:integer,x(np):real,z(np):real,
                 nx:integer,grid(0:nx):real,
                 xmin:real,xmax:real)
    Gathers data from a 1-D grid using nearest grid point weighting.
    """
    ...
def setgrid2d(*args):
    """
    setgrid2d(np:integer,x(np):real,y(np):real,nx:integer,ny:integer,
              grid(0:nx,0:ny):real,
              xmin:real,xmax:real,ymin:real,ymax:real)
    Deposits uniform data onto a 2-D grid using linear weighting.
    """
    ...
def setgrid2dw(*args):
    """
    setgrid2dw(np:integer,x(np):real,y(np):real,w(np):real,
               nx:integer,ny:integer,grid(0:nx,0:ny):real,
               xmin:real,xmax:real,ymin:real,ymax:real)
    Deposits uniform data onto a 2-D grid using linear weighting.
    """
    ...
def setgrid2dcylindrical(*args):
    """
    setgrid2dcylindrical(np:integer,z(np):real,r(np):real,nz:integer,nr:integer,
                         grid(0:nz,0:nr):real,
                         zmin:real,zmax:real,rmin:real,rmax:real)
    Deposits uniform data onto a 2-D cylindrical grid using linear weighting.
    """
    ...
def setgrid2dcylindricalw(*args):
    """
    setgrid2dcylindricalw(np:integer,z(np):real,r(np):real,w(np):real,
                          nz:integer,nr:integer,grid(0:nz,0:nr):real,
                          zmin:real,zmax:real,rmin:real,rmax:real)
    Deposits uniform data onto a 2-D cylindrical grid using linear weighting.
    """
    ...
def deposgrid2d(*args):
    """
    deposgrid2d(itask:integer,np:integer,x(np):real,y(np):real,z(np):real,
                nx:integer,ny:integer,
                grid(0:nx,0:ny):real,gridcount(0:nx,0:ny):real,
                xmin:real,xmax:real,ymin:real,ymax:real)
    Deposits data onto a 2-D grid using linear weighting.
    """
    ...
def deposgrid2dngp(*args):
    """
    deposgrid2dngp(itask:integer,np:integer,x(np):real,y(np):real,z(np):real,
                nx:integer,ny:integer,
                grid(0:nx,0:ny):real,gridcount(0:nx,0:ny):real,
                xmin:real,xmax:real,ymin:real,ymax:real)
    Deposits data onto a 2-D grid using nearest grid point weighting.
    """
    ...
def deposgrid2dw(*args):
    """
    deposgrid2dw(itask:integer,np:integer,x(np):real,y(np):real,z(np):real,
                 w(np):real,nx:integer,ny:integer,
                grid(0:nx,0:ny):real,gridcount(0:nx,0:ny):real,
                xmin:real,xmax:real,ymin:real,ymax:real)
    Deposits data onto a 2-D grid using linear weighting.
    """
    ...
def deposgridrzvect(*args):
    """
    deposgridrzvect(itask:integer,np:integer,x(np):real,y(np):real,z(np):real,
                vx(np):real,vy(np):real,vz(np):real,
                w(np):real,nx:integer,ny:integer,
                grid(0:nx,0:ny,3):real,gridcount(0:nx,0:ny):real,
                xmin:real,xmax:real,ymin:real,ymax:real)
    Deposits velocities onto a 2-D radial grid using linear weighting.
    """
    ...
def deposgridtemperature2d(*args):
    """
    deposgridtemperature2d(np:integer,x(np):real,z(np):real,vx(np):real,vy(np):real,vz(np):real,
                           nx:integer,nz:integer,grid(0:nx,0:nz):real,
                           xmin:real,xmax:real,zmin:real,zmax:real,mass:real)
    Calculates temperature on a 2-D nodal grid using linear weighting
    """
    ...
def getgrid2d(*args):
    """
    getgrid2d(np:integer,x(np):real,y(np):real,z(np):real,
              nx:integer,ny:integer,grid(0:nx,0:ny):real,
              xmin:real,xmax:real,ymin:real,ymax:real)
    Gathers data from a 2-D grid using linear weighting.
    """
    ...
def getgridngp2d(*args):
    """
    getgridngp2d(np:integer,x(np):real,y(np):real,z(np):real,
                 nx:integer,ny:integer,grid(0:nx,0:ny):real,
                 xmin:real,xmax:real,ymin:real,ymax:real)
    Gathers data from a 2-D grid using nearest grid point weighting.
    """
    ...
def getgrid2dnonuniform(*args):
    """
    getgrid2dnonuniform(np:integer,x(np):real,y(np):real,z(np):real,
                        nx:integer,ny:integer,grid(0:nx,0:ny):real,
                        xmesh(0:nx):real,ymesh(0:ny):real)
    """
    ...
def setgrid3d(*args):
    """
    setgrid3d(np:integer,x(np):real,y(np):real,z(np):real,
              nx:integer,ny:integer,nz:integer,
              grid(0:nx,0:ny,0:nz):real,
              xmin:real,xmax:real,ymin:real,ymax:real,zmin:real,zmax:real)
    Deposits uniform data onto a 3-D grid using linear weighting.
    """
    ...
def deposgrid3d(*args):
    """
    deposgrid3d(itask:integer,np:integer,x(np):real,y(np):real,z(np):real,
                q(np):real,
                nx:integer,ny:integer,nz:integer,
                grid(0:nx,0:ny,0:nz):real,gridcount(0:nx,0:ny,0:nz):real,
                xmin:real,xmax:real,ymin:real,ymax:real,zmin:real,zmax:real)
    Deposits data onto a 3-D grid using linear weighting.
    """
    ...
def deposgrid3dvect(*args):
    """
    deposgrid3dvect(itask:integer,np:integer,x(np):real,y(np):real,z(np):real,
                vx(np):real,vy(np):real,vz(np):real,w(np):real,
                nx:integer,ny:integer,nz:integer,
                grid(0:nx,0:ny,0:nz,3):real,gridcount(0:nx,0:ny,0:nz):real,
                xmin:real,xmax:real,ymin:real,ymax:real,zmin:real,zmax:real)
    Deposits velocities onto a 3-D grid using linear weighting.
    """
    ...
def getgrid3d(*args):
    """
    getgrid3d(np:integer,x(np):real,y(np):real,z(np):real,f(np):real,
              nx:integer,ny:integer,nz:integer,grid(0:nx,0:ny,0:nz):real,
              xmin:real,xmax:real,ymin:real,ymax:real,zmin:real,zmax:real,
              l2symtry:logical,l4symtry:logical)
    Gathers data from a 3-D grid using linear weighting.
    """
    ...
def getgridngp3d(*args):
    """
    getgridngp3d(np:integer,x(np):real,y(np):real,z(np):real,f(np):real,
                 nx:integer,ny:integer,nz:integer,grid(0:nx,0:ny,0:nz):real,
                 xmin:real,xmax:real,ymin:real,ymax:real,zmin:real,zmax:real,
                 zgrid:real,l2symtry:logical,l4symtry:logical)
    Gathers data from a 3-D grid using nearest grid point weighting.
    """
    ...
def grid2grid(*args):
    """
    grid2grid(unew(0:nxnew,0:nynew):real,nxnew:integer,nynew:integer,
              xminnew:real,xmaxnew:real,yminnew:real,ymaxnew:real,
              uold(0:nxold,0:nyold):real,nxold:integer,nyold:integer,
              xminold:real,xmaxold:real,yminold:real,ymaxold:real)
    project field from one grid to another using linear weighting
    """
    ...
def setgrid2dbysorting(*args):
    """
    setgrid2dbysorting(nsort:integer, rscale:real, np:integer, nd:integer, x(np):real, y(np):real, dd(np,nd):real,
                       nx:integer, ny:integer, grid(0:nx,0:ny,nd):real,
                       xmin:real, xmax:real, ymin:real, ymax:real,
                       distgrid(nsort,0:nx,0:ny):real,
                       ipgrid(nsort,0:nx,0:ny):integer,
                       gridcount(0:nx,0:ny):integer)
    """
    ...
def gridtogrid3d(*args):
    """
    gridtogrid3d(nxin:integer,nyin:integer,nzin:integer,
                 xminin:real,xmaxin:real,yminin:real,ymaxin:real,
                 zminin:real,zmaxin:real,
                 gridin(0:nxin,0:nyin,0:nzin):real,
                 nxout:integer,nyout:integer,nzout:integer,
                 xminout:real,xmaxout:real,yminout:real,ymaxout:real,
                 zminout:real,zmaxout:real,
                 gridout(0:nxout,0:nyout,0:nzout):real)
    Linearly interpolates from one grid to another. This will also work
    for 2d and 1d arrays if the n's are set to zero.
    """
    ...
def gridcrossingmoments(*args):
    """
    gridcrossingmoments(js:integer,ipmin:integer,np:integer,pgroup:ParticleGroup,dt:real,time:real)
    Calculate moments for particles that cross z grid cells.
    """
    ...
def gridcrossingmomentsold(*args):
    """
    gridcrossingmomentsold(np:integer,ww(np):real,
                        xnew(np):real,ynew(np):real,znew(np):real,
                        vxnew(np):real,vynew(np):real,vznew(np):real,
                        zold(np):real,vxold(np):real,vyold(np):real,vzold(np):real,
                        dt:real,zmmin:real,dz:real,
                        nt:integer,nz:integer,num(nt,0:nz):real,
                        vzbar(nt,0:nz):real,xbar(nt,0:nz):real,ybar(nt,0:nz):real,
                        xsqbar(nt,0:nz):real,ysqbar(nt,0:nz):real,
                        rprms(nt,0:nz):real)
    Do the extrapolation and moments calculation for particles that
    cross grid z grid cells.
    """
    ...
def sum_neighbors3d(*args):
    """
    sum_neighbors3d(fin(nx+1,ny+1,nz+1):integer,fout(nx+1,ny+1,nz+1):integer,nx:integer,ny:integer,nz:integer)
    sum neighbouring cells
    """
    ...
def reduceisinsidegrid(*args):
    """
    reduceisinsidegrid(isinside(0:nx,0:ny,0:nz):real,reducedisinside(0:nx,0:ny,0:nz):real,nx,ny,nz)
    Reduces the isinside array, removing redundant data
    """
    ...
def digital_filter_1d(*args):
    """digital_filter_1d(f(0:n):real,n:integer,c:real,nt:integer,s:integer)"""
    ...
def deposeintersect(*args):
    """
    deposeintersect(z1(n1):real,f1(n1):real,ssn1(n1):real,w1(n1):real,n1:integer,
                    z2(n2):real,f2(n2):real,ssn2(n2):real,w2(n2):real,n2:integer,
                    z0:real,f(0:nf):real,fminmax(2):real,nf:integer,
                    autoscale:logical,overfrac:real)
    """
    ...
def take2dint(*args):
    """
    take2dint(a(0:n1-1,0:n2-1):integer,n1:integer,n2:integer,
              i(n):integer,j(n):integer,n:integer,b(n):integer)
    """
    ...
def getpsgrd(*args):
    """
    getpsgrd(np,xp(np):real,uxp(np):real,nw,nh,psgrd(0:nw,0:nh):real,
             wmin:real,wmax:real,hmin:real,
             hmax:real,zl:real,zr:real,zp(np):real,uzp(np):real,slope:real)
    lays particles onto slanted mesh in phase space
    """
    ...
def emitthresh(*args):
    """
    emitthresh(pgroup:ParticleGroup,n:integer,threshold(n):real,js:integer,
               iw:integer,
               ngridw:integer,ngridh:integer,tepsx(n):real,tepsy(n):real)
    Calculates the emittance with thesholding.
    --- Input:
    --- - n is number of thresholds
    --- - threshold are threshold values
    --- - js species of particles to include
    --- - iw z-window to select particles
    --- - ngridw number of grid points position is binned into
    --- - ngridh number of grid points velocity is binned into
    --- Output:
    --- - tepsx,tepsy
    """
    ...
def emitellipse(*args):
    """
    emitellipse(xpshear:real,vxgam:real,npart:integer,xbar:real,xsqbar:real,
                xxpbar:real,xpsqbar:real,xpbar:real,npts:integer,vbeam:real,
                gamma:real,percent:real,emitt:real,
                xp:real,xprime:real,area:real,x2sum:real,xp2sum:real,xxpsum:real,
                xsum:real,xpsum:real,upercent:real,uemitt:real,nshell:integer)
    Calculates the emittance versus percent of the
    beam current enclosed by nested ellipses in
    phase space.
    """
    ...
def unshear(*args):
    """
    unshear(xp:real,xprime:real,npart:integer,xsqbar:real,xpsqbar:real,
            xxpbar:real,xbar:real,xpbar:real,xun:real,xpun:real,vbeam:real,
            gamma:real)
    Takes a phase ellipse which has non-zero <xx'> and
    rotates it to produce an ellipse with its axes
    along the coordinate axes and center at the same
    position as the original ellipse.
    """
    ...
def emitfrac(*args):
    """
    emitfrac(xp(np):real,uxp(np):real,uzp(np):real,np:integer,xbar:real,xpbar:real,
             xsqbar:real,xxpbar:real,xpsqbar:real,
             fracbin(0:npts):real,emitbin(0:npts):real,npts:integer,emitbinmax:real, 
             tx(np):real,txp(np):real,emitp(np):real,
             rwork(0:npts):real,iwork:integer)
    Calculates the emittance versus the fraction of the
    beam (live particles) particles in phase space 
    enclosed by nested emittance ellipses with the rms 
    equivalent beam. Also returns single particle 
    emittances.
    """
    ...
def prin(*args):
    """
    prin(xp(np):real,uxp(np):real,uzp(np):real,np:integer,xsqbar:real,xpsqbar:real,
         xxpbar:real,xbar:real,xpbar:real,tx(np):real,txp(np):real,
         txsqbar:real,txpsqbar:real,txxpbar:real)
    Tranforms a phase ellipse which has non-zero <xx'>, 
    <x> and <x'> and translates and rotates it to 
    zero these moments in a mixed unit coordinate system.
    """
    ...
def minidiag(*args):
    """
    minidiag(it,tim:real,lmoments:logical)
    Diagnostics that don't force a 'special' step
    """
    ...
def stepid(*args):
    """
    stepid(it,time:real,zbeam:real)
    Sets the pline3 string which is plotted at the bottom
    of every frame
    """
    ...
def thisstep(*args):
    """thisstep(it,itcount,n)"""
    ...
def thiszbeam(*args):
    """thiszbeam(zl:real,zr:real,control(ncontrol):real,ncontrol:integer)"""
    ...
def thistime(*args):
    """thistime(tl:real,tr:real,control(ncontrol):real,ncontrol:integer)"""
    ...
def savehist(*args):
    """
    savehist(time:real)
    saves moments data to history arrays
    """
    ...
def prntpara(*args):
    """
    prntpara(dxperp:real,dz:real)
    Print various parameters to various files
    """
    ...
def psplots(*args):
    """
    psplots(freqflag:integer)
    Controls phase space plots
    """
    ...
def onedplts(*args):
    """
    onedplts(freqflag:integer)
    plots all 1d qtys w/ freqflag
    """
    ...
def tolabfrm(*args):
    """
    tolabfrm(zcent:real,nn,x(nn):real,z(nn):real)
    Converts data from WARP frame to lab frame.
    """
    ...
def averagewithlocaldata(*args):
    """
    averagewithlocaldata(np:integer,zz:real,zrange:real,din:real,dout:real,cout:real)
    Take an average, including particles that are within zrange of zz.
    """
    ...
def averagewithlocaldatawithsortedz(*args):
    """
    averagewithlocaldatawithsortedz(np:integer,iz:integer,zz:real,zrange:real,din:real,dout:real,cout:real)
    Take an average, including particles that are within zrange of zz.
    This is a much fast erversion.
    """
    ...
def densitywithlocaldatawithsortedz(*args):
    """densitywithlocaldatawithsortedz(np:integer,iz:integer,rr:real,zz:real,radius:real,cout:real)"""
    ...
def getfortantruefalse(*args):
    """
    getfortantruefalse(tval:logical,fval:logical)
    Returns the fortran values of true and false
    """
    ...
def nextpid():
    """
    Returns the next value of npid. Note that this
    function should be used rather that directly
    changing npid.
    """
    ...
def dolabwn():
    """Checks if lab window is in beam frame"""
    ...
def setuppgroup(*args):
    """
    setuppgroup(pgroup:ParticleGroup)
    Does basis setup of pgroup data, setting ns and npid
    """
    ...
def alotpart(*args):
    """
    alotpart(pgroup:ParticleGroup)
    Allocate space for particles and setup 
    associated data
    """
    ...
def chckpart(*args):
    """
    chckpart(pgroup:ParticleGroup,is:integer,nlower:integer,nhigher:integer)
    Makes sure there is enough space for nn particles.
    """
    ...
def addpart(*args):
    """
    addpart(pgroup:ParticleGroup,nn:integer,npid:integer,
            x(nn):real,y(nn):real,z(nn):real,vx(nn):real,vy(nn):real,vz(nn):real,
            gi(nn):real,ex(nn):real,ey(nn):real,ez(nn):real,
            bx(nn):real,by(nn):real,bz(nn):real,pid(nn,npid):real,
            is:integer,lallindomain:logical,
            xmmin:real,xmmax:real,
            ymmin:real,ymmax:real,
            zmmin:real,zmmax:real,
            l2symtry:logical,l4symtry:logical,lrz:logical,
            lmomentum:logical,lfields:logical,lnewparticles:logical,
            lusespaceabove:logical)
    Adds new particles to the simulation
    """
    ...
def clearpart(*args):
    """
    clearpart(pgroup:ParticleGroup,js:integer,fillmethod:integer)
    Clears away lost particles.
    """
    ...
def shrinkpart(*args):
    """
    shrinkpart(pgroup:ParticleGroup)
    Removes unused space in the particle arrays
    """
    ...
def particlesortyzwithcopy(*args):
    """
    particlesortyzwithcopy(pgroup:ParticleGroup,dy:real,dz:real,
                           ymmin:real,zmmin:real,ny:integer,nz:integer)
    Sorts particles via a full copy
    """
    ...
def particlesortxyzwithcopy(*args):
    """
    particlesortxyzwithcopy(pgroup:ParticleGroup,dx:real,dy:real,dz:real,
                            xmmin:real,ymmin:real,zmmin:real,
                            nx:integer,ny:integer,nz:integer)
    Sorts particles via a full copy
    """
    ...
def particlesortxyzwithcopynew(*args):
    """
    particlesortxyzwithcopynew(pgroup:ParticleGroup,dx:real,dy:real,dz:real,
                               xmmin:real,ymmin:real,zmmin:real,
                               nx:integer,ny:integer,nz:integer)
    Sorts particles via a partial copy
    """
    ...
def processlostpart(*args):
    """
    processlostpart(pgroup:ParticleGroup,is:integer,clearlostpart:integer,
                    time:real,zbeam:real)
    Processes lost particles (particles which have
    gaminv set to zero).
    """
    ...
def alotlostpart():
    """Allocate space for saving lost particles"""
    ...
def chcklostpart(*args):
    """
    chcklostpart(is:integer,nlower:integer,nhigher:integer)
    Make sure that there is enough space in the lost particle arrays for nlower
    new particles below and nhigher above the lost particles. Returns if
    there is already enough space above and below. If there is enough total
    space but not enough room above or below, the lost particles are shifted
    appropriately. If there is not enough space, add more to the arrays.
    Particle data is shifted appropriately.
    """
    ...
def checkparticlegroup(*args):
    """
    checkparticlegroup(pgroup:ParticleGroup,is:integer,
                       nlower:integer,nhigher:integer)
    Makes sure there is enough space for nn particles in
    the given particle group.
    """
    ...
def copygrouptogroup(*args):
    """
    copygrouptogroup(pgroupin:ParticleGroup,nn:integer,ii:integer,istart:integer,
                    pgroupout:ParticleGroup,it:integer)
    Copies particle data between groups
    """
    ...
def load1d(*args):
    """
    load1d(np:integer,x(np):real,nx:integer,n(0:nx):real,dx:real)
    Loads particles approximately into a 1-D distribution
    """
    ...
def load1drandom(*args):
    """
    load1drandom(np:integer,x(np):real,nx:integer,n(0:nx):real,dx:real)
    Loads particles approximately into a 1-D distribution using a random load with the x prefilled
    """
    ...
def load1dgeneratenorm(*args):
    """
    load1dgeneratenorm(nx:integer, n(0:nx):real, nnorm(0:nx):real, nintx(0:nx):real)
    Precalculates the normalized and integrated distribution
    """
    ...
def load1drandomwithnorm(*args):
    """
    load1drandomwithnorm(np:integer, x(np):real, nx:integer, nnorm(0:nx):real, nintx(0:nx):real, dx:real)
    Loads particles approximately into a 1-D distribution with x prefilled and norm precalculated
    """
    ...
def load2d(*args):
    """
    load2d(np:integer,x(np):real,y(np):real,nx:integer,ny:integer,n(0:nx,0:ny):real,dx:real,dy:real)
    Loads particles approximately into a 2-D distribution
    """
    ...
def load2dfast(*args):
    """
    load2dfast(np:integer,x(np):real,y(np):real,nx:integer,ny:integer,n(0:nx,0:ny):real,dx:real,dy:real,xmin:real,ymin:real)
    Faster method loading particles approximately into a 2-D distribution
    """
    ...
def shftpart(*args):
    """
    shftpart(pgroup:ParticleGroup,is:integer,ishft:integer)
    Moves particle data to end of species group.
    """
    ...
def copypart(*args):
    """
    copypart(pgroup:ParticleGroup,it:integer,nn:integer,ii:integer;istart:integer)
    Copies particle data from one location to another
    """
    ...
def wranf():
    """
    Returns a random number using the same routines used
    when generating particles.
    """
    ...
def seedranf(*args):
    """
    seedranf(x:real)
    Set the random number seed used to generate
    particles.
    """
    ...
def wrandom(*args):
    """
    wrandom(method:string,ii:integer,idig:integer,ifib1:integer,ifib2:integer)
    Returns random number using the given method
    """
    ...
def wrandomgauss(*args):
    """
    wrandomgauss(method:string,ii:integer,idig1:integer,idig2:integer,
                 ifib1:integer,ifib2:integer,lefficient:logical)
    Returns Gaussian random number using the given method
    """
    ...
def r2rev(*args):
    """
    r2rev(lastrev:real)
    bit reversed counter
    lastrev is `call by address', e.g. r2rev(&x)
    """
    ...
def rnrev(*args):
    """
    rnrev(i:integer,nbase:integer)
    i base `nbase' reversed.
    """
    ...
def rnrevarray(*args):
    """
    rnrevarray(n:integer,x(n):real,i:integer,nbase:integer)
    Fills an array with uniform digit reversed rand numbs
    """
    ...
def rnorm():
    """Gaussian random numbers."""
    ...
def rnormdig(*args):
    """
    rnormdig(i1,n,nbase1,nbase2,dx:real,x(n):real)
    Gaussian random numbers via digit reversed.
    """
    ...
def rm():
    """Pseudo-Gaussian random numbers (6 uniform nos.)."""
    ...
def rma(*args):
    """
    rma(a(n):real,n)
    rma(&a,n) gives n Pseudo-Gaussian rand numbers.
    """
    ...
def bessj0array(*args):
    """
    bessj0array(n:integer,x(n):real,j0(n):real)
    Fills and array with J0(x)
    """
    ...
def bessj1array(*args):
    """
    bessj1array(n:integer,x(n):real,j1(n):real)
    Fills and array with J1(x)
    """
    ...
def dsifa(*args):
    """
    dsifa(a:real,lda,n,kpvt,info)
    LINPACK matrix reduction routine # (in file UTIL.F)
    """
    ...
def dsidi(*args):
    """
    dsidi(a:real,lda,n,kpvt,det:real,inert,work:real,job:real)
    LINPACK matrix inverting routine # (in file UTIL.F)
    """
    ...
def dsisl(*args):
    """
    dsisl(a:real,lda,n,kpvt,b:real)
    LINPACK routine to solve a*x = b # (in file UTIL.F)
    """
    ...
def dvdfit(*args):
    """
    dvdfit(x:real,y:real,ndata:integer,ndatap:integer,a:real,
           basis:real,ma:integer,map:integer,u:real,w:real,v:real,tmp:real,
           tol:real,chisq:real)
    matrix linear least squares fit using an input singular value 
    decomposition of a basis matrix (in util.m)
    """
    ...
def dvdcmp(*args):
    """
    dvdcmp(a:real,m:integer,n:integer,mp:integer,np:integer,
           w:real,v:real,tmp:real)
    singular value decomposition of the matrix a (in util.m)
    """
    ...
def dvbksb(*args):
    """
    dvbksb(u:real,w:real,v:real,m:integer,n:integer,mp:integer,np:integer,
           b:real,x:real,tmp:real)
    singular value back-substitution routine for solution of matrix 
    problems (in util.m)
    """
    ...
def writarry(*args):
    """
    writarry(nn,arry:real,filename:string)
    write array to file
    """
    ...
def wtime():
    """returns current absolute CPU time"""
    ...
def wtimeon():
    """turns timer on"""
    ...
def wtimeoff():
    """returns time since last call to wtimeon or wtimeoff"""
    ...
def isdefmpiparallel():
    """
    checks if MPIPARALLEL was defined during
    compilation.
    """
    ...
def getbeamcom(*args):
    """
    getbeamcom(pgroup:ParticleGroup)
    Returns the center of mass in z of the beam calculated from the
    particles.
    """
    ...
def xparticleboundaries(*args):
    """
    xparticleboundaries(pgroup:ParticleGroup,js1:integer,js2:integer,
                        xmmax:real,xmmin:real,lcountaslost:logical,labs:logical,lrz:logical)
    Apply x, grid based boundary conditions
    """
    ...
def yparticleboundaries(*args):
    """
    yparticleboundaries(pgroup:ParticleGroup,js1:integer,js2:integer,
                        ymmax:real,ymmin:real,lcountaslost:logical,labs:logical,lrz:logical)
    Apply y, grid based boundary conditions
    """
    ...
def zparticleboundaries(*args):
    """
    zparticleboundaries(pgroup:ParticleGroup,js1:integer,js2:integer,
                        zmmax:real,zmmin:real,lcountaslost:logical)
    Apply z, grid based boundary conditions
    """
    ...
def particleboundarieswithdata(*args):
    """
    particleboundarieswithdata(n:integer,x:real,y:real,z:real,
                               ux:real,uy:real,uz:real,gaminv:real,
                               xmmin:real,xmmax:real,ymmin:real,ymmax:real,
                               zmmin:real,zmmax:real,zgrid:real,
                               pboundxy:integer,pbound0:integer,pboundnz:integer,
                               lrz:logical)
    Impose particle boundary conditions
    """
    ...
def partbndwithdata(*args):
    """
    partbndwithdata(n:integer,z(n):real,uz(n):real,gaminv(n):real,
                    zmmax:real,zmmin:real,zgrid:real,
                    pbound0:integer,pboundnz:integer)
    Impose particle boundary conditions along one axis
    """
    ...
def reorgparticles(*args):
    """
    reorgparticles(pgroup:ParticleGroup,
                   l4symtry:logical,l2symtry:logical,lrz:logical)
    Reorganizes particles for the parallel version
    """
    ...
def apply_simple_map(*args):
    """
    apply_simple_map(n,x(n):real,y(n):real,ux(n):real,uy(n):real,uz(n):real,
                     Mtx(2,2):real,Mty(2,2):real)
    applies simple linear map
    """
    ...
def apply_map(*args):
    """
    apply_map(n,x(n):real,y(n):real,z(n):real,ux(n):real,uy(n):real,uz(n):real,
                gaminv(n):real,Map(6,6):real,vbeam:real,gammabar:real)
    applies linear map
    """
    ...
def apply_linear_map(*args):
    """
    apply_linear_map(n,x(n):real,y(n):real,z(n):real,ux(n):real,uy(n):real,uz(n):real,
                     gaminv(n):real,vbeam:real,gammabar:real,
                     ax1:real,ax2:real,bx1:real,bx2:real,dx1:real,dx2:real,
                     dpx1:real,dpx2:real,Qx:real,xchrom:real,phasex:real,xtunechirp:real,
                     ay1:real,ay2:real,by1:real,by2:real,dy1:real,dy2:real,
                     dpy1:real,dpy2:real,Qy:real,ychrom:real,phasey:real,ytunechirp:real,
                     eta:real,omegaz:real,phz:real,zoffsetchirp:real)
    applies linear map
    """
    ...
def seteb_in_boosted_frame(*args):
    """
    seteb_in_boosted_frame(n,ex(n):real,ey(n):real,ez(n):real,
                             bx(n):real,by(n):real,bz(n):real,
                             uxf:real,uyf:real,uzf:real,gammaf:real)
    computes E and B fields in Lorentz boosted frame
    """
    ...
def nonzerorealarray(*args):
    """nonzerorealarray(array:real, narray:integer)"""
    ...
def printentering(*args):
    """printentering(subname:string, level:integer)"""
    ...
def printexiting(*args):
    """printexiting(subname:string, level:integer)"""
    ...
def semitransparent_disc(*args):
    """
    semitransparent_disc(dz:real)
    Randomly absorb particles passing through disc based on data in group
    SemiTransparentDisc. dz is the maximum distance traveled by particles
    in one time step.
    """
    ...
def gett(*args):
    """
    gett(is:integer,lrtheta:logical,
         l2symtry:logical,l4symtry:logical)
    get temperature for species is (r and theta temp. if lrtheta=true)
    """
    ...
def setregulartgrid(*args):
    """
    setregulartgrid(nx:integer,ny:integer,nz:integer,
                    xmin:real,xmax:real,ymin:real,
                    ymax:real,zmin:real,zmax:real,
                    dz:real,nzloc:integer,
                    lcollapse:logical,
                    lcorrel:logical,
                    lcrosscorrel:logical)
    Set slices regularly in z in a box delimited by (xmin,xmax,ymin,ymax,zmin,zmax).
    nzloc refers to the number of nodes of a lookup table for fast 
    localization of temperature slices. In general, set nzloc=w3d.nz.
    """
    ...
def impact_ion(*args):
    """
    impact_ion(is1:integer,is2:integer,nbp:real,w:real,
               shiftx:real,shifty:real,shiftz:real,
               deltax:real,deltay:real,deltaz:real,condid:integer)
    create particles of species is2 from impact of particles if species is1 
    nbp particles are created for each incident particle
    w: energy emitted particles (all in -Vz)
    We have
    xpemit = xpabsorb + shiftx + (wranf()-0.5)*deltax 
    ypemit = ypabsorb + shifty + (wranf()-0.5)*deltay 
    zpemit = zpabsorb + shiftz + (wranf()-0.5)*deltaz
    """
    ...
def chgparticlesdts(*args):
    """chgparticlesdts(pgroup:ParticleGroup)"""
    ...
def grdlocat(*args):
    """
    grdlocat(np:integer,xp:real,yp:real,npz:integer,zp:real,nzl:integer,nzlmax:integer,
                             nelemol:integer,io:integer,celemzs:real,celemze:real,celemid:integer,nelem:integer,elemlb:logical,
                             xxx:real,yyy:real,zzz:real,ttt:real,
                             zlmin:real,zlframe:real,dzli:real,bends:logical,linbend:logical,
                             cbendzs:real,cbendze:real,cbendrc:real,lslice:logical)
    """
    ...

class toperror(Exception): ...

def GridCrossing_MomentsType() -> _Forthon_GridCrossing_MomentsType:
    """Creates a new instance of fortran derived type GridCrossing_MomentsType"""
    ...
@type_check_only
class _Forthon_GridCrossing_MomentsType(_ForthonObject):
    """
    Forthon derived type of instances made by the `GridCrossing_MomentsType()` constructor.
    This class is for type checking only.
    """
    zmmingc: float
    """Grid crossing moments grid minimum in Z"""
    zmmaxgc: float
    """Grid crossing moments grid maximum in Z"""
    starttimegc: float
    """Starting time when grid crossing data is collected"""
    endtimegc: float
    """Ending time when grid crossing data is collected"""
    ntgc: int
    """Number of t points in z grid crossing moments grid"""
    nzgc: int
    """Number of z points in z grid crossing moments grid"""
    nszgc: int
    """
    Number of species z grid crossing moments data is
    calculated for. Defaults to zero, unless
    lspeciesmoments is true, then it defaults
    to top.ns.
    """
    dzgc: float
    """Grid crossing moments grid cell size"""
    lmoving_framegc: int
    """
    Flags whether the grid crossing moments grid
    moves with top.zbeam or not.
    """
    zbeamgc: float
    """Grid crossing moments grid location"""
    @property
    def jslistgc(self) -> NDArray[int64]: ...
    @jslistgc.setter
    def jslistgc(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """List of species that are diagnosed."""
        ...
    @property
    def pnumgc(self) -> NDArray[float64]: ...
    @pnumgc.setter
    def pnumgc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Number of particles at grid crossing moments"""
        ...
    @property
    def xbargc(self) -> NDArray[float64]: ...
    @xbargc.setter
    def xbargc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X bar at grid crossing moments"""
        ...
    @property
    def ybargc(self) -> NDArray[float64]: ...
    @ybargc.setter
    def ybargc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y bar at grid crossing moments"""
        ...
    @property
    def xsqbargc(self) -> NDArray[float64]: ...
    @xsqbargc.setter
    def xsqbargc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X**2 bar at grid crossing moments"""
        ...
    @property
    def ysqbargc(self) -> NDArray[float64]: ...
    @ysqbargc.setter
    def ysqbargc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y**2 bar at grid crossing moments"""
        ...
    @property
    def rprmsgc(self) -> NDArray[float64]: ...
    @rprmsgc.setter
    def rprmsgc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """R' rms at grid crossing moments"""
        ...
    @property
    def vxbargc(self) -> NDArray[float64]: ...
    @vxbargc.setter
    def vxbargc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vx bar at grid crossing moments"""
        ...
    @property
    def vybargc(self) -> NDArray[float64]: ...
    @vybargc.setter
    def vybargc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vy bar at grid crossing moments"""
        ...
    @property
    def vzbargc(self) -> NDArray[float64]: ...
    @vzbargc.setter
    def vzbargc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vz bar at grid crossing moments"""
        ...
    @property
    def vxsqbargc(self) -> NDArray[float64]: ...
    @vxsqbargc.setter
    def vxsqbargc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vx**2 bar at grid crossing moments"""
        ...
    @property
    def vysqbargc(self) -> NDArray[float64]: ...
    @vysqbargc.setter
    def vysqbargc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vy**2 bar at grid crossing moments"""
        ...
    @property
    def vzsqbargc(self) -> NDArray[float64]: ...
    @vzsqbargc.setter
    def vzsqbargc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vz**2 bar at grid crossing moments"""
        ...
    @property
    def xvxbargc(self) -> NDArray[float64]: ...
    @xvxbargc.setter
    def xvxbargc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """XVx bar at grid crossing moments"""
        ...
    @property
    def yvybargc(self) -> NDArray[float64]: ...
    @yvybargc.setter
    def yvybargc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """YVy bar at grid crossing moments"""
        ...
    @property
    def xmaxgc(self) -> NDArray[float64]: ...
    @xmaxgc.setter
    def xmaxgc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X max at grid crossing moments"""
        ...
    @property
    def ymaxgc(self) -> NDArray[float64]: ...
    @ymaxgc.setter
    def ymaxgc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y max at grid crossing moments"""
        ...
    @property
    def rmaxgc(self) -> NDArray[float64]: ...
    @rmaxgc.setter
    def rmaxgc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """R max at grid crossing moments"""
        ...

def ParticleGroup() -> _Forthon_ParticleGroup:
    """Creates a new instance of fortran derived type ParticleGroup"""
    ...
@type_check_only
class _Forthon_ParticleGroup(_ForthonObject):
    """
    Forthon derived type of instances made by the `ParticleGroup()` constructor.
    This class is for type checking only.
    """
    ns: int
    """Number of species"""
    npmax: int
    """Size of data arrays"""
    npid: int
    """number of columns for pid."""
    lebcancel_pusher: int
    """turns on/off cancellation of E+VxB within V push"""
    lebcancel: int
    """turns on/off cancellation of E+VxB before V push"""
    @property
    def sm(self) -> NDArray[float64]: ...
    @sm.setter
    def sm(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Species mass"""
        ...
    @property
    def sq(self) -> NDArray[float64]: ...
    @sq.setter
    def sq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Species charge"""
        ...
    @property
    def sw(self) -> NDArray[float64]: ...
    @sw.setter
    def sw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Species weight
        (real particles per simulation particles)
        """
        ...
    @property
    def ins(self) -> NDArray[int64]: ...
    @ins.setter
    def ins(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Index of first particle in species"""
        ...
    @property
    def nps(self) -> NDArray[int64]: ...
    @nps.setter
    def nps(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of particles in species"""
        ...
    @property
    def ipmax(self) -> NDArray[int64]: ...
    @ipmax.setter
    def ipmax(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Max extent within the arrays of each species"""
        ...
    @property
    def sid(self) -> NDArray[int64]: ...
    @sid.setter
    def sid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Global species index for each species"""
        ...
    @property
    def ndts(self) -> NDArray[int64]: ...
    @ndts.setter
    def ndts(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Stride for time step advance for each species"""
        ...
    @property
    def ldts(self) -> NDArray[int64]: ...
    @ldts.setter
    def ldts(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def lvdts(self) -> NDArray[int64]: ...
    @lvdts.setter
    def lvdts(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def iselfb(self) -> NDArray[int64]: ...
    @iselfb.setter
    def iselfb(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Group number for particles that are affected by
        their own magnetic field, using the 1/gamma**2
        approximation. The correction is not applied to
        group number -1.
        """
        ...
    @property
    def fselfb(self) -> NDArray[float64]: ...
    @fselfb.setter
    def fselfb(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """The scaling factor, vz."""
        ...
    @property
    def l_maps(self) -> NDArray[int64]: ...
    @l_maps.setter
    def l_maps(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def dtscale(self) -> NDArray[float64]: ...
    @dtscale.setter
    def dtscale(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor applied to time step size for each
        species. Only makes sense in steaday and and
        transverse slice modes.
        """
        ...
    @property
    def limplicit(self) -> NDArray[int64]: ...
    @limplicit.setter
    def limplicit(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flags implicit particle species"""
        ...
    @property
    def iimplicit(self) -> NDArray[int64]: ...
    @iimplicit.setter
    def iimplicit(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Group number for implicit particles"""
        ...
    @property
    def ldoadvance(self) -> NDArray[int64]: ...
    @ldoadvance.setter
    def ldoadvance(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flags whether particles are time advanced"""
        ...
    @property
    def ldodepos(self) -> NDArray[int64]: ...
    @ldodepos.setter
    def ldodepos(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flags whether particles deposit charge/currents on grid"""
        ...
    @property
    def lboundaries(self) -> NDArray[int64]: ...
    @lboundaries.setter
    def lboundaries(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flags whether boundary conditions need to be applied"""
        ...
    @property
    def lparaxial(self) -> NDArray[int64]: ...
    @lparaxial.setter
    def lparaxial(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flags to turn on/off paraxial approximation"""
        ...
    @property
    def zshift(self) -> NDArray[float64]: ...
    @zshift.setter
    def zshift(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def gamma_ebcancel_max(self) -> NDArray[float64]: ...
    @gamma_ebcancel_max.setter
    def gamma_ebcancel_max(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """maximum value allowed for ExB cancellation"""
        ...
    @property
    def gaminv(self) -> NDArray[float64]: ...
    @gaminv.setter
    def gaminv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """inverse relativistic gamma factor"""
        ...
    @property
    def xp(self) -> NDArray[float64]: ...
    @xp.setter
    def xp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X-positions of particles"""
        ...
    @property
    def yp(self) -> NDArray[float64]: ...
    @yp.setter
    def yp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y-positions of particles"""
        ...
    @property
    def zp(self) -> NDArray[float64]: ...
    @zp.setter
    def zp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z-positions of particles"""
        ...
    @property
    def uxp(self) -> NDArray[float64]: ...
    @uxp.setter
    def uxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """gamma * X-velocities of particles"""
        ...
    @property
    def uyp(self) -> NDArray[float64]: ...
    @uyp.setter
    def uyp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """gamma * Y-velocities of particles"""
        ...
    @property
    def uzp(self) -> NDArray[float64]: ...
    @uzp.setter
    def uzp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """gamma * Z-velocities of particles"""
        ...
    @property
    def ex(self) -> NDArray[float64]: ...
    @ex.setter
    def ex(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ex of particles"""
        ...
    @property
    def ey(self) -> NDArray[float64]: ...
    @ey.setter
    def ey(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ey of particles"""
        ...
    @property
    def ez(self) -> NDArray[float64]: ...
    @ez.setter
    def ez(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ez of particles"""
        ...
    @property
    def bx(self) -> NDArray[float64]: ...
    @bx.setter
    def bx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Bx of particles"""
        ...
    @property
    def by(self) -> NDArray[float64]: ...
    @by.setter
    def by(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """By of particles"""
        ...
    @property
    def bz(self) -> NDArray[float64]: ...
    @bz.setter
    def bz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Bz of particles"""
        ...
    @property
    def pid(self) -> NDArray[float64]: ...
    @pid.setter
    def pid(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Particle ID - used for various purposes"""
        ...

def Decomposition() -> _Forthon_Decomposition:
    """Creates a new instance of fortran derived type Decomposition"""
    ...
@type_check_only
class _Forthon_Decomposition(_ForthonObject):
    """
    Forthon derived type of instances made by the `Decomposition()` constructor.
    This class is for type checking only.
    """
    my_index: int
    """Processor number"""
    nxglobal: int
    """Global number of grid cells along x"""
    nyglobal: int
    """Global number of grid cells along y"""
    nzglobal: int
    """Global number of grid cells along z"""
    ixproc: int
    """Processor indices for x decomposition"""
    iyproc: int
    """Processor indices for y decomposition"""
    izproc: int
    """Processor indices for z decomposition"""
    nxprocs: int
    """Numbers of processors for x decomposition"""
    nyprocs: int
    """Numbers of processors for y decomposition"""
    nzprocs: int
    """Numbers of processors for z decomposition"""
    mpi_comm: int
    """MPI communicator for all participating processes"""
    mpi_comm_x: int
    """MPI communicator grouping processors along the x axis."""
    mpi_comm_y: int
    """MPI communicator grouping processors along the y axis."""
    mpi_comm_z: int
    """MPI communicator grouping processors along the z axis."""
    @property
    def iprocgrid(self) -> NDArray[int64]: ...
    @iprocgrid.setter
    def iprocgrid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Processor grid indices for (x,y,z) decomposition"""
        ...
    @property
    def nprocgrid(self) -> NDArray[int64]: ...
    @nprocgrid.setter
    def nprocgrid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of processors for (x,y,z) decomposition"""
        ...
    @property
    def ix(self) -> NDArray[int64]: ...
    @ix.setter
    def ix(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Starting x indices for the decomposition"""
        ...
    @property
    def nx(self) -> NDArray[int64]: ...
    @nx.setter
    def nx(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of x cells for the decomposition"""
        ...
    @property
    def xmin(self) -> NDArray[float64]: ...
    @xmin.setter
    def xmin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Minimum x location for the decomposition"""
        ...
    @property
    def xmax(self) -> NDArray[float64]: ...
    @xmax.setter
    def xmax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Maximum x location for the decomposition"""
        ...
    @property
    def iy(self) -> NDArray[int64]: ...
    @iy.setter
    def iy(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Starting y indices for the decomposition"""
        ...
    @property
    def ny(self) -> NDArray[int64]: ...
    @ny.setter
    def ny(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of y cells for the decomposition"""
        ...
    @property
    def ymin(self) -> NDArray[float64]: ...
    @ymin.setter
    def ymin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Minimum y location for the decomposition"""
        ...
    @property
    def ymax(self) -> NDArray[float64]: ...
    @ymax.setter
    def ymax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Maximum y location for the decomposition"""
        ...
    @property
    def iz(self) -> NDArray[int64]: ...
    @iz.setter
    def iz(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Starting z indices for the decomposition"""
        ...
    @property
    def nz(self) -> NDArray[int64]: ...
    @nz.setter
    def nz(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of z cells for the decomposition"""
        ...
    @property
    def zmin(self) -> NDArray[float64]: ...
    @zmin.setter
    def zmin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Minimum z location for the decomposition"""
        ...
    @property
    def zmax(self) -> NDArray[float64]: ...
    @zmax.setter
    def zmax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Maximum z location for the decomposition"""
        ...
    @property
    def mpistatex(self) -> NDArray[int64]: ...
    @mpistatex.setter
    def mpistatex(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Current state, whether or not using mpi"""
        ...
    @property
    def mpistatey(self) -> NDArray[int64]: ...
    @mpistatey.setter
    def mpistatey(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Current state, whether or not using mpi"""
        ...
    @property
    def mpistatez(self) -> NDArray[int64]: ...
    @mpistatez.setter
    def mpistatez(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Current state, whether or not using mpi"""
        ...

@type_check_only
class _Forthon_top(_ForthonObject):
    """
    Forthon type of the singleton object `top`.
    This class is for type checking only.
    """
    wordsize: int
    """Wordsize on current machine--used in bas.wrp"""
    largepos: float
    """Large positive number"""
    smallpos: float
    """Small positive number"""
    nparpgrp: int
    """
    Number of particles per group. Effects
    size of temporaries and cache use.
    """
    dirichlet: int
    """constant for boundary condition (constant potential)"""
    neumann: int
    """constant for boundary condition (derivative = 0)"""
    periodic: int
    """constant for boundary condition"""
    openbc: int
    """constant for boundary condition"""
    absorb: int
    """constant for particle absorption at boundaries"""
    reflect: int
    """constant for particle reflection at boundaries"""
    debug: int
    """When true, extensive debugging is done."""
    tracelevel: int
    """Sets level of tracing output. Higher is more output."""
    indentlevel: int
    """Identation level for trace"""
    starttime: float
    """CPU start time (in seconds)"""
    starttimedump: float
    """CPU start time (in seconds)"""
    gentime: float
    """CPU for generate (in seconds)"""
    steptime: float
    """Total CPU run time minus gentime (in seconds)"""
    plottime: float
    """Time making automatic plots (in seconds)"""
    momentstime: float
    """Time to calculate the moments (in seconds)"""
    fstime: float
    """
    Time to do the field solve, including beforefs and
    afterfs (in seconds)
    """
    lrtime: float
    """
    Time to load rho, including the before and after
    load rho controllers (in seconds)
    """
    latticetime: float
    """Time to apply the fields from the lattice"""
    deposetime: float
    """Time to depose the fields rho and J (EM PIC)"""
    gathertime: float
    """Time to gather the fields E and B (EM PIC)"""
    dumptime: float
    """
    Time to do the data dumps, using the dump command
    (in seconds)
    """
    temperaturestime: float
    """Time to calculate the temperatures (in seconds)"""
    aion: float
    """A, atomic mass, of ion"""
    a0: float
    """Initial beam width in x"""
    ap0: float
    """Initial beam envelope vx/vz"""
    b0: float
    """Initial beam width in y"""
    bp0: float
    """Initial beam envelope vy/vz"""
    x0: float
    """Initial beam centroid in x"""
    xp0: float
    """Initial beam centroid vx/vz"""
    y0: float
    """Initial beam centroid in y"""
    yp0: float
    """Initial beam centroid vy/vz"""
    xx0: float
    """
    Initial average value of xx
    w.r.t. the beam centroid
    """
    xxp0: float
    """
    Initial average value of xx'
    w.r.t. the beam centroid
    """
    xpxp0: float
    """
    Initial average value of x'x'
    w.r.t. the beam centroid
    """
    yy0: float
    """
    Initial average value of yy
    w.r.t. the beam centroid
    """
    yyp0: float
    """
    Initial average value of yy'
    w.r.t. the beam centroid
    """
    ypyp0: float
    """
    Initial average value of y'y'
    w.r.t. the beam centroid
    """
    xy0: float
    """
    Initial average value of xy
    w.r.t. the beam centroid
    """
    xpy0: float
    """
    Initial average value of x'y
    w.r.t. the beam centroid
    """
    xyp0: float
    """
    Initial average value of xy'
    w.r.t. the beam centroid
    """
    xpyp0: float
    """
    Initial average value of x'y'
    w.r.t. the beam centroid
    """
    bph0: float
    """Initial transverse beam tilt angle"""
    tunelen: float
    """Length for tune calc (lattice per.)"""
    dedr: float
    """
    Uniform focusing 
    radial Electric field gradient
    """
    dexdx: float
    """
    Uniform focusing X-Electric field 
    gradient (dE_x/dx)
    """
    deydy: float
    """
    Unifrom focusing Y-Electric field 
    gradient (dE_y/dy)
    """
    dbdr: float
    """Uniform focusing B-field gradient"""
    dbxdy: float
    """
    Uniform focusing X-Magnetic field 
    gradient (-dB_x/dy)
    """
    dbydx: float
    """
    Unifrom focusing Y-Magnetic field 
    gradient (dB_y/dx)
    """
    ekin: float
    """
    Input beam kinetic energy
    (in volts)
    """
    emit: float
    """Perp Emittance of beam (rms-edge)"""
    emitx: float
    """
    X-Emittance of beam (rms-edge)
    auto-set to emit, if zero
    """
    emity: float
    """
    Y-Emittance of beam (rms-edge)
    auto-set to emit, if zero
    """
    emitn: float
    """Normalized perp emittance of beam"""
    emitnx: float
    """
    Normalized X-emittance of beam 
    auto-set to emitn, if zero
    """
    emitny: float
    """
    Normalized Y-emittance of beam
    auto-set to emitn, if zero
    """
    ibeam: float
    """
    Input beam current magnitude
    (the sign is ignored)
    """
    zion: float
    """Z, charge state, of ion"""
    straight: float
    """Fraction of beam that isn't cigar"""
    emitlong: float
    """Longitudinal emittance"""
    eears: float
    """Cigar Eears multiplier / switch"""
    gfactor: float
    """Geometric factor (is set if 0)"""
    rwall: float
    """Effective wall radius"""
    gammabar: float
    """Relativistic gamma factor"""
    vbeam: float
    """Beam speed: use 0 if ekin sets it"""
    gammabar_lab: float
    """Relativistic gamma factor"""
    vbeam_lab: float
    """Beam speed: use 0 if ekin sets it"""
    lrelativ: int
    """Flag for relativity"""
    pi: float
    """Pi"""
    amu: float
    """Atomic Mass Unit"""
    clight: float
    """Speed of light in vacuum (exact)"""
    echarge: float
    """Proton charge"""
    emass: float
    """Electron mass"""
    eps0: float
    """Permittivity of free space"""
    euler: float
    """Euler-Masceroni constant"""
    jperev: float
    """
    Conversion factor, Joules per eV
    Set to echarge in derivqty
    """
    mu0: float
    """Permeability of free space"""
    boltzmann: float
    """Boltzmann's constant"""
    avogadro: float
    """Avogadro's Number"""
    planck: float
    """Planck's constant"""
    fuz: float
    """for integer-real comparisons"""
    numframe: int
    """current frame number for frame index"""
    lresetlat: int
    """
    When true, setlatt will call resetlat.
    This should be set to true whenever changes
    in the lattice are made, such as adding new
    elements.
    """
    zlatperi: float
    """Periodicity length of lattice"""
    zlatstrt: float
    """Z of lattice start (added to element z's)"""
    zlatbuffer: float
    """
    Buffer added to element lengths so nearby
    elements are considered overlapping.
    """
    acclzstt: float
    """Z where accl gaps start"""
    acclbeamframe: float
    """
    Location in beam frame where gap accelerates
    the beam frame.
    """
    lacclzl: int
    """When true, accelerating gaps are zero length"""
    iqerr: int
    """
    index of first quad for which a position error
    is stored in qoffx,y
    """
    qerrxrms: float
    """rms x position error of quads that have errors"""
    qerryrms: float
    """rms y position error of quads that have errors"""
    ndrft: int
    """No. of drift elements in lattice"""
    nbend: int
    """No. of bend elements in lattice"""
    ndipo: int
    """No. of dipole elements in lattice"""
    nquad: int
    """No. of quadrupole elements in lattice"""
    ntquad: int
    """No. data points for time dependent quad fields"""
    nsext: int
    """No. of sextupole elements in lattice"""
    nhele: int
    """No. of hard-edge multipole elements in lattice"""
    nhmlt: int
    """No. of h.e. multipoles in each h.e. element"""
    nqerr: int
    """
    No. of quad elements for which error
    data is stored
    """
    naccl: int
    """No. of accelerator elements in lattice"""
    ntaccl: int
    """No. times for which the gap field is stored in acclet"""
    nemlt: int
    """No. of electric multipole elements in lattice"""
    nmmlt: int
    """No. of magnetic multipole elements in lattice"""
    neerr: int
    """
    No. of electric mult elements for which error
    data is stored
    """
    nmerr: int
    """
    No. of magnetic mult elements for which error
    data is stored
    """
    negrd: int
    """No. of elements with E field on a 3-D grid"""
    nbgrd: int
    """No. of elements with B field on a 3-D grid"""
    npgrd: int
    """No. of elements with potential on a 3-D grid"""
    nbsqgrad: int
    """No. of elements with grad B^2 field on a 3-D grid"""
    nlmap: int
    """No. of linear maps elements in lattice"""
    npyelem: int
    """No. of python defined elements"""
    lmapfillz: int
    """Flag for completing z-push after application of linear map"""
    drfts: int
    """Flag for existence of drfts (auto set)"""
    bends: int
    """Flag for existence of bends (auto set)"""
    dipos: int
    """Flag for existence of dipos (auto set)"""
    quads: int
    """Flag for existence of quads (auto set)"""
    sexts: int
    """Flag for existence of sexts (auto set)"""
    heles: int
    """Flag for exist. of hard-edge mults (auto set)"""
    accls: int
    """Flag for existence of accel (auto set)"""
    emlts: int
    """Flag for existence of emlts (auto set)"""
    mmlts: int
    """Flag for existence of mmlts (auto set)"""
    egrds: int
    """Flag for existence of egrds (auto set)"""
    bgrds: int
    """Flag for existence of bgrds (auto set)"""
    pgrds: int
    """Flag for existence of pgrds (auto set)"""
    bsqgrads: int
    """Flag for existence of bsqgrads (auto set)"""
    lmaps: int
    """Flag for existence of linear maps (auto set)"""
    pyelems: int
    """Flag for existence of python elements (auto set)"""
    diposet: int
    """Auto-set dipoles from bend locations and radii"""
    ldipocond: int
    """
    Auto generate flat dipole plates from the
    dipole parameters
    """
    nemltsets: int
    """Number of different electrostatic data sets"""
    nesmult: int
    """Number of electrostatic multipoles"""
    nzemltmax: int
    """Maximum number of multipole Z data points"""
    nmmltsets: int
    """Number of magnetostatic multipole data sets"""
    nmsmult: int
    """Number of magnetostatic multipoles"""
    nzmmltmax: int
    """Maximum number of multipole Z data points"""
    egrdnx: int
    """Number of X cells"""
    egrdny: int
    """Number of Y cells"""
    egrdnz: int
    """Number of Z cells"""
    egrdns: int
    """Number of data sets"""
    egrdnc: int
    """Number of components stored in egrd"""
    egrdnp: int
    """Number of extra data components stored in egrd"""
    bgrdnx: int
    """Number of X cells"""
    bgrdny: int
    """Number of Y cells"""
    bgrdnz: int
    """Number of Z cells"""
    bgrdns: int
    """Number of data sets"""
    bgrdnc: int
    """Number of components stored in bgrd"""
    bsqgradnx: int
    """Number of X cells"""
    bsqgradny: int
    """Number of Y cells"""
    bsqgradnz: int
    """Number of Z cells"""
    bsqgradns: int
    """Number of data sets"""
    bsqgradnc: int
    """Number of components stored in bsqgrad"""
    bsqgradntemp: int
    """
    Number of temporary components stored for
    automatic calculation of grad B dot B
    """
    pgrdnx: int
    """Number of X cells"""
    pgrdny: int
    """Number of Y cells"""
    pgrdnz: int
    """Number of Z cells"""
    pgrdns: int
    """Number of data sets"""
    nppyelemmax: int
    """Max number of positions where pyelem field is to be calculated"""
    nppyelem: int
    """Number of positions where pyelem field is to be calculated"""
    dzl: float
    """LatticeInternal mesh grid cell size"""
    dzli: float
    """LatticeInternal grid cell size inverse"""
    zlframe: float
    """Location of LatticeInternal frame"""
    zltime: float
    """Time of LatticeInternal frame"""
    zlmin: float
    """LatticeInternal mesh maximum in z"""
    zlmax: float
    """LatticeInternal mesh minimum in z"""
    nzl: int
    """Number of LatticeInternal points"""
    nzlmax: int
    """Length of LatticeInternal arrays"""
    ndrftol: int
    """Maximum level of overlapping drft elements"""
    nbendol: int
    """Maximum level of overlapping bend elements"""
    ndipool: int
    """Maximum level of overlapping dipo elements"""
    nquadol: int
    """Maximum level of overlapping quad elements"""
    nsextol: int
    """Maximum level of overlapping sext elements"""
    nheleol: int
    """Maximum level of overlapping hele elements"""
    nemltol: int
    """Maximum level of overlapping emlt elements"""
    nmmltol: int
    """Maximum level of overlapping mmlt elements"""
    nacclol: int
    """Maximum level of overlapping accl elements"""
    negrdol: int
    """Maximum level of overlapping egrd elements"""
    nbgrdol: int
    """Maximum level of overlapping bgrd elements"""
    npgrdol: int
    """Maximum level of overlapping pgrd elements"""
    nbsqgradol: int
    """Maximum level of overlapping bsqgrad elements"""
    nlmapol: int
    """Maximum level of overlapping lmap elements"""
    npyelemol: int
    """Maximum level of overlapping pyelem elements"""
    linbend: int
    """Flag for when bend element in mesh"""
    maxcalls: int
    """Total number of calls requested within this STEP or RUN"""
    ncall: int
    """Number of this call within the current STEP or RUN"""
    xplmin: float
    """Minimum x for plots; if 0, pkgs should set"""
    xplmax: float
    """Maximum x for plots; if 0, pkgs should set"""
    yplmin: float
    """Minimum y for plots; if 0, pkgs should set"""
    yplmax: float
    """Maximum y for plots; if 0, pkgs should set"""
    zplmin: float
    """Minimum z for plots; if 0, pkgs should set"""
    zplmax: float
    """Maximum z for plots; if 0, pkgs should set"""
    xpplmin: float
    """Minimum x' for plots"""
    xpplmax: float
    """Maximum x' for plots"""
    ypplmin: float
    """Minimum y' for plots"""
    ypplmax: float
    """Maximum y' for plots"""
    vzrng: float
    """Percent range of vz for plots; if 0, autoset"""
    vzshift: float
    """Shift of vz for plots"""
    eplmin: float
    """Minimun E, for E field plots"""
    eplmax: float
    """Maximun E, for E field plots"""
    rhoplmin: float
    """Minimun rho, for rho plots"""
    rhoplmax: float
    """Maximun rho, for rho plots"""
    epsplfac: float
    """Factor used in plot limits of epsx and y"""
    xxpslope: float
    """Slope removed from phase space plots"""
    phiplmin: float
    """Min phi for on axis plots;both zero-autoscale"""
    phiplmax: float
    """Max phi for on axis plots;both zero-autoscale"""
    ifzmmnt: int
    """
    specifies z moments calculation (0:none, 1:global moments only,
    2:full z moments(with extrapolation and linear weighting))
    """
    lspeciesmoments: int
    """
    When true, the various moments are calculated separately for each
    species, as well as for all of the species combined. The species list
    will be the last index in the moments arrays, with the last element
    being all species combined.
    """
    laccumulate_zmoments: int
    """
    When true, zmoments are accumulated over multiple time steps. Note that
    then the routines which initially zero the arrays and which finish the
    calculation must be called by hand.
    """
    nhist: int
    """Interval between timesteps at which history data is saved"""
    nskipcol: int
    """number of particles to skip in color plots"""
    nstepcol: int
    """number of sweeps to plots colot plots"""
    ncolor: int
    """number of colors in color plots"""
    iscolor: int
    """starting color number in color plots"""
    lprntpara: int
    """When true print output parameters at start"""
    loneliner: int
    """
    When true, calls interpreter function 'oneliner'
    otherwise calls fortran function oneliner.
    """
    lpsplots: int
    """
    When true, the compiled psplots calls the
    interpreter function 'psplots' with the
    appropriate arguments and then returns.
    """
    lonedplts: int
    """
    When true, the compiled onedplts calls the
    interpreter function 'onedplts' with the
    appropriate arguments and then returns.
    """
    never: int
    """Allows 0 to be used in the interpreter"""
    seldom: int
    """Allows 1 to be used in the interpreter"""
    always: int
    """Allows 2 to be used in the interpreter"""
    ipzx4: int
    """X vs Z ywindows"""
    ipzy4: int
    """Y vs Z xwindows"""
    ipzxp4: int
    """XP vs Z ywindows"""
    ipzyp4: int
    """YP vs Z xwindows"""
    ipzvz4: int
    """VZ vs Z rwindows"""
    ipxy4: int
    """Y vs X zwindows"""
    ipxxp4: int
    """XP vs X zwindows"""
    ipyyp4: int
    """YP vs Y zwindows"""
    ipxpyp4: int
    """YP vs XP zwindow"""
    ipcurr: int
    """Current vs. z"""
    ipegap: int
    """0 Ez (smeared model) vs. z"""
    iplchg: int
    """Line charge vs. z"""
    ipvzofz: int
    """Axial velocity vs. z"""
    ipezax: int
    """Ez on axis vs. z"""
    ipphiax: int
    """Potential on axis vs. z"""
    iprhoax: int
    """Charge density on axis vs. z"""
    ipzxyco: int
    """X vs Z and Y vs Z on one page ... in color, skip NSKIPCOL particles"""
    ipzvzco: int
    """VZ vs Z in color, skip NSKIPCOL particles"""
    cgap: float
    """Capacitance of an individual gap"""
    lgap: float
    """Inductance of an individual gap"""
    rgap: float
    """Resistance of an individual gap"""
    zsgap: float
    """Axial separation of gap centers"""
    ifgap: int
    """turns gaps on or off"""
    dt: float
    """Timestep size"""
    tstop: float
    """Time at which run will stop"""
    zstop: float
    """Z location at which run will stop"""
    bx0: float
    """Uniform B field in x"""
    by0: float
    """Uniform B field in y"""
    bz0: float
    """Uniform axial 'guide' B field"""
    ex0: float
    """Uniform E field in x"""
    ey0: float
    """Uniform E field in y"""
    ez0: float
    """Uniform E field in z"""
    vbeamfrm: float
    """Velocity of the beam frame. Normally the same as vbeam."""
    boost_gamma: float
    """gamma of boosted frame"""
    boost_z0: float
    """
    z in boosted frame of z=0 in lab frame at time t=0
    it is assumed that t=0 in both frames at initialization
    """
    allspecl: int
    """flag for making all time steps 'special' ones"""
    nonespecl: int
    """flag for making no time steps 'special' ones"""
    laccumulate_rho: int
    """
    When true, rho is accumulated over multiple time steps. (i.e. it is not
    zeroed each time step before the deposition.)
    """
    lfinalize_rho: int
    """
    When true, after each step the boundary conditions and parallel
    communication of rho is done
    """
    idadt: int
    """sets calculation of e=-dA/dt; 1=>dA/dt=(A-Aold)/dt; 2=> dA/dt=vframe*dA/dz"""
    zgridaprv: float
    """z of grid at time of previous calculation of A"""
    periinz: int
    """Specifies whether or not there is periodicity in z"""
    stickyz: int
    """Specifies whether or not there are sticky walls in z"""
    stickyxy: int
    """Specifies whether or not there are sticky walls in x and y"""
    pbound0: int
    """
    boundary condition for particles at iz = 0 (absorb/dirichlet: absorption, 
    reflect/neumann: reflection, periodic: periodicity)
    """
    pboundnz: int
    """
    boundary condition for particles at iz = nz (absorb/dirichlet: absorption, 
    reflect/neumann: reflection, periodic: periodicity)
    """
    pboundxy: int
    """
    boundary condition for particles at x and y (absorb/dirichlet: absorption, 
    reflect/neumann: reflection, periodic: periodicity)
    """
    ibpush: int
    """Specifies type of B-advance: 0-none, 1-fast, 2-with tan(alpha)/alpha"""
    ifeears: int
    """Specifies type of Eears: 0-none, 1-linear, 2-Ezax"""
    fstype: int
    """
    Specifies type of field solve. Note that this should only be set for some
    special cases. For example, set to -1 to turn off all field solvers.
    In 3-D, set to 7 to switch to the built in multigrid solver. When setting
    w3d.solvergeom to be RZ, XZ, or Zgeom, it is autoset. When using
    registersolver it is autoset. When using RealBoundaries, it is autoset. 
    -1: none
    0: sine-sine-periodic FFT (the default),
    1: 8-fold symmetric capacity matrix in kz space,
    2: capacity matrix for quadrupoles,
    3: (not used)
    4: 2d sine-sine FFT + tridiag in z, this is somewhat faster than
    the FFT solver but has Dirichlet boundaries in z,
    5: general capacity matrix in kz space, this is a special purpose solver
    and should only be used with good reason,
    6: general capacity matrix, this is a special purpose solver
    and should only be used with good reason,
    7: multigrid solver,
    8: parallel solver (in development, don't use),
    9: parallel solver (in development, don't use),
    10: RZ multigrid solver (autoset using solvergeom)
    11: Chombo AMR/multigrid solver (in development, don't use),
    12: Use field solver registered in python (autoset by registersolver)
    13: 3d multigrid with Boltzmann electrons (autoset when
    electrontemperature is set)
    """
    bfstype: int
    """
    Specifies type of field solver to use to calculate the B fields
    -1: none
    0:sine-sine-periodic FFT,
    4: 2d sine-sine FFT + tridiag in z,
    7: multigrid solver,
    12: Use field solver registered in python
    """
    ztransformtype: int
    """
    Specifies the type of z transform
    0: periodic FFT
    1: tridiagonal matrix solve
    """
    itdump: int
    """Restart dump interval"""
    nt: int
    """Number of timesteps to run"""
    lgridqnt: int
    """
    When true, zgrid is always an integer number of dz's nearest zbeam,
    zgrid = int(zbeam/dz+.5)*dz, and so zgrid quantized number of dz's.
    When false, zgrid is always equal to zbeam.
    """
    lbeamcom: int
    """When true, zbeam follows the beam center of mass (minus zbeamcomoffset)."""
    zbeamcomoffset: float
    """Offset of zbeam relative to the beam center of mass when lbeamcom is true."""
    lbeamcomforwardonly: int
    """
    When true, with lbeamcom, the beam frame will only move forward,
    ignoring any backward motion of the center of mass.
    """
    relativity: int
    """
    Level of relativitistic corrections.
    1: scale transverse self E-field by 1/gamma**2
    """
    lcallfetchb: int
    """When true, the fetchb routine is called during the time step"""
    clearlostpart: int
    """
    When 0, do not clear lost particles, when 1, swap lost particles with
    ones at the end of the array (much faster), when 2, shift particles down to
    fill in the gaps (much slower), when 3, shift particles up to fill in the
    gaps (also much slower)
    """
    courantmin: float
    """minimum fraction of particle courant condition under which particle time step is multiplied by two"""
    courantmax: float
    """maximum fraction of particle courant condition above which particle time step is divided by two"""
    defieldmax: float
    """maximum fraction of electric field change in last time step allowed"""
    dbfieldmax: float
    """maximum fraction of magnetic field change in last time step allowed"""
    ns: int
    """Number of species"""
    vtilt: float
    """
    Velocity tilt, vz = vbeam*[1+vtilt*(zmid-z)/(zimax-zimin)]
    thus deltav/vbeam = vtilt
    """
    vthperp: float
    """Input transverse thermal velocity (rms)."""
    vthz: float
    """
    Input z thermal velocity (rms). Fix old decks with vthz=vtz/2 if cigar.
    Old variable vtz used to be vz_max-vz_bar for cigars which use flat f(vz).
    """
    zimax: float
    """Maximum initial z of beam"""
    zimin: float
    """Minimum initial z of beam"""
    vzperlam: float
    """Wave length of sinusoidal perturbation in vz"""
    vzperamp: float
    """Amplitude of sinusoidal perturbation in vz"""
    vzperphs: float
    """Phase of sinusoidal perturbation in vz"""
    prwall: float
    """
    Optional radius of cylindrical wall that absorbs particles
    When zero, uses largest cylinder that fits in grid
    """
    prwallx: float
    """X location of the center of the cylindrical wall that absorbs particles"""
    prwally: float
    """Y location of the center of the cylindrical wall that absorbs particles"""
    prwelip: float
    """Ellipticity of cylindrical wall (ay = prwelip*ax)"""
    np_pert: int
    """Number of particles in a perturbation to the main distribution."""
    pertz_den: float
    """Ratio of peak perturbation density to peak density of main distribution."""
    pertz_ctr: float
    """Center of perturbation."""
    pertz_len: float
    """Length of perturbation."""
    pertz_strgt: float
    """Fraction of perturbation in straight section beween parabolic end caps."""
    randoffset: int
    """Offset added to quiet start random seeds."""
    inject: int
    """
    Type of injection, (0: turned off,
    1: constant current,
    2: space-charge limited (Child-Langmuir),
    3: space-charge limited (Gauss's law)),
    4: Richardson-Dushman thermionic emission
    5: mixed Richardson-Dushman thermionic and space-charge limited emission
    6: user specified emission distribution
    7: Taylor-Langmuir ionic emission
    8: mixed Taylor-Langmuir ionic and space-charge limited emission
    """
    inj_param: float
    """
    Relaxation parameter for inject. Mainly used
    for Egun iterative mode - set to 1 for time
    dependent injection, 0 for steady-state injection.
    """
    injdatapid: int
    """pid index for injection information for particles"""
    ninject: int
    """Number of injection sources"""
    leninjct: float
    """Length of region into which partcls are injected"""
    lvinject: int
    """
    Sets whether injection source is included
    in field solve
    """
    npinject: int
    """Number of particles to inject each step"""
    npinjected: int
    """Number of particles injected each step"""
    injctspc: int
    """Extra space added to particle arrays"""
    injctcnt: int
    """Count for random number generators"""
    inj_nsmooth: int
    """
    Number of smoothing iterations to do on the
    E field in front of the emitting surface.
    """
    linj_spherical: int
    """
    Flags whether or not to include the
    spherical correction term in the Child-Langmuir
    current.
    """
    linj_enormcl: int
    """
    Flags whether or not the normal E field
    near the emitting surface is varies as z**(1/3)
    as in the Child-Langmuir solution or is uniform.
    """
    linj_eperp: int
    """
    Flags whether or not to include the tangential
    electric field near the emitting surface.
    """
    linj_efromgrid: int
    """
    When true, the special calculation of the
    E field from the virtual surface is skipped
    and the field from the full field grid is
    used. It is not recommended that this flag
    be set.
    """
    linj_rectangle: int
    """
    Flags whether injection is over a
    rectangular region and not elliptical
    """
    linj_includebz0: int
    """
    Include the solenoidal field bz0, giving
    the particles a vtheta corresponding to the
    Larmor frequency
    """
    l_inj_along_B: int
    """
    When true, the initial velocity of the
    injected particles is rotated to be
    parallel to the local B field.
    """
    tinject: int
    ntinj: int
    """Number of transverse emitting surfaces."""
    nztmax: int
    """
    Maximum length (in z grid cells) of
    transverse injection surfaces
    """
    nttinjmax: int
    """Max number of trasnversely injected particles"""
    currdens: float
    """Current density at center of beam"""
    chrgdens: float
    """Charge density at center of beam"""
    numbdens: float
    """Number density of real particles"""
    omegap: float
    """Plasma frequency"""
    omegapdt: float
    """Plasma frequency times dt"""
    omegaptq: float
    """Plasma frequency times quad period"""
    taup: float
    """Plasma period (2pi/omegap)"""
    vthx: float
    """Transverse X-thermal velocity"""
    vthy: float
    """Transverse Y-thermal velocity"""
    vthxdt: float
    """Transverse X-thermal velocity times dt"""
    vthydt: float
    """Transverse Y-thermal velocity times dt"""
    vthxdtodx: float
    """Transverse X-thermal velocity times dt/dx"""
    vthydtody: float
    """Transverse Y-thermal velocity times dt/dy"""
    lamdebx: float
    """Transverse X-Debye wavelength"""
    lamdeby: float
    """Transverse Y-Debye wavelength"""
    lamdebxodx: float
    """Transverse X-Debye wavelength over dx"""
    lamdebyody: float
    """Transverse Y-Debye wavelength over dy"""
    vthzdt: float
    """Longitudinal thermal velocity times dt"""
    vthzdtodz: float
    """Longitudinal thermal velocity times dt/dz"""
    lamdebz: float
    """Longitudinal Debye wavelength"""
    lamdebzodz: float
    """Longitudinal Debye wavelength over dz"""
    vbeamoc: float
    """Normalized beam velocity"""
    npreal: float
    """Number of real particles"""
    totmass: float
    """Total mass"""
    totchrg: float
    """Total charge"""
    genperv: float
    """Generalized perveance"""
    charcurr: float
    """Characteristic current"""
    budker: float
    """Budker parameter"""
    vwave: float
    """Space charge wave velocity"""
    femtxofscx: float
    """Ratio X-emittance to X-space charge forces"""
    femtyofscy: float
    """Ratio X-emittance to X-space charge forces"""
    sigmax: float
    """Depressed particle X-phase advance"""
    sigma0x: float
    """Undepressed particle X-phase advance"""
    sigmay: float
    """Depressed particle Y-phase advance"""
    sigma0y: float
    """Undepressed particle Y-phase advance"""
    omegabx: float
    """Depressed X-betatron frequency"""
    omegab0x: float
    """Undepressed X-betatron frequency"""
    omegaby: float
    """Depressed Y-betatron frequency"""
    omegab0y: float
    """Undepressed Y-betatron frequency"""
    taubx: float
    """Depressed X-betatron period"""
    taub0x: float
    """Undepressed X-betatron period"""
    tauby: float
    """Depressed Y-betatron period"""
    taub0y: float
    """Undepressed Y-betatron period"""
    lambdabx: float
    """Depressed X-betatron wavelength"""
    lambdab0x: float
    """Undepressed X-betatron wavelength"""
    lambdaby: float
    """Depressed Y-betatron wavelength"""
    lambdab0y: float
    """Undepressed Y-betatron wavelength"""
    dzz: float
    """Z_arrays mesh grid cell size"""
    dzzi: float
    """Z_arrays mesh grid cell size inverse"""
    zzmin: float
    """Z_arrays mesh maximum in z"""
    zzmax: float
    """Z_arrays mesh minimum in z"""
    nzzarr: int
    """Length of arrays in group Z_arrays"""
    nszarr: int
    """
    Number of species z data is calculated
    for. Defaults to zero, unless
    lspeciesmoments is true, then it
    defaults to top.ns.
    Should always be same as nszmmnt.
    """
    warpout: int
    """Output unit number"""
    nfiche: int
    """Number of the current fiche"""
    verbosity: int
    """
    Specifies the amount of output during a simulation. Currently only
    affects whether the one line diagnostic is printed on special steps.
    Line is not printed when less than 2.
    """
    nzwind: int
    """Actual number of z windows used for emittance calcs"""
    nswind: int
    """
    Number of species window moments data is calculated
    for. Defaults to zero, unless lspeciesmoments is
    true, then it defaults to top.ns.
    Should always be same as nszmmnt.
    """
    zmmntmax: float
    """Moments grid maximum in Z"""
    zmmntmin: float
    """Moments grid minimum in Z"""
    nzmmnt: int
    """Number of points in z moments grid"""
    nszmmnt: int
    """
    Number of species z moments data is
    calculated for. Defaults to zero, unless
    lspeciesmoments is true, then it defaults
    to top.ns.
    """
    dzm: float
    """Moments grid cell size"""
    dzmi: float
    """Moments grid cell size inverse"""
    numzmmnt: int
    """Number of moments calculated"""
    zmmntdtextmax: float
    """
    Cutoff of time step for extrapolation of
    particles, in units of top.dt.
    """
    l_extrapolated_moments: int
    """When true, particles are extrapolated to the moment z locations"""
    l_momentum_moments: int
    """
    When true, the massless momentum,
    gamma*v, is used when calculating the
    moments instead of velocity. Defaults
    to false. This only matters when
    lrelativ is true.
    """
    nlabwn: int
    """number of lab windows"""
    nslabwn: int
    """
    Number of species lab moments data is
    calculated for. Defaults to zero, unless
    lspeciesmoments is true, then it defaults to top.ns.
    Should always be same as nszmmnt.
    """
    iflabwn: int
    """turns on lab window moments (0 off; 1 on)"""
    itlabwn: int
    """Sets how often the lab moments are calculated"""
    ntlabwn: int
    """Maximum number of times lab frame moments are calculated"""
    nsmmnt: int
    """
    Number of species moments data is
    calculated for. Defaults to zero, unless
    lspeciesmoments is true, then it defaults to top.ns.
    Should always be same as nszmmnt.
    """
    ese: float
    """Electrostatic energy"""
    jhist: int
    """pointer to current entry in history arrays"""
    lenhist: int
    """length of the history arrays"""
    nshist: int
    """
    Number of species history data is save.
    Defaults to zero, unless lspeciesmoments is true, then
    it defaults to top.ns.
    Should always be same as nszmmnt.
    """
    lhlinechg: int
    """Turns on history of line charge"""
    ihlinechg: int
    """Multiplier for hlinechg memory size (autoset)"""
    lhvzofz: int
    """Turns on history of vz"""
    ihvzofz: int
    """Multiplier for hvzofz memory size (autoset)"""
    lhcurrz: int
    """Turns on history of current"""
    ihcurrz: int
    """Multiplier for hcurrz memory size (autoset)"""
    lhnpsimz: int
    """Turns on history of simulation particle number"""
    ihnpsimz: int
    """Multiplier for hnpsimz memory size (autoset)"""
    lhpnumz: int
    """Turns on history of physical particle number"""
    ihpnumz: int
    """Multiplier for hpnumz memory size (autoset)"""
    lhepsxz: int
    """Turns on history of X emittance"""
    ihepsxz: int
    """Multiplier for hepsxz memory size (autoset)"""
    lhepsyz: int
    """Turns on history of Y emittance"""
    ihepsyz: int
    """Multiplier for hepsyz memory size (autoset)"""
    lhepsnxz: int
    """Turns on history of X normalized emittance"""
    ihepsnxz: int
    """Multiplier for hepsnxz memory size (autoset)"""
    lhepsnyz: int
    """Turns on history of Y normalized emittance"""
    ihepsnyz: int
    """Multiplier for hepsnyz memory size (autoset)"""
    lhepsrz: int
    """
    Turns on history of Generalized axisymmetric
    emittance
    """
    ihepsrz: int
    """Multiplier for hepsrz memory size (autoset)"""
    lhepsgz: int
    """Turns on history of Generalized emittance"""
    ihepsgz: int
    """Multiplier for hepsgz memory size (autoset)"""
    lhepshz: int
    """Turns on history of Generalized emittance"""
    ihepshz: int
    """Multiplier for hepshz memory size (autoset)"""
    lhepsnrz: int
    """
    Turns on history of Generalized axisymmetric
    normalized emittance
    """
    ihepsnrz: int
    """Multiplier for hepsnrz memory size (autoset)"""
    lhepsngz: int
    """Turns on history of Generalized nrmlzd emittance"""
    ihepsngz: int
    """Multiplier for hepsngz memory size (autoset)"""
    lhepsnhz: int
    """Turns on history of Generalized nrmlzd emittance"""
    ihepsnhz: int
    """Multiplier for hepsnhz memory size (autoset)"""
    lhxbarz: int
    """Turns on history of X bar"""
    ihxbarz: int
    """Multiplier for hxbarz memory size (autoset)"""
    lhybarz: int
    """Turns on history of Y bar"""
    ihybarz: int
    """Multiplier for hybarz memory size (autoset)"""
    lhxybarz: int
    """Turns on history of XY bar"""
    ihxybarz: int
    """Multiplier for hxybarz memory size (autoset)"""
    lhxrmsz: int
    """Turns on history of X rms"""
    ihxrmsz: int
    """Multiplier for hxrmsz memory size (autoset)"""
    lhyrmsz: int
    """Turns on history of Y rms"""
    ihyrmsz: int
    """Multiplier for hyrmsz memory size (autoset)"""
    lhrrmsz: int
    """Turns on history of X rms"""
    ihrrmsz: int
    """Multiplier for hrrmsz memory size (autoset)"""
    lhxprmsz: int
    """Turns on history of X' rms"""
    ihxprmsz: int
    """Multiplier for hxprmsz memory size (autoset)"""
    lhyprmsz: int
    """Turns on history of Y' rms"""
    ihyprmsz: int
    """Multiplier for hyprmsz memory size (autoset)"""
    lhxsqbarz: int
    """Turns on history of X**2 bar"""
    ihxsqbarz: int
    """Multiplier for hxsqbarz memory size (autoset)"""
    lhysqbarz: int
    """Turns on history of Y**2 bar"""
    ihysqbarz: int
    """Multiplier for hysqbarz memory size (autoset)"""
    lhvxbarz: int
    """Turns on history of Vx bar"""
    ihvxbarz: int
    """Multiplier for hvxbarz memory size (autoset)"""
    lhvybarz: int
    """Turns on history of Vy bar"""
    ihvybarz: int
    """Multiplier for hvybarz memory size (autoset)"""
    lhvzbarz: int
    """Turns on history of Vz bar"""
    ihvzbarz: int
    """Multiplier for hvzbarz memory size (autoset)"""
    lhxpbarz: int
    """Turns on history of X' bar"""
    ihxpbarz: int
    """Multiplier for hxpbarz memory size (autoset)"""
    lhypbarz: int
    """Turns on history of Y' bar"""
    ihypbarz: int
    """Multiplier for hypbarz memory size (autoset)"""
    lhvxrmsz: int
    """Turns on history of Vx rms"""
    ihvxrmsz: int
    """Multiplier for hvxrmsz memory size (autoset)"""
    lhvyrmsz: int
    """Turns on history of Vy rms"""
    ihvyrmsz: int
    """Multiplier for hvyrmsz memory size (autoset)"""
    lhvzrmsz: int
    """Turns on history of Vz rms"""
    ihvzrmsz: int
    """Multiplier for hvzrmsz memory size (autoset)"""
    lhxpsqbarz: int
    """Turns on history of X'**2 bar"""
    ihxpsqbarz: int
    """Multiplier for hxpsqbarz memory size (autoset)"""
    lhypsqbarz: int
    """Turns on history of Y'**2 bar"""
    ihypsqbarz: int
    """Multiplier for hypsqbarz memory size (autoset)"""
    lhxxpbarz: int
    """Turns on history of XX' bar"""
    ihxxpbarz: int
    """Multiplier for hxxpbarz memory size (autoset)"""
    lhyypbarz: int
    """Turns on history of YY' bar"""
    ihyypbarz: int
    """Multiplier for hyypbarz memory size (autoset)"""
    lhxvxbarz: int
    """Turns on history of XVx bar"""
    ihxvxbarz: int
    """Multiplier for hxvxbarz memory size (autoset)"""
    lhyvybarz: int
    """Turns on history of YVy bar"""
    ihyvybarz: int
    """Multiplier for hyvybarz memory size (autoset)"""
    lhxypbarz: int
    """Turns on history of XY' bar"""
    ihxypbarz: int
    """Multiplier for hxypbarz memory size (autoset)"""
    lhyxpbarz: int
    """Turns on history of YX' bar"""
    ihyxpbarz: int
    """Multiplier for hyxpbarz memory size (autoset)"""
    lhxpypbarz: int
    """Turns on history of X'Y' bar"""
    ihxpypbarz: int
    """Multiplier for hxpypbarz memory size (autoset)"""
    lhxvybarz: int
    """Turns on history of XVy bar"""
    ihxvybarz: int
    """Multiplier for hxvybarz memory size (autoset)"""
    lhyvxbarz: int
    """Turns on history of YVx bar"""
    ihyvxbarz: int
    """Multiplier for hyvxbarz memory size (autoset)"""
    lhvxvybarz: int
    """Turns on history of VxVy bar"""
    ihvxvybarz: int
    """Multiplier for hvxvybarz memory size (autoset)"""
    lhxvzbarz: int
    """Turns on history of XVz bar"""
    ihxvzbarz: int
    """Multiplier for hxvzbarz memory size (autoset)"""
    lhyvzbarz: int
    """Turns on history of YVz bar"""
    ihyvzbarz: int
    """Multiplier for hyvzbarz memory size (autoset)"""
    lhvxvzbarz: int
    """Turns on history of VxVz bar"""
    ihvxvzbarz: int
    """Multiplier for hvxvzbarz memory size (autoset)"""
    lhvyvzbarz: int
    """Turns on history of VyVz bar"""
    ihvyvzbarz: int
    """Multiplier for hvyvzbarz memory size (autoset)"""
    lgcmoments: int
    gcmoments1: _Forthon_GridCrossing_MomentsType
    gcmoments2: _Forthon_GridCrossing_MomentsType
    npmax: int
    """
    Maximum no. of particles
    (user input for some loadings)
    """
    pgroupstatic: _Forthon_ParticleGroup
    """Main group holding the particles"""
    pgroup: _Forthon_ParticleGroup
    """Main group holding the particles"""
    nplive: int
    """No. of 'live' particles"""
    npid: int
    """number of columns for pid."""
    ssnpid: int
    """
    position of particles SSNs in array pid
    (FORTRAN indexed: based 1)
    """
    ssnparentpid: int
    """
    position of particles parent SSNs in array pid
    (FORTRAN indexed: based 1)
    """
    wpid: int
    """
    position of particle weights in array pid
    (FORTRAN indexed: based 1)
    """
    rbirthpid: int
    """
    position of particle initial radius in array pid
    (FORTRAN indexed: based 1)
    """
    tbirthpid: int
    """
    position of time of particle birth in array pid
    (FORTRAN indexed: based 1)
    """
    xbirthpid: int
    """
    position of particle birth x in array pid
    (FORTRAN indexed: based 1)
    """
    ybirthpid: int
    """
    position of particle birth y in array pid
    (FORTRAN indexed: based 1)
    """
    zbirthpid: int
    """
    position of particle birth z in array pid
    (FORTRAN indexed: based 1)
    """
    zbirthlabpid: int
    """
    position of particle birth z in array pid
    in laboratory frame
    (FORTRAN indexed: based 1)
    """
    uxbirthpid: int
    """
    position of particle birth ux in array pid
    (FORTRAN indexed: based 1)
    """
    uybirthpid: int
    """
    position of particle birth uy in array pid
    (FORTRAN indexed: based 1)
    """
    uzbirthpid: int
    """
    position of particle birth uz in array pid
    (FORTRAN indexed: based 1)
    """
    xoldpid: int
    """
    position of particles previous position in x in array pid
    (FORTRAN indexed: based 1)
    """
    yoldpid: int
    """
    position of particles previous position in y in array pid
    (FORTRAN indexed: based 1)
    """
    zoldpid: int
    """position of particles previous position in z in array pid"""
    uxoldpid: int
    """
    position of particles previous x velocity in array pid
    (FORTRAN indexed: based 1)
    """
    uyoldpid: int
    """
    position of particles previous y velocity in array pid
    (FORTRAN indexed: based 1)
    """
    uzoldpid: int
    """
    position of particles previous z velocity in array pid
    (FORTRAN indexed: based 1)
    """
    vdxoldpid: int
    """
    position of particles previous x drift velocity in array pid
    (FORTRAN indexed: based 1)
    """
    vdyoldpid: int
    """
    position of particles previous y drift velocity in array pid
    (FORTRAN indexed: based 1)
    """
    vdzoldpid: int
    """
    position of particles previous z drift velocity in array pid
    (FORTRAN indexed: based 1)
    """
    vxeffpid: int
    """
    position of particles effective x velocity in array pid
    (FORTRAN indexed: based 1)
    """
    vyeffpid: int
    """
    position of particles effective y velocity in array pid
    (FORTRAN indexed: based 1)
    """
    vzeffpid: int
    """
    position of particles effective z velocity in array pid
    (FORTRAN indexed: based 1)
    """
    dxpid: int
    """
    position of particles dx grid cell size in array pid
    (FORTRAN indexed: based 1)
    """
    dypid: int
    """
    position of particles dy grid cell size in array pid
    (FORTRAN indexed: based 1)
    """
    dzpid: int
    """
    position of particles dz grid cell size in array pid
    (FORTRAN indexed: based 1)
    """
    bxpid: int
    """
    position of particles Bx field in array pid
    (FORTRAN indexed: based 1)
    """
    bypid: int
    """
    position of particles By field in array pid
    (FORTRAN indexed: based 1)
    """
    bzpid: int
    """
    position of particles Bz field in array pid
    (FORTRAN indexed: based 1)
    """
    bxoldpid: int
    """
    position of particles old Bx field in array pid
    (FORTRAN indexed: based 1)
    """
    byoldpid: int
    """
    position of particles old By field in array pid
    (FORTRAN indexed: based 1)
    """
    bzoldpid: int
    """
    position of particles old Bz field in array pid
    (FORTRAN indexed: based 1)
    """
    exoldpid: int
    """
    position of particles old Ex field in array pid
    (FORTRAN indexed: based 1)
    """
    eyoldpid: int
    """
    position of particles old Ey field in array pid
    (FORTRAN indexed: based 1)
    """
    ezoldpid: int
    """
    position of particles old Ez field in array pid
    (FORTRAN indexed: based 1)
    """
    chdtspid: int
    """
    position of particle pid for dts change
    (FORTRAN indexed: based 1)
    """
    uparBopid: int
    """position of particles uparallel * B in array pid"""
    bxpredpid: int
    """
    position of particles predicted Bx field in
    array pid (FORTRAN indexed: based 1)
    """
    bypredpid: int
    """
    position of particles predicted By field in
    array pid (FORTRAN indexed: based 1)
    """
    bzpredpid: int
    """
    position of particles predicted Bz field in
    array pid (FORTRAN indexed: based 1)
    """
    uparoBpredpid: int
    """position of particles uparallel * B in array pid"""
    expredpid: int
    """
    position of particles predicted Ex field in
    array pid (FORTRAN indexed: based 1)
    """
    eypredpid: int
    """
    position of particles predicted Ey field in
    array pid (FORTRAN indexed: based 1)
    """
    ezpredpid: int
    """
    position of particles predicted Ez field in
    array pid (FORTRAN indexed: based 1)
    """
    lmappid: int
    """
    position of particle location in lmap lattice in array pid
    (FORTRAN indexed: based 1)
    """
    ssn: int
    """next particles 'social security number' available"""
    lsaveoldpos: int
    """Flag setting whether old particle positions are saved"""
    lcellcentered_fsl: int
    """
    Flags whether the position grid is cell
    centered or node centered. Note that
    the velocity grid is always node
    centered.
    """
    dvx_fsl: float
    """Distribution grid cell size in vx"""
    dvz_fsl: float
    """Distribution grid cell size in vz"""
    dx_fsl: float
    """Distribution grid cell size in x"""
    dz_fsl: float
    """Distribution grid cell size in z"""
    nvx_fsl: int
    """Distribution grid size in vx"""
    nvz_fsl: int
    """Distribution grid size in vz"""
    nx_fsl: int
    """Distribution grid size in x"""
    nz_fsl: int
    """Distribution grid size in z"""
    nxguard_fsl: int
    """Number of guard cells in x, (autoset - depends on lcellcentered_fsl)"""
    nzguard_fsl: int
    """Number of guard cells in z, (autoset - depends on lcellcentered_fsl)"""
    xmin_fsl: float
    """Distribution grid minimum x"""
    zmin_fsl: float
    """Distribution grid minimum z"""
    xmax_fsl: float
    """Distribution grid maximum x"""
    zmax_fsl: float
    """Distribution grid maximum z"""
    fthreshold_fsl: float
    """Threshold below which values of f are removed."""
    flost_fsl: float
    """The sum of the f that is lost at the boundaries"""
    ndtsaveraging: int
    """
    Sets the type of averaging to do when using
    subcycling.
    When 0, no averaging is done, the rho from
    each ndts group closest in time is used.
    When 1, use linear weighting of the old and new
    rho of the slow particles.
    When 2, average rho of the fast particles over
    n-1/2 to n+1/2, and the two halves of the velocity
    advance use the same self field. This does not work
    with even ndts step factors. Not complete.
    When 3, the fields for the two velocity halves are
    different, the first averaging from n-1/2 to n,
    the second from n to n+1/2. Not complete.
    """
    ndtsmax: int
    """Maximum step size factor"""
    nsndts: int
    """Number of different step size factors"""
    nsndtsphi: int
    """
    The number of extra copies of the phi array.
    Either 1 or same as nsndts depending on the type
    of subcycling.
    """
    nrhopndtscopies: int
    """
    Number of copies of rho for each ndts group
    It defaults to 1 which is what is needed if
    there are only groups with ndts==1. Otherwise
    it will be 2.
    """
    nsselfb: int
    """
    Number of groups with different gammas that
    require the 1/gamma**2 correction.
    """
    nsimplicit: int
    """Number of implicit groups with different q/m values"""
    scr_np: int
    """Total no. of scraped particles."""
    scr_npmax: int
    """Max. no. of scraped particles."""
    scr_npbunch: int
    """Number of particles in a bunch"""
    scr_ns: int
    """number of species"""
    lsavelostpart: int
    """Flag setting whether lost particles are saved"""
    lresetlostpart: int
    """Flag setting whether lost particles are erased at each time step"""
    npmaxlost: int
    """Size of lost particle arrays"""
    npidlost: int
    """Number of columns in pidlist"""
    lostpartchunksize: int
    time: float
    """Problem time"""
    zbeam: float
    """
    Distance the center of the beam (actually, the 'moving window') has moved
    Advanced only when particles are advanced
    """
    zgrid: float
    """
    Location of the center of the grid (actually, the 'moving window') in the
    lab frame. Advanced only when IT is advanced
    """
    zgridprv: float
    """Prvious location of the grid. Needed for fetch of E-field from grid."""
    xpmin: float
    """Lower limit of the X extent of particles for the global domain."""
    xpmax: float
    """Upper limit of the X extent of particles for the global domain."""
    ypmin: float
    """Lower limit of the Y extent of particles for the global domain."""
    ypmax: float
    """Upper limit of the Y extent of particles for the global domain."""
    zpmin: float
    """Lower limit of the Z extent of particles for the global domain."""
    zpmax: float
    """Upper limit of the Z extent of particles for the global domain."""
    xpminlocal: float
    """Lower limit of the X extent of particles for the local domain."""
    xpmaxlocal: float
    """Upper limit of the X extent of particles for the local domain."""
    ypminlocal: float
    """Lower limit of the Y extent of particles for the local domain."""
    ypmaxlocal: float
    """Upper limit of the Y extent of particles for the local domain."""
    zpminlocal: float
    """Lower limit of the Z extent of particles for the local domain."""
    zpmaxlocal: float
    """Upper limit of the Z extent of particles for the local domain."""
    it: int
    """Timestep counter"""
    ldump: int
    """Flag set when this step will end in a restart dump"""
    lfirst: int
    """Flag set when this is first step of a STEP or RUN command"""
    llast: int
    """Flag set when this is last step of a STEP or RUN command"""
    lfldplt: int
    """Flag set when fields will be plotted this step"""
    lfinishd: int
    """Flag set when this step is the last of the run"""
    lalways: int
    """Flag set when 'always' plots are to be made"""
    lseldom: int
    """Flag set when 'seldom' plots are to be made"""
    lmoments: int
    """Flag set when the moments are to be calculated"""
    llabwn: int
    """Flag set when lab moments are to be calculated"""
    lhist: int
    """Flag set when histories are to be save (so moments will be calculated)"""
    lspecial: int
    """Flag set when this is a 'special' timestep"""
    lresetparticlee: int
    """
    When true, the particle's E field is reset to zero at the beginning
    of each step.
    """
    lresetparticleb: int
    """
    When true, the particle's B field is reset to zero at the beginning
    of each step.
    """
    nepwin: int
    """Number of grid locations (windows)"""
    nepmax: int
    """Maximum number of particles"""
    npidepmax: int
    """Max number of columns in pidep"""
    lepsaveonce: int
    """
    When true, each particle is saved
    at most only once in each window
    This only works if the windows
    do not overlap each other!
    """
    epclosenessfactor: float
    """
    When saving particles only once,
    particle is saved if the extrapolation
    factor is this much less than the
    estimated extrapolation factor for the
    next step.
    """
    epflagpid: int
    """
    Position in the array pid where the
    saveonce flag is stored.
    (FORTRAN indexed: based 1)
    """
    nzcwin: int
    """
    Number of locations where crossing
    particles are saved.
    """
    nzcmax: int
    """Maximum number of crossing particles"""
    npidzcmax: int
    """Max number of columns in pidzc"""
    zclfields: int
    """Flag to swtich on saving of fields"""
    nzcmaxfields: int
    """Maximum number of crossing particles, for fields arrays"""
    comm_world: int
    """world communicator used by Warp"""
    lcomm_world_initted: int
    """set to true with comm_world has been set"""
    lcomm_cartesian: int
    """set to true if you want a cartesian topology for the communicator"""
    nprocs: int
    """Number of parallel processors"""
    my_index: int
    """Processor index to array of task ids"""
    grid_overlap: int
    """Overlap of field grid in processors"""
    lautodecomp: int
    """
    When false, the domain decompostion for the
    particles is supplied by the user.
    """
    lfsautodecomp: int
    """
    When false, the domain decompostion for the
    field solver is supplied by the user. Can
    only be done for fstype == 3.
    """
    lfsautodecompx: int
    """Turns on user supplied decomp in x"""
    lfsautodecompy: int
    """Turns on user supplied decomp in y"""
    lfsautodecompz: int
    """Turns on user supplied decomp in z"""
    lloadbalanced: int
    """Set to true if the load has been rebalanced"""
    xynppgroup: int
    """
    For slice field solver, number of process
    in each group which cooperatively does
    a field solve.
    """
    nxprocs: int
    """Numbers of processors for x decomposition"""
    nyprocs: int
    """Numbers of processors for y decomposition"""
    nzprocs: int
    """Numbers of processors for z decomposition"""
    ixproc: int
    """Processor indices for x decomposition"""
    iyproc: int
    """Processor indices for y decomposition"""
    izproc: int
    """Processor indices for z decomposition"""
    fsdecomp: _Forthon_Decomposition
    ppdecomp: _Forthon_Decomposition
    maxbuffersize: int
    b1size: int
    b2size: int
    b3size: int
    b4size: int
    ib1size: int
    ib2size: int
    ib3size: int
    ib4size: int
    b2d1: int
    b2d2: int
    n_STdiscs: int
    """Number of semitransparent discs"""
    nstemp: int
    """nb species"""
    evolt: int
    """temperature units in evolt"""
    joule: int
    """temperature units in joule"""
    kelvin: int
    """temperature units in kelvin"""
    t_units: int
    """temperature units"""
    l_temp_collapseinz: int
    """collapse z-slices in temperature calculations"""
    l_temp_rmcorrelations: int
    """remove x*vx,y*vy,z*vz correlations in temperature calculations"""
    l_temp_rmcrosscorrelations: int
    """remove x*vy,x*vz etc cross correlations in temperature calculations"""
    nxtslices: int
    """nb cells in x of temperature slices"""
    nytslices: int
    """nb cells in y of temperature slices"""
    nztslices: int
    """nb temperature slices"""
    nxtslicesc: int
    """nb cells in x of temperature slices (correlation variables)"""
    nytslicesc: int
    """nb cells in y of temperature slices (correlation variables)"""
    nztslicesc: int
    """nb temperature slices (correlation variables)"""
    nxtslicescc: int
    """nb cells in x of temperature slices (cross correlation variables)"""
    nytslicescc: int
    """nb cells in y of temperature slices (cross correlation variables)"""
    nztslicescc: int
    """nb temperature slices (cross correlation variables)"""
    nztlocator: int
    """nb meshes locator temperature slices"""
    ntlmax: int
    """max nb of slices in locator temperature slices"""
    tloc_zmin: float
    """min locator temperature array"""
    tloc_zmax: float
    """max locator temperature array"""
    tloc_dzi: float
    """inverse mesh size locator temperature array"""
    ltoptimesubs: int
    timealotpart: float
    timechckpart: float
    timeshftpartwork: float
    timecopypart: float
    timeaddpart: float
    timeclearpart: float
    timeshrinkpart: float
    timeprocesslostpart: float
    timealotlostpart: float
    timechcklostpart: float
    timeshftlostpart: float
    timecheckparticlegroup: float
    timeshiftparticlegroup: float
    timecopyparttogroup: float
    timecopygrouptopart: float
    timegetcrossingparticles: float
    timesetcurr: float
    timezpartbnd_parallel: float
    timereorgparticles_parallel: float
    timecheckzpartbnd: float
    timeparallel_sum_mmnts: float
    timeparallel_sum_temperature: float
    timeparallelsumrealarray: float
    timeparallelsumintegerarray: float
    timeparallelmaxrealarray: float
    timeparallelmaxintegerarray: float
    timeparallelminrealarray: float
    timeparallellor: float
    timeparallelbroadcastrealarray: float
    timeparallelbarrier: float
    timeparallelnonzerorealarray: float
    timecalculatebsqgrad: float
    timeresetlat: float
    timesetlatt: float
    timeapplyuniformfields: float
    timegetbend: float
    timeapplybend: float
    timeapplyquad: float
    timeapplydipo: float
    timezbendcor: float
    timesledgcor: float
    timeapplysext: float
    timeapplyhele: float
    timeapplyemlt: float
    timeapplymmlt: float
    timeapplyegrd: float
    timeapplybgrd: float
    timeapplybsqgrad: float
    timeapplypgrd: float
    timefetchphi_from_pgrd: float
    timeapplyaccl: float
    timezgapcorr: float
    timeapplyacclxy: float
    timezgapcorrxy: float
    timeacclbfrm: float
    timeapplypyelem: float
    timegridcrossingmoments: float
    timeapplyboundaryconditionsonfgrid2d2v: float
    timeapplyminmaxboundaryconditions2d: float
    timecreateparticlesfromfgrid: float
    timeenforcepositivity2d: float
    timeenforcepositivity2d2v: float
    timefindminmaxongrid2d2v: float
    timeloadfgridguassian: float
    timeremapparticles2d2v: float
    timesetgrid2dmodbspline2w: float
    timesetgrid2d2vmodbspline2w: float
    timesumfondomainboundaries: float
    @property
    def codeid(self) -> NDArray[bytes_]: ...
    @codeid.setter
    def codeid(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """Name of code, and major version"""
        ...
    @property
    def frameti(self) -> NDArray[bytes_]: ...
    @frameti.setter
    def frameti(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """ascii 'Stepnnnnn' for frame index"""
        ...
    @property
    def framett(self) -> NDArray[bytes_]: ...
    @framett.setter
    def framett(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """ascii top title for frame index"""
        ...
    @property
    def frametr(self) -> NDArray[bytes_]: ...
    @frametr.setter
    def frametr(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """ascii right title for frame index"""
        ...
    @property
    def frametb(self) -> NDArray[bytes_]: ...
    @frametb.setter
    def frametb(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """ascii bottom title for frame index"""
        ...
    @property
    def frametl(self) -> NDArray[bytes_]: ...
    @frametl.setter
    def frametl(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """ascii left title for frame index"""
        ...
    @property
    def pline3(self) -> NDArray[bytes_]: ...
    @pline3.setter
    def pline3(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """3 above bottom (big, loaded by W6 w/ IT etc.)"""
        ...
    @property
    def pline2(self) -> NDArray[bytes_]: ...
    @pline2.setter
    def pline2(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """2 above bottom (usually main label)"""
        ...
    @property
    def pline1(self) -> NDArray[bytes_]: ...
    @pline1.setter
    def pline1(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """1 above bottom (usually aux. label)"""
        ...
    @property
    def runid(self) -> NDArray[bytes_]: ...
    @runid.setter
    def runid(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """Four-character run name"""
        ...
    @property
    def rundate(self) -> NDArray[bytes_]: ...
    @rundate.setter
    def rundate(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """Run date"""
        ...
    @property
    def runtime(self) -> NDArray[bytes_]: ...
    @runtime.setter
    def runtime(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """Run time"""
        ...
    @property
    def runmaker(self) -> NDArray[bytes_]: ...
    @runmaker.setter
    def runmaker(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """Name of person running code / special notes"""
        ...
    @property
    def dipotype(self) -> NDArray[bytes_]: ...
    @dipotype.setter
    def dipotype(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """Use 'box' to autoset to box dipoles"""
        ...
    @property
    def drftzs(self) -> NDArray[float64]: ...
    @drftzs.setter
    def drftzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of drift starts"""
        ...
    @property
    def drftze(self) -> NDArray[float64]: ...
    @drftze.setter
    def drftze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of drift ends"""
        ...
    @property
    def drftap(self) -> NDArray[float64]: ...
    @drftap.setter
    def drftap(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in drifts"""
        ...
    @property
    def drftax(self) -> NDArray[float64]: ...
    @drftax.setter
    def drftax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in drifts in x"""
        ...
    @property
    def drftay(self) -> NDArray[float64]: ...
    @drftay.setter
    def drftay(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in drifts in y"""
        ...
    @property
    def drftox(self) -> NDArray[float64]: ...
    @drftox.setter
    def drftox(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X-offsets of drifts"""
        ...
    @property
    def drftoy(self) -> NDArray[float64]: ...
    @drftoy.setter
    def drftoy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y-offsets of drifts"""
        ...
    @property
    def drftol(self) -> NDArray[int64]: ...
    @drftol.setter
    def drftol(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Overlap level of the element (autoset).
        Set to -1 to ignore overlaps.
        """
        ...
    @property
    def bendzs(self) -> NDArray[float64]: ...
    @bendzs.setter
    def bendzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of bend starts"""
        ...
    @property
    def bendze(self) -> NDArray[float64]: ...
    @bendze.setter
    def bendze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of bend ends"""
        ...
    @property
    def bendrc(self) -> NDArray[float64]: ...
    @bendrc.setter
    def bendrc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Radii of curvature of bends"""
        ...
    @property
    def bendap(self) -> NDArray[float64]: ...
    @bendap.setter
    def bendap(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in bends"""
        ...
    @property
    def bendax(self) -> NDArray[float64]: ...
    @bendax.setter
    def bendax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in bends in x"""
        ...
    @property
    def benday(self) -> NDArray[float64]: ...
    @benday.setter
    def benday(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in bends in y"""
        ...
    @property
    def bendox(self) -> NDArray[float64]: ...
    @bendox.setter
    def bendox(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X-offsets of bends (for aperture only)"""
        ...
    @property
    def bendoy(self) -> NDArray[float64]: ...
    @bendoy.setter
    def bendoy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y-offsets of bends (for aperture only)"""
        ...
    @property
    def bendol(self) -> NDArray[int64]: ...
    @bendol.setter
    def bendol(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Overlap level of the element (autoset).
        Set to -1 to ignore overlaps.
        """
        ...
    @property
    def dipozs(self) -> NDArray[float64]: ...
    @dipozs.setter
    def dipozs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of dipo starts (set from bendzs if =dipoze)"""
        ...
    @property
    def dipoze(self) -> NDArray[float64]: ...
    @dipoze.setter
    def dipoze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of dipo ends (set from bendze if =dipozs)"""
        ...
    @property
    def dipoby(self) -> NDArray[float64]: ...
    @dipoby.setter
    def dipoby(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """By's of dipos (set from bendrc if 0 & dipoex=0)"""
        ...
    @property
    def dipobx(self) -> NDArray[float64]: ...
    @dipobx.setter
    def dipobx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Bx's of dipos"""
        ...
    @property
    def dipota(self) -> NDArray[float64]: ...
    @dipota.setter
    def dipota(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Tan of dipo entry face angle (auto-set if 0)"""
        ...
    @property
    def dipotb(self) -> NDArray[float64]: ...
    @dipotb.setter
    def dipotb(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Tan of dipo exit face angle (auto-set if 0)"""
        ...
    @property
    def dipoex(self) -> NDArray[float64]: ...
    @dipoex.setter
    def dipoex(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ex's of dipos"""
        ...
    @property
    def dipoey(self) -> NDArray[float64]: ...
    @dipoey.setter
    def dipoey(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ey's of dipos"""
        ...
    @property
    def dipoap(self) -> NDArray[float64]: ...
    @dipoap.setter
    def dipoap(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in dipoles"""
        ...
    @property
    def dipoax(self) -> NDArray[float64]: ...
    @dipoax.setter
    def dipoax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in dipoles in x"""
        ...
    @property
    def dipoay(self) -> NDArray[float64]: ...
    @dipoay.setter
    def dipoay(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in dipoles in y"""
        ...
    @property
    def dipox1(self) -> NDArray[float64]: ...
    @dipox1.setter
    def dipox1(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X location of first dipole plates"""
        ...
    @property
    def dipox2(self) -> NDArray[float64]: ...
    @dipox2.setter
    def dipox2(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X location of second dipole plates"""
        ...
    @property
    def dipov1(self) -> NDArray[float64]: ...
    @dipov1.setter
    def dipov1(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Voltage of first dipole plates"""
        ...
    @property
    def dipov2(self) -> NDArray[float64]: ...
    @dipov2.setter
    def dipov2(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Voltage of second dipole plates"""
        ...
    @property
    def dipol1(self) -> NDArray[float64]: ...
    @dipol1.setter
    def dipol1(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Length of first dipole plates"""
        ...
    @property
    def dipol2(self) -> NDArray[float64]: ...
    @dipol2.setter
    def dipol2(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Length of second dipole plates"""
        ...
    @property
    def dipow1(self) -> NDArray[float64]: ...
    @dipow1.setter
    def dipow1(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Width of first dipole plates"""
        ...
    @property
    def dipow2(self) -> NDArray[float64]: ...
    @dipow2.setter
    def dipow2(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Width of second dipole plates"""
        ...
    @property
    def dipool(self) -> NDArray[int64]: ...
    @dipool.setter
    def dipool(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Overlap level of the element (autoset).
        Set to -1 to ignore overlaps.
        """
        ...
    @property
    def quadzs(self) -> NDArray[float64]: ...
    @quadzs.setter
    def quadzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of quad starts (hard-edge measure)"""
        ...
    @property
    def quadze(self) -> NDArray[float64]: ...
    @quadze.setter
    def quadze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of quad ends (hard-edge measure)"""
        ...
    @property
    def quaddb(self) -> NDArray[float64]: ...
    @quaddb.setter
    def quaddb(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Magnetic quad strengths (field gradients)"""
        ...
    @property
    def quadde(self) -> NDArray[float64]: ...
    @quadde.setter
    def quadde(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Electric quad strengths (field gradients)"""
        ...
    @property
    def quadph(self) -> NDArray[float64]: ...
    @quadph.setter
    def quadph(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Transverse rotation angle, in radians"""
        ...
    @property
    def quadet(self) -> NDArray[float64]: ...
    @quadet.setter
    def quadet(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Electric quad strengths as a
        function of time
        """
        ...
    @property
    def quadbt(self) -> NDArray[float64]: ...
    @quadbt.setter
    def quadbt(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Magnetic quad strengths as a
        function of time
        """
        ...
    @property
    def quadts(self) -> NDArray[float64]: ...
    @quadts.setter
    def quadts(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Time of start of quad field in quadet, quadbt"""
        ...
    @property
    def quaddt(self) -> NDArray[float64]: ...
    @quaddt.setter
    def quaddt(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Delta t for quad field data in quadet, quadbt"""
        ...
    @property
    def quadvx(self) -> NDArray[float64]: ...
    @quadvx.setter
    def quadvx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Voltage of electric quad on x axis"""
        ...
    @property
    def quadvy(self) -> NDArray[float64]: ...
    @quadvy.setter
    def quadvy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Voltage of electric quad on y axis"""
        ...
    @property
    def quadap(self) -> NDArray[float64]: ...
    @quadap.setter
    def quadap(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture of quad"""
        ...
    @property
    def quadax(self) -> NDArray[float64]: ...
    @quadax.setter
    def quadax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture of quad in x"""
        ...
    @property
    def quaday(self) -> NDArray[float64]: ...
    @quaday.setter
    def quaday(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture of quad in y"""
        ...
    @property
    def quadrr(self) -> NDArray[float64]: ...
    @quadrr.setter
    def quadrr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Radius of electrostatic quadrupole rod"""
        ...
    @property
    def quadrl(self) -> NDArray[float64]: ...
    @quadrl.setter
    def quadrl(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Length of electrostatic quadrupole rod"""
        ...
    @property
    def quadgl(self) -> NDArray[float64]: ...
    @quadgl.setter
    def quadgl(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Length of electrostatic quadrupole gap"""
        ...
    @property
    def quadgp(self) -> NDArray[float64]: ...
    @quadgp.setter
    def quadgp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Gap position of ESQ, only sign is used"""
        ...
    @property
    def quadpw(self) -> NDArray[float64]: ...
    @quadpw.setter
    def quadpw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """End plate width of electrostatic quadrupole"""
        ...
    @property
    def quadpa(self) -> NDArray[float64]: ...
    @quadpa.setter
    def quadpa(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """End plate aperture of electrostatic quadrupole"""
        ...
    @property
    def quadpr(self) -> NDArray[float64]: ...
    @quadpr.setter
    def quadpr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """End plate max radius"""
        ...
    @property
    def quadsl(self) -> NDArray[float64]: ...
    @quadsl.setter
    def quadsl(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Slant of rod which makes it a cone"""
        ...
    @property
    def quadol(self) -> NDArray[int64]: ...
    @quadol.setter
    def quadol(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Overlap level of the element (autoset).
        Set to -1 to ignore overlaps.
        """
        ...
    @property
    def quaddo(self) -> NDArray[float64]: ...
    @quaddo.setter
    def quaddo(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Relative strength of dodecopole at pole tip"""
        ...
    @property
    def qdelglx(self) -> NDArray[float64]: ...
    @qdelglx.setter
    def qdelglx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change in gap length on x axis"""
        ...
    @property
    def qdelgly(self) -> NDArray[float64]: ...
    @qdelgly.setter
    def qdelgly(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change in gap length on y axis"""
        ...
    @property
    def qdelaxp(self) -> NDArray[float64]: ...
    @qdelaxp.setter
    def qdelaxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change in aperture of rod on plus x axis"""
        ...
    @property
    def qdelaxm(self) -> NDArray[float64]: ...
    @qdelaxm.setter
    def qdelaxm(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change in aperture of rod on minus x axis"""
        ...
    @property
    def qdelayp(self) -> NDArray[float64]: ...
    @qdelayp.setter
    def qdelayp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change in aperture of rod on plus y axis"""
        ...
    @property
    def qdelaym(self) -> NDArray[float64]: ...
    @qdelaym.setter
    def qdelaym(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change in aperture of rod on minus y axis"""
        ...
    @property
    def qdelrxp(self) -> NDArray[float64]: ...
    @qdelrxp.setter
    def qdelrxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change in radius of rod on plus x axis"""
        ...
    @property
    def qdelrxm(self) -> NDArray[float64]: ...
    @qdelrxm.setter
    def qdelrxm(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change in radius of rod on minus x axis"""
        ...
    @property
    def qdelryp(self) -> NDArray[float64]: ...
    @qdelryp.setter
    def qdelryp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change in radius of rod on plus y axis"""
        ...
    @property
    def qdelrym(self) -> NDArray[float64]: ...
    @qdelrym.setter
    def qdelrym(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change in radius of rod on minus y axis"""
        ...
    @property
    def qdelvxp(self) -> NDArray[float64]: ...
    @qdelvxp.setter
    def qdelvxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change in voltage of rod on plus x axis"""
        ...
    @property
    def qdelvxm(self) -> NDArray[float64]: ...
    @qdelvxm.setter
    def qdelvxm(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change in voltage of rod on minus x axis"""
        ...
    @property
    def qdelvyp(self) -> NDArray[float64]: ...
    @qdelvyp.setter
    def qdelvyp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change in voltage of rod on plus y axis"""
        ...
    @property
    def qdelvym(self) -> NDArray[float64]: ...
    @qdelvym.setter
    def qdelvym(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change in voltage of rod on minus y axis"""
        ...
    @property
    def qdeloxp(self) -> NDArray[float64]: ...
    @qdeloxp.setter
    def qdeloxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Perpendicular offset of rod on plus x axis"""
        ...
    @property
    def qdeloxm(self) -> NDArray[float64]: ...
    @qdeloxm.setter
    def qdeloxm(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Perpendicular offset of rod on minus x axis"""
        ...
    @property
    def qdeloyp(self) -> NDArray[float64]: ...
    @qdeloyp.setter
    def qdeloyp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Perpendicular offset of rod on plus y axis"""
        ...
    @property
    def qdeloym(self) -> NDArray[float64]: ...
    @qdeloym.setter
    def qdeloym(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Perpendicular offset of rod on minus y axis"""
        ...
    @property
    def qdelpwl(self) -> NDArray[float64]: ...
    @qdelpwl.setter
    def qdelpwl(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change on left plate width"""
        ...
    @property
    def qdelpwr(self) -> NDArray[float64]: ...
    @qdelpwr.setter
    def qdelpwr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change on right plate width"""
        ...
    @property
    def qdelpal(self) -> NDArray[float64]: ...
    @qdelpal.setter
    def qdelpal(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change on left plate aperture"""
        ...
    @property
    def qdelpar(self) -> NDArray[float64]: ...
    @qdelpar.setter
    def qdelpar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change on right plate aperture"""
        ...
    @property
    def qdelprl(self) -> NDArray[float64]: ...
    @qdelprl.setter
    def qdelprl(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change on left plate max radius"""
        ...
    @property
    def qdelprr(self) -> NDArray[float64]: ...
    @qdelprr.setter
    def qdelprr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Change on right plate max radius"""
        ...
    @property
    def qoffx(self) -> NDArray[float64]: ...
    @qoffx.setter
    def qoffx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Quad offsets in x (note dim. nqerr) (auto. set)"""
        ...
    @property
    def qoffy(self) -> NDArray[float64]: ...
    @qoffy.setter
    def qoffy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Quad offsets in y (note dim. nqerr) (auto. set)"""
        ...
    @property
    def sextzs(self) -> NDArray[float64]: ...
    @sextzs.setter
    def sextzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of sextupole starts"""
        ...
    @property
    def sextze(self) -> NDArray[float64]: ...
    @sextze.setter
    def sextze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of sextupole ends"""
        ...
    @property
    def sextdb(self) -> NDArray[float64]: ...
    @sextdb.setter
    def sextdb(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """d^2 B/dx^2 field of sextupole (6*V33)"""
        ...
    @property
    def sextde(self) -> NDArray[float64]: ...
    @sextde.setter
    def sextde(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """d^2 E/dx^2 field of sextupole (6*V33)"""
        ...
    @property
    def sextol(self) -> NDArray[int64]: ...
    @sextol.setter
    def sextol(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Overlap level of the element (autoset).
        Set to -1 to ignore overlaps.
        """
        ...
    @property
    def helezs(self) -> NDArray[float64]: ...
    @helezs.setter
    def helezs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of hard-edge (h.e.) multipole starts"""
        ...
    @property
    def heleze(self) -> NDArray[float64]: ...
    @heleze.setter
    def heleze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of hard-edge (h.e.) multipole ends"""
        ...
    @property
    def heleap(self) -> NDArray[float64]: ...
    @heleap.setter
    def heleap(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in hard-edge elements"""
        ...
    @property
    def heleax(self) -> NDArray[float64]: ...
    @heleax.setter
    def heleax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in hard-edge elements in x"""
        ...
    @property
    def heleay(self) -> NDArray[float64]: ...
    @heleay.setter
    def heleay(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in hard-edge elements in y"""
        ...
    @property
    def heleae(self) -> NDArray[float64]: ...
    @heleae.setter
    def heleae(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """amplitude of h.e. electric multipoles"""
        ...
    @property
    def heleam(self) -> NDArray[float64]: ...
    @heleam.setter
    def heleam(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """amplitude of h.e. magnetic multipoles"""
        ...
    @property
    def heleep(self) -> NDArray[float64]: ...
    @heleep.setter
    def heleep(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        axial derivative of amplitude of h.e.
        electric multipoles
        """
        ...
    @property
    def helemp(self) -> NDArray[float64]: ...
    @helemp.setter
    def helemp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        axial derivative of amplitude of h.e.
        magnetic multipoles
        """
        ...
    @property
    def hele_n(self) -> NDArray[float64]: ...
    @hele_n.setter
    def hele_n(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Harmonic number of h.e. multipoles"""
        ...
    @property
    def hele_v(self) -> NDArray[float64]: ...
    @hele_v.setter
    def hele_v(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Order of pseudomultipole of h.e. multipoles"""
        ...
    @property
    def helepe(self) -> NDArray[float64]: ...
    @helepe.setter
    def helepe(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """phase angle of h.e. electric multipoles"""
        ...
    @property
    def helepm(self) -> NDArray[float64]: ...
    @helepm.setter
    def helepm(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """phase angle of h.e. magnetic multipoles"""
        ...
    @property
    def helesf(self) -> NDArray[float64]: ...
    @helesf.setter
    def helesf(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor for hard edged multipoles
        Field is scaled by (helesc+helesf)
        """
        ...
    @property
    def helesc(self) -> NDArray[float64]: ...
    @helesc.setter
    def helesc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor for hard edged multipoles
        Field is scaled by (helesc+helesf)
        """
        ...
    @property
    def helene(self) -> NDArray[int64]: ...
    @helene.setter
    def helene(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """no. elec multipoles in h.e. element (auto-set)"""
        ...
    @property
    def helenm(self) -> NDArray[int64]: ...
    @helenm.setter
    def helenm(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """no. mag multipoles in h.e. element (auto-set)"""
        ...
    @property
    def heleox(self) -> NDArray[float64]: ...
    @heleox.setter
    def heleox(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X-offsets of h.e. multipole centers"""
        ...
    @property
    def heleoy(self) -> NDArray[float64]: ...
    @heleoy.setter
    def heleoy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y-offsets of h.e. multipole centers"""
        ...
    @property
    def helerr(self) -> NDArray[float64]: ...
    @helerr.setter
    def helerr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Radius of electrostatic quadrupole rod"""
        ...
    @property
    def helerl(self) -> NDArray[float64]: ...
    @helerl.setter
    def helerl(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Length of electrostatic quadrupole rod"""
        ...
    @property
    def helegl(self) -> NDArray[float64]: ...
    @helegl.setter
    def helegl(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Length of electrostatic quadrupole gap"""
        ...
    @property
    def helegp(self) -> NDArray[float64]: ...
    @helegp.setter
    def helegp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Gap position of ESQ, only sign is used"""
        ...
    @property
    def helepw(self) -> NDArray[float64]: ...
    @helepw.setter
    def helepw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """End plate width of electrostatic quadrupole"""
        ...
    @property
    def helepa(self) -> NDArray[float64]: ...
    @helepa.setter
    def helepa(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """End plate aperture of electrostatic quadrupole"""
        ...
    @property
    def heleol(self) -> NDArray[int64]: ...
    @heleol.setter
    def heleol(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Overlap level of the element (autoset).
        Set to -1 to ignore overlaps.
        """
        ...
    @property
    def emltzs(self) -> NDArray[float64]: ...
    @emltzs.setter
    def emltzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of electric multipole element starts"""
        ...
    @property
    def emltze(self) -> NDArray[float64]: ...
    @emltze.setter
    def emltze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of electric multipole element ends"""
        ...
    @property
    def emltap(self) -> NDArray[float64]: ...
    @emltap.setter
    def emltap(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in electric multipole elements"""
        ...
    @property
    def emltax(self) -> NDArray[float64]: ...
    @emltax.setter
    def emltax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in electric multipole elements in x"""
        ...
    @property
    def emltay(self) -> NDArray[float64]: ...
    @emltay.setter
    def emltay(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in electric multipole elements in y"""
        ...
    @property
    def emltph(self) -> NDArray[float64]: ...
    @emltph.setter
    def emltph(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Phase angle of electric multipole element field"""
        ...
    @property
    def emltsf(self) -> NDArray[float64]: ...
    @emltsf.setter
    def emltsf(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor for electric multipole element
        Field is scaled by (emltsc+emltsf)
        """
        ...
    @property
    def emltsc(self) -> NDArray[float64]: ...
    @emltsc.setter
    def emltsc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor for electric multipole element
        Field is scaled by (emltsc+emltsf)
        """
        ...
    @property
    def emltid(self) -> NDArray[int64]: ...
    @emltid.setter
    def emltid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Index of electric multipole dataset"""
        ...
    @property
    def emltox(self) -> NDArray[float64]: ...
    @emltox.setter
    def emltox(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset in x of electric multipole centers"""
        ...
    @property
    def emltoy(self) -> NDArray[float64]: ...
    @emltoy.setter
    def emltoy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset in y of electric multipole centers"""
        ...
    @property
    def emltot(self) -> NDArray[float64]: ...
    @emltot.setter
    def emltot(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset angle theta relative to the z-axis."""
        ...
    @property
    def emltop(self) -> NDArray[float64]: ...
    @emltop.setter
    def emltop(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Offset angle phi, rotation in the
        transverse plane.
        """
        ...
    @property
    def emltrr(self) -> NDArray[float64]: ...
    @emltrr.setter
    def emltrr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Radius of electrostatic quadrupole rod"""
        ...
    @property
    def emltrl(self) -> NDArray[float64]: ...
    @emltrl.setter
    def emltrl(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Length of electrostatic quadrupole rod"""
        ...
    @property
    def emltgl(self) -> NDArray[float64]: ...
    @emltgl.setter
    def emltgl(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Length of electrostatic quadrupole gap"""
        ...
    @property
    def emltgp(self) -> NDArray[float64]: ...
    @emltgp.setter
    def emltgp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Gap position of ESQ, only sign is used"""
        ...
    @property
    def emltpw(self) -> NDArray[float64]: ...
    @emltpw.setter
    def emltpw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """End plate width of electrostatic quadrupole"""
        ...
    @property
    def emltpa(self) -> NDArray[float64]: ...
    @emltpa.setter
    def emltpa(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """End plate aperture of electrostatic quadrupole"""
        ...
    @property
    def emltlb(self) -> NDArray[int64]: ...
    @emltlb.setter
    def emltlb(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Flags whether the emlt data is in the lab frame
        (the default) or warped frame
        """
        ...
    @property
    def emltol(self) -> NDArray[int64]: ...
    @emltol.setter
    def emltol(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Overlap level of the element (autoset).
        Set to -1 to ignore overlaps.
        """
        ...
    @property
    def emltfs(self) -> NDArray[float64]: ...
    @emltfs.setter
    def emltfs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Full Z starts of the multiple data,
        including rotation off z-axis (autoset)
        """
        ...
    @property
    def emltfe(self) -> NDArray[float64]: ...
    @emltfe.setter
    def emltfe(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Full Z ends of the multiple data,
        including rotation off z-axis (autoset)
        """
        ...
    @property
    def emltct(self) -> NDArray[float64]: ...
    @emltct.setter
    def emltct(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Cosine of theta (autoset)"""
        ...
    @property
    def emltst(self) -> NDArray[float64]: ...
    @emltst.setter
    def emltst(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Sine of theta (autoset)"""
        ...
    @property
    def emltcp(self) -> NDArray[float64]: ...
    @emltcp.setter
    def emltcp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Cosine of phi (autoset)"""
        ...
    @property
    def emltsp(self) -> NDArray[float64]: ...
    @emltsp.setter
    def emltsp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Sine of phi (autoset)"""
        ...
    @property
    def mmltzs(self) -> NDArray[float64]: ...
    @mmltzs.setter
    def mmltzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of magnetic multipole element starts"""
        ...
    @property
    def mmltze(self) -> NDArray[float64]: ...
    @mmltze.setter
    def mmltze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of magnetic multipole element ends"""
        ...
    @property
    def mmltap(self) -> NDArray[float64]: ...
    @mmltap.setter
    def mmltap(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in magnetic multipole elements"""
        ...
    @property
    def mmltax(self) -> NDArray[float64]: ...
    @mmltax.setter
    def mmltax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in magnetic multipole elements in x"""
        ...
    @property
    def mmltay(self) -> NDArray[float64]: ...
    @mmltay.setter
    def mmltay(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in magnetic multipole elements in y"""
        ...
    @property
    def mmltas(self) -> NDArray[float64]: ...
    @mmltas.setter
    def mmltas(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z start's of aperture in mag multipole elements"""
        ...
    @property
    def mmltae(self) -> NDArray[float64]: ...
    @mmltae.setter
    def mmltae(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z end's of aperture in mag multipole elements"""
        ...
    @property
    def mmltph(self) -> NDArray[float64]: ...
    @mmltph.setter
    def mmltph(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Phase angle of magnetic multipole element field"""
        ...
    @property
    def mmltsf(self) -> NDArray[float64]: ...
    @mmltsf.setter
    def mmltsf(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor for magnetic multipole element
        Field is scaled by (mmltsc+mmltsf)
        """
        ...
    @property
    def mmltsc(self) -> NDArray[float64]: ...
    @mmltsc.setter
    def mmltsc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor for magnetic multipole element
        Field is scaled by (mmltsc+mmltsf)
        """
        ...
    @property
    def mmltid(self) -> NDArray[int64]: ...
    @mmltid.setter
    def mmltid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Index of magnetic multipole dataset"""
        ...
    @property
    def mmltox(self) -> NDArray[float64]: ...
    @mmltox.setter
    def mmltox(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset in x of magnetic multipole centers"""
        ...
    @property
    def mmltoy(self) -> NDArray[float64]: ...
    @mmltoy.setter
    def mmltoy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset in y of magnetic multipole centers"""
        ...
    @property
    def mmltot(self) -> NDArray[float64]: ...
    @mmltot.setter
    def mmltot(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset angle theta relative to the z-axis."""
        ...
    @property
    def mmltop(self) -> NDArray[float64]: ...
    @mmltop.setter
    def mmltop(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Offset angle phi, rotation in the
        transverse plane.
        """
        ...
    @property
    def mmltlb(self) -> NDArray[int64]: ...
    @mmltlb.setter
    def mmltlb(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Flags whether the mmlt data is in the lab frame
        (the default) or warped frame
        """
        ...
    @property
    def mmltol(self) -> NDArray[int64]: ...
    @mmltol.setter
    def mmltol(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Overlap level of the element (autoset).
        Set to -1 to ignore overlaps.
        """
        ...
    @property
    def mmltfs(self) -> NDArray[float64]: ...
    @mmltfs.setter
    def mmltfs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Full Z starts of the multiple data,
        including rotation off z-axis (autoset)
        """
        ...
    @property
    def mmltfe(self) -> NDArray[float64]: ...
    @mmltfe.setter
    def mmltfe(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Full Z ends of the multiple data,
        including rotation off z-axis (autoset)
        """
        ...
    @property
    def mmltct(self) -> NDArray[float64]: ...
    @mmltct.setter
    def mmltct(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Cosine of theta (autoset)"""
        ...
    @property
    def mmltst(self) -> NDArray[float64]: ...
    @mmltst.setter
    def mmltst(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Sine of theta (autoset)"""
        ...
    @property
    def mmltcp(self) -> NDArray[float64]: ...
    @mmltcp.setter
    def mmltcp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Cosine of phi (autoset)"""
        ...
    @property
    def mmltsp(self) -> NDArray[float64]: ...
    @mmltsp.setter
    def mmltsp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Sine of phi (autoset)"""
        ...
    @property
    def acclzs(self) -> NDArray[float64]: ...
    @acclzs.setter
    def acclzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of acceleration gap starts"""
        ...
    @property
    def acclze(self) -> NDArray[float64]: ...
    @acclze.setter
    def acclze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of acceleration gap ends"""
        ...
    @property
    def acclez(self) -> NDArray[float64]: ...
    @acclez.setter
    def acclez(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ez's of acceleration gaps, constant part"""
        ...
    @property
    def acclap(self) -> NDArray[float64]: ...
    @acclap.setter
    def acclap(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in acceleration gaps"""
        ...
    @property
    def acclax(self) -> NDArray[float64]: ...
    @acclax.setter
    def acclax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in acceleration gaps in x"""
        ...
    @property
    def acclay(self) -> NDArray[float64]: ...
    @acclay.setter
    def acclay(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in acceleration gaps in y"""
        ...
    @property
    def acclox(self) -> NDArray[float64]: ...
    @acclox.setter
    def acclox(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset in x of accl elements"""
        ...
    @property
    def accloy(self) -> NDArray[float64]: ...
    @accloy.setter
    def accloy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset in y of accl elements"""
        ...
    @property
    def acclxw(self) -> NDArray[float64]: ...
    @acclxw.setter
    def acclxw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Weights for linear x components of gap Ez's
        Acceleration gap Ez's are of the form, E_z = acclez + acclxw*x.
        """
        ...
    @property
    def acclsw(self) -> NDArray[float64]: ...
    @acclsw.setter
    def acclsw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Switch for grid accel by gaps (0 = on,1 = off)"""
        ...
    @property
    def acclet(self) -> NDArray[float64]: ...
    @acclet.setter
    def acclet(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Ez's of acceleration gaps as a function
        of time.
        """
        ...
    @property
    def acclts(self) -> NDArray[float64]: ...
    @acclts.setter
    def acclts(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Time of start of gap field in acclet"""
        ...
    @property
    def accldt(self) -> NDArray[float64]: ...
    @accldt.setter
    def accldt(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Delta t for gap field data in acclet"""
        ...
    @property
    def acclol(self) -> NDArray[int64]: ...
    @acclol.setter
    def acclol(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Overlap level of the element (autoset).
        Set to -1 to ignore overlaps.
        """
        ...
    @property
    def egrdzs(self) -> NDArray[float64]: ...
    @egrdzs.setter
    def egrdzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z starts of 3-D grid of E field data (EGRDdata)"""
        ...
    @property
    def egrdze(self) -> NDArray[float64]: ...
    @egrdze.setter
    def egrdze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z ends of 3-D grid of E field data (EGRDdata)"""
        ...
    @property
    def egrdxs(self) -> NDArray[float64]: ...
    @egrdxs.setter
    def egrdxs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X starts of 3-D grid of E field data (EGRDdata)"""
        ...
    @property
    def egrdys(self) -> NDArray[float64]: ...
    @egrdys.setter
    def egrdys(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y starts of 3-D grid of E field data (EGRDdata)"""
        ...
    @property
    def egrdap(self) -> NDArray[float64]: ...
    @egrdap.setter
    def egrdap(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in egrd elements"""
        ...
    @property
    def egrdax(self) -> NDArray[float64]: ...
    @egrdax.setter
    def egrdax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in egrd elements in x"""
        ...
    @property
    def egrday(self) -> NDArray[float64]: ...
    @egrday.setter
    def egrday(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in egrd elements in y"""
        ...
    @property
    def egrdox(self) -> NDArray[float64]: ...
    @egrdox.setter
    def egrdox(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset in x of egrd elements"""
        ...
    @property
    def egrdoy(self) -> NDArray[float64]: ...
    @egrdoy.setter
    def egrdoy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset in y of egrd elements"""
        ...
    @property
    def egrdph(self) -> NDArray[float64]: ...
    @egrdph.setter
    def egrdph(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Phase angle of egrd elements"""
        ...
    @property
    def egrdot(self) -> NDArray[float64]: ...
    @egrdot.setter
    def egrdot(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset angle theta relative to the z-axis."""
        ...
    @property
    def egrdop(self) -> NDArray[float64]: ...
    @egrdop.setter
    def egrdop(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Offset angle phi, rotation in the
        transverse plane.
        """
        ...
    @property
    def egrdid(self) -> NDArray[int64]: ...
    @egrdid.setter
    def egrdid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Index of to 3-D E field data sets (EGRDdata)"""
        ...
    @property
    def egrdsf(self) -> NDArray[float64]: ...
    @egrdsf.setter
    def egrdsf(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor to multiply 3-D E field data set
        EGRDdata. Field is scaled by (egrdsc+egrdsf)
        """
        ...
    @property
    def egrdsc(self) -> NDArray[float64]: ...
    @egrdsc.setter
    def egrdsc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor to multiply 3-D E field data set
        EGRDdata. Field is scaled by (egrdsc+egrdsf)
        """
        ...
    @property
    def egrdsy(self) -> NDArray[int64]: ...
    @egrdsy.setter
    def egrdsy(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Level of symmetry in the egrd data.
        (0, no symmetry; 2, quadrupole)
        Defaul is no symmetry.
        """
        ...
    @property
    def egrdol(self) -> NDArray[int64]: ...
    @egrdol.setter
    def egrdol(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Overlap level of the element (autoset).
        Set to -1 to ignore overlaps.
        """
        ...
    @property
    def egrdfs(self) -> NDArray[float64]: ...
    @egrdfs.setter
    def egrdfs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Full Z starts of 3-D grid of E field data
        including rotation off z-axis (autoset)
        """
        ...
    @property
    def egrdfe(self) -> NDArray[float64]: ...
    @egrdfe.setter
    def egrdfe(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Full Z ends of 3-D grid of E field data
        including rotation off z-axis (autoset)
        """
        ...
    @property
    def egrdhe(self) -> NDArray[int64]: ...
    @egrdhe.setter
    def egrdhe(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Flags whether the egrd element should be
        treated as hard edged. When true, residence
        corrections are done.
        """
        ...
    @property
    def egrdlb(self) -> NDArray[int64]: ...
    @egrdlb.setter
    def egrdlb(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Flags whether the egrd data is in the lab frame
        or warped frame (the default)
        """
        ...
    @property
    def bgrdzs(self) -> NDArray[float64]: ...
    @bgrdzs.setter
    def bgrdzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z starts of 3-D grid of B field data (BGRDdata)"""
        ...
    @property
    def bgrdze(self) -> NDArray[float64]: ...
    @bgrdze.setter
    def bgrdze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z ends of 3-D grid of B field data (BGRDdata)"""
        ...
    @property
    def bgrdxs(self) -> NDArray[float64]: ...
    @bgrdxs.setter
    def bgrdxs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X starts of 3-D grid of B field data (BGRDdata)"""
        ...
    @property
    def bgrdys(self) -> NDArray[float64]: ...
    @bgrdys.setter
    def bgrdys(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y starts of 3-D grid of B field data (BGRDdata)"""
        ...
    @property
    def bgrdap(self) -> NDArray[float64]: ...
    @bgrdap.setter
    def bgrdap(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in bgrd elements"""
        ...
    @property
    def bgrdax(self) -> NDArray[float64]: ...
    @bgrdax.setter
    def bgrdax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in bgrd elements in x"""
        ...
    @property
    def bgrday(self) -> NDArray[float64]: ...
    @bgrday.setter
    def bgrday(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in bgrd elements in y"""
        ...
    @property
    def bgrdox(self) -> NDArray[float64]: ...
    @bgrdox.setter
    def bgrdox(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset in x of bgrd elements"""
        ...
    @property
    def bgrdoy(self) -> NDArray[float64]: ...
    @bgrdoy.setter
    def bgrdoy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset in y of bgrd elements"""
        ...
    @property
    def bgrdph(self) -> NDArray[float64]: ...
    @bgrdph.setter
    def bgrdph(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Phase angle of bgrd elements"""
        ...
    @property
    def bgrdot(self) -> NDArray[float64]: ...
    @bgrdot.setter
    def bgrdot(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset angle theta relative to the z-axis."""
        ...
    @property
    def bgrdop(self) -> NDArray[float64]: ...
    @bgrdop.setter
    def bgrdop(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Offset angle phi, rotation in the
        transverse plane.
        """
        ...
    @property
    def bgrdid(self) -> NDArray[int64]: ...
    @bgrdid.setter
    def bgrdid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Index of to 3-D B field data sets (BGRDdata)"""
        ...
    @property
    def bgrdsf(self) -> NDArray[float64]: ...
    @bgrdsf.setter
    def bgrdsf(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor to multiply 3-D B field data set
        BGRDdata. Field is scaled by (bgrdsc+bgrdsf)
        """
        ...
    @property
    def bgrdsc(self) -> NDArray[float64]: ...
    @bgrdsc.setter
    def bgrdsc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor to multiply 3-D B field data set
        BGRDdata. Field is scaled by (bgrdsc+bgrdsf)
        """
        ...
    @property
    def bgrdsy(self) -> NDArray[int64]: ...
    @bgrdsy.setter
    def bgrdsy(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Level of symmetry in the bgrd data.
        (0, no symmetry; 2, quadrupole)
        Defaul is no symmetry.
        """
        ...
    @property
    def bgrdol(self) -> NDArray[int64]: ...
    @bgrdol.setter
    def bgrdol(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Overlap level of the element (autoset).
        Set to -1 to ignore overlaps.
        """
        ...
    @property
    def bgrdfs(self) -> NDArray[float64]: ...
    @bgrdfs.setter
    def bgrdfs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Full Z starts of 3-D grid of B field data
        including rotation off z-axis (autoset)
        """
        ...
    @property
    def bgrdfe(self) -> NDArray[float64]: ...
    @bgrdfe.setter
    def bgrdfe(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Full Z ends of 3-D grid of B field data
        including rotation off z-axis (autoset)
        """
        ...
    @property
    def bgrdhe(self) -> NDArray[int64]: ...
    @bgrdhe.setter
    def bgrdhe(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Flags whether the bgrd element should be
        treated as hard edged. When true, residence
        corrections are done.
        """
        ...
    @property
    def bgrdlb(self) -> NDArray[int64]: ...
    @bgrdlb.setter
    def bgrdlb(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Flags whether the bgrd data is in the lab frame
        or warped frame (the default)
        """
        ...
    @property
    def pgrdzs(self) -> NDArray[float64]: ...
    @pgrdzs.setter
    def pgrdzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z starts of 3-D grid of potential data(PGRDdata)"""
        ...
    @property
    def pgrdze(self) -> NDArray[float64]: ...
    @pgrdze.setter
    def pgrdze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z ends of 3-D grid of potential data(PGRDdata)"""
        ...
    @property
    def pgrdxs(self) -> NDArray[float64]: ...
    @pgrdxs.setter
    def pgrdxs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X starts of 3-D grid of potential data(PGRDdata)"""
        ...
    @property
    def pgrdys(self) -> NDArray[float64]: ...
    @pgrdys.setter
    def pgrdys(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y starts of 3-D grid of potential data(PGRDdata)"""
        ...
    @property
    def pgrdap(self) -> NDArray[float64]: ...
    @pgrdap.setter
    def pgrdap(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in pgrd elements"""
        ...
    @property
    def pgrdax(self) -> NDArray[float64]: ...
    @pgrdax.setter
    def pgrdax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in pgrd elements in x"""
        ...
    @property
    def pgrday(self) -> NDArray[float64]: ...
    @pgrday.setter
    def pgrday(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in pgrd elements in y"""
        ...
    @property
    def pgrdox(self) -> NDArray[float64]: ...
    @pgrdox.setter
    def pgrdox(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset in x of pgrd elements"""
        ...
    @property
    def pgrdoy(self) -> NDArray[float64]: ...
    @pgrdoy.setter
    def pgrdoy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset in y of pgrd elements"""
        ...
    @property
    def pgrdph(self) -> NDArray[float64]: ...
    @pgrdph.setter
    def pgrdph(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Phase angle of pgrd elements"""
        ...
    @property
    def pgrdsp(self) -> NDArray[float64]: ...
    @pgrdsp.setter
    def pgrdsp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Sine of pgrdph (auto-set)"""
        ...
    @property
    def pgrdcp(self) -> NDArray[float64]: ...
    @pgrdcp.setter
    def pgrdcp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Cosine of pgrdph (auto-set)"""
        ...
    @property
    def pgrdid(self) -> NDArray[int64]: ...
    @pgrdid.setter
    def pgrdid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Index of to 3-D potential data sets (PGRDdata)"""
        ...
    @property
    def pgrdsf(self) -> NDArray[float64]: ...
    @pgrdsf.setter
    def pgrdsf(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor to multiply 3-D potential data set
        PGRDdata. Field is scaled by (pgrdsc+pgrdsf)
        """
        ...
    @property
    def pgrdsc(self) -> NDArray[float64]: ...
    @pgrdsc.setter
    def pgrdsc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor to multiply 3-D potential data set
        PGRDdata. Field is scaled by (pgrdsc+pgrdsf)
        """
        ...
    @property
    def pgrdrr(self) -> NDArray[float64]: ...
    @pgrdrr.setter
    def pgrdrr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Radius of electrostatic quadrupole rod"""
        ...
    @property
    def pgrdrl(self) -> NDArray[float64]: ...
    @pgrdrl.setter
    def pgrdrl(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Length of electrostatic quadrupole rod"""
        ...
    @property
    def pgrdgl(self) -> NDArray[float64]: ...
    @pgrdgl.setter
    def pgrdgl(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Length of electrostatic quadrupole gap"""
        ...
    @property
    def pgrdgp(self) -> NDArray[float64]: ...
    @pgrdgp.setter
    def pgrdgp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Gap position of ESQ, only sign is used"""
        ...
    @property
    def pgrdpw(self) -> NDArray[float64]: ...
    @pgrdpw.setter
    def pgrdpw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """End plate width of electrostatic quadrupole"""
        ...
    @property
    def pgrdpa(self) -> NDArray[float64]: ...
    @pgrdpa.setter
    def pgrdpa(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """End plate aperture of electrostatic quadrupole"""
        ...
    @property
    def pgrdol(self) -> NDArray[int64]: ...
    @pgrdol.setter
    def pgrdol(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Overlap level of the element (autoset).
        Set to -1 to ignore overlaps.
        """
        ...
    @property
    def bsqgradzs(self) -> NDArray[float64]: ...
    @bsqgradzs.setter
    def bsqgradzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z starts of 3-D grid of grad B^2 field data (BSQGRADdata)"""
        ...
    @property
    def bsqgradze(self) -> NDArray[float64]: ...
    @bsqgradze.setter
    def bsqgradze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z ends of 3-D grid of grad B^2 field data (BSQGRADdata)"""
        ...
    @property
    def bsqgradxs(self) -> NDArray[float64]: ...
    @bsqgradxs.setter
    def bsqgradxs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X starts of 3-D grid of grad B^2 field data (BSQGRADdata)"""
        ...
    @property
    def bsqgradys(self) -> NDArray[float64]: ...
    @bsqgradys.setter
    def bsqgradys(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y starts of 3-D grid of grad B^2 field data (BSQGRADdata)"""
        ...
    @property
    def bsqgradap(self) -> NDArray[float64]: ...
    @bsqgradap.setter
    def bsqgradap(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in bsqgrad elements"""
        ...
    @property
    def bsqgradax(self) -> NDArray[float64]: ...
    @bsqgradax.setter
    def bsqgradax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in bsqgrad elements in x"""
        ...
    @property
    def bsqgraday(self) -> NDArray[float64]: ...
    @bsqgraday.setter
    def bsqgraday(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in bsqgrad elements in y"""
        ...
    @property
    def bsqgradox(self) -> NDArray[float64]: ...
    @bsqgradox.setter
    def bsqgradox(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset in x of bsqgrad elements"""
        ...
    @property
    def bsqgradoy(self) -> NDArray[float64]: ...
    @bsqgradoy.setter
    def bsqgradoy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset in y of bsqgrad elements"""
        ...
    @property
    def bsqgradph(self) -> NDArray[float64]: ...
    @bsqgradph.setter
    def bsqgradph(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Phase angle of bsqgrad elements"""
        ...
    @property
    def bsqgradsp(self) -> NDArray[float64]: ...
    @bsqgradsp.setter
    def bsqgradsp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Sine of bsqgradph (auto-set)"""
        ...
    @property
    def bsqgradcp(self) -> NDArray[float64]: ...
    @bsqgradcp.setter
    def bsqgradcp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Cosine of bsqgradph (auto-set)"""
        ...
    @property
    def bsqgradid(self) -> NDArray[int64]: ...
    @bsqgradid.setter
    def bsqgradid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Index of to 3-D grad B^2 field data sets (BSQGRADdata)"""
        ...
    @property
    def bsqgradsf(self) -> NDArray[float64]: ...
    @bsqgradsf.setter
    def bsqgradsf(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor to multiply 3-D grad B^2 field data set
        BSQGRADdata. Field is scaled by (bsqgradsc+bsqgradsf)
        """
        ...
    @property
    def bsqgradsc(self) -> NDArray[float64]: ...
    @bsqgradsc.setter
    def bsqgradsc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor to multiply 3-D grad B^2 field data set
        BSQGRADdata. Field is scaled by (bsqgradsc+bsqgradsf)
        """
        ...
    @property
    def bsqgradsy(self) -> NDArray[int64]: ...
    @bsqgradsy.setter
    def bsqgradsy(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Level of symmetry in the bsqgrad data.
        (0, no symmetry; 2, quadrupole)
        Defaul is no symmetry.
        """
        ...
    @property
    def bsqgradol(self) -> NDArray[int64]: ...
    @bsqgradol.setter
    def bsqgradol(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Overlap level of the element (autoset).
        Set to -1 to ignore overlaps.
        """
        ...
    @property
    def lmapzs(self) -> NDArray[float64]: ...
    @lmapzs.setter
    def lmapzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of linear map starts"""
        ...
    @property
    def lmapze(self) -> NDArray[float64]: ...
    @lmapze.setter
    def lmapze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z's of linear map ends"""
        ...
    @property
    def lmapap(self) -> NDArray[float64]: ...
    @lmapap.setter
    def lmapap(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture of map element"""
        ...
    @property
    def lmapk(self) -> NDArray[float64]: ...
    @lmapk.setter
    def lmapk(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """quad field strength"""
        ...
    @property
    def lmapangle(self) -> NDArray[float64]: ...
    @lmapangle.setter
    def lmapangle(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """bend angle"""
        ...
    @property
    def lmapax(self) -> NDArray[float64]: ...
    @lmapax.setter
    def lmapax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """alphax"""
        ...
    @property
    def lmapbx(self) -> NDArray[float64]: ...
    @lmapbx.setter
    def lmapbx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """betax"""
        ...
    @property
    def lmapdx(self) -> NDArray[float64]: ...
    @lmapdx.setter
    def lmapdx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """dispx"""
        ...
    @property
    def lmapdpx(self) -> NDArray[float64]: ...
    @lmapdpx.setter
    def lmapdpx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """disppx"""
        ...
    @property
    def lmapqx(self) -> NDArray[float64]: ...
    @lmapqx.setter
    def lmapqx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """nux"""
        ...
    @property
    def lmapxcr(self) -> NDArray[float64]: ...
    @lmapxcr.setter
    def lmapxcr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """xchrom"""
        ...
    @property
    def lmapnux(self) -> NDArray[float64]: ...
    @lmapnux.setter
    def lmapnux(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """nux"""
        ...
    @property
    def lmapay(self) -> NDArray[float64]: ...
    @lmapay.setter
    def lmapay(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """alphay"""
        ...
    @property
    def lmapby(self) -> NDArray[float64]: ...
    @lmapby.setter
    def lmapby(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """betay"""
        ...
    @property
    def lmapdy(self) -> NDArray[float64]: ...
    @lmapdy.setter
    def lmapdy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """dispy"""
        ...
    @property
    def lmapdpy(self) -> NDArray[float64]: ...
    @lmapdpy.setter
    def lmapdpy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """disppy"""
        ...
    @property
    def lmapqy(self) -> NDArray[float64]: ...
    @lmapqy.setter
    def lmapqy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """nuy"""
        ...
    @property
    def lmapycr(self) -> NDArray[float64]: ...
    @lmapycr.setter
    def lmapycr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """ychrom"""
        ...
    @property
    def lmapnuy(self) -> NDArray[float64]: ...
    @lmapnuy.setter
    def lmapnuy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """nuy"""
        ...
    @property
    def lmapeta(self) -> NDArray[float64]: ...
    @lmapeta.setter
    def lmapeta(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """eta"""
        ...
    @property
    def lmapnuz(self) -> NDArray[float64]: ...
    @lmapnuz.setter
    def lmapnuz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """nuz"""
        ...
    @property
    def lmaptype(self) -> NDArray[int64]: ...
    @lmaptype.setter
    def lmaptype(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """map element type (0=drift, 1=bend, 2=quad, 3=RFkick)"""
        ...
    @property
    def lmapol(self) -> NDArray[int64]: ...
    @lmapol.setter
    def lmapol(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Overlap level of the element (autoset).
        Set to -1 to ignore overlaps.
        """
        ...
    @property
    def pyelemzs(self) -> NDArray[float64]: ...
    @pyelemzs.setter
    def pyelemzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z start of pyelems"""
        ...
    @property
    def pyelemze(self) -> NDArray[float64]: ...
    @pyelemze.setter
    def pyelemze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z start of pyelems"""
        ...
    @property
    def pyelemid(self) -> NDArray[int64]: ...
    @pyelemid.setter
    def pyelemid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Python function id for pyelems (auto set)"""
        ...
    @property
    def pyelemap(self) -> NDArray[float64]: ...
    @pyelemap.setter
    def pyelemap(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in pyelem elements"""
        ...
    @property
    def pyelemax(self) -> NDArray[float64]: ...
    @pyelemax.setter
    def pyelemax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in pyelem elements in x"""
        ...
    @property
    def pyelemay(self) -> NDArray[float64]: ...
    @pyelemay.setter
    def pyelemay(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Aperture in pyelem elements in y"""
        ...
    @property
    def pyelemox(self) -> NDArray[float64]: ...
    @pyelemox.setter
    def pyelemox(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset in x of pyelem elements"""
        ...
    @property
    def pyelemoy(self) -> NDArray[float64]: ...
    @pyelemoy.setter
    def pyelemoy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset in y of pyelem elements"""
        ...
    @property
    def pyelemph(self) -> NDArray[float64]: ...
    @pyelemph.setter
    def pyelemph(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Phase angle of pyelem elements"""
        ...
    @property
    def pyelemot(self) -> NDArray[float64]: ...
    @pyelemot.setter
    def pyelemot(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Offset angle theta relative to the z-axis."""
        ...
    @property
    def pyelemop(self) -> NDArray[float64]: ...
    @pyelemop.setter
    def pyelemop(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Offset angle phi, rotation in the
        transverse plane.
        """
        ...
    @property
    def pyelemsp(self) -> NDArray[float64]: ...
    @pyelemsp.setter
    def pyelemsp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Sine of pyelemph (auto-set)"""
        ...
    @property
    def pyelemcp(self) -> NDArray[float64]: ...
    @pyelemcp.setter
    def pyelemcp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Cosine of pyelemph (auto-set)"""
        ...
    @property
    def pyelemsf(self) -> NDArray[float64]: ...
    @pyelemsf.setter
    def pyelemsf(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor to multiply pyelem fields.
        Field is scaled by (pyelemsc+pyelemsf)
        """
        ...
    @property
    def pyelemsc(self) -> NDArray[float64]: ...
    @pyelemsc.setter
    def pyelemsc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor to multiply pyelem fields.
        Field is scaled by (pyelemsc+pyelemsf)
        """
        ...
    @property
    def pyelemol(self) -> NDArray[int64]: ...
    @pyelemol.setter
    def pyelemol(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Overlap level of the pyelem (autoset).
        Set to -1 to ignore overlaps.
        """
        ...
    @property
    def pyelemfs(self) -> NDArray[float64]: ...
    @pyelemfs.setter
    def pyelemfs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Full Z starts of pyelem
        including rotation off z-axis (autoset)
        """
        ...
    @property
    def pyelemfe(self) -> NDArray[float64]: ...
    @pyelemfe.setter
    def pyelemfe(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Full Z ends of pyelem
        including rotation off z-axis (autoset)
        """
        ...
    @property
    def pyelemhe(self) -> NDArray[int64]: ...
    @pyelemhe.setter
    def pyelemhe(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Flags whether the pyelem element should be
        treated as hard edged. When true, residence
        corrections are done.
        """
        ...
    @property
    def nzemlt(self) -> NDArray[int64]: ...
    @nzemlt.setter
    def nzemlt(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of multipole Z data points"""
        ...
    @property
    def dzemlt(self) -> NDArray[float64]: ...
    @dzemlt.setter
    def dzemlt(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Grid cell size for multipole data"""
        ...
    @property
    def esemlt(self) -> NDArray[float64]: ...
    @esemlt.setter
    def esemlt(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Electrostatic multipoles as a function of Z"""
        ...
    @property
    def esemltp(self) -> NDArray[float64]: ...
    @esemltp.setter
    def esemltp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Axial derivatives of electrostatic multipoles
        as a function of Z. If not set by user,
        autoset via finite difference of esemlt.
        """
        ...
    @property
    def esemltph(self) -> NDArray[float64]: ...
    @esemltph.setter
    def esemltph(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Phase angle of electric multipoles"""
        ...
    @property
    def esemltphp(self) -> NDArray[float64]: ...
    @esemltphp.setter
    def esemltphp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Axial derivatives of phase angle of electric
        multipoles. If not set by user,
        autoset via finite difference of esemltph.
        """
        ...
    @property
    def emlt_n(self) -> NDArray[float64]: ...
    @emlt_n.setter
    def emlt_n(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Harmonic number of electric multipoles"""
        ...
    @property
    def emlt_v(self) -> NDArray[float64]: ...
    @emlt_v.setter
    def emlt_v(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Order of pseudomultipole of electric multipoles"""
        ...
    @property
    def nzmmlt(self) -> NDArray[int64]: ...
    @nzmmlt.setter
    def nzmmlt(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of multipole Z data points"""
        ...
    @property
    def dzmmlt(self) -> NDArray[float64]: ...
    @dzmmlt.setter
    def dzmmlt(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Grid cell size for multipole data"""
        ...
    @property
    def msmmlt(self) -> NDArray[float64]: ...
    @msmmlt.setter
    def msmmlt(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Magnetostatic multipoles as a function of Z"""
        ...
    @property
    def msmmltp(self) -> NDArray[float64]: ...
    @msmmltp.setter
    def msmmltp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Axial derivatives of magnetostatic multipoles
        as a function of Z. If not set by user,
        autoset via finite difference of msmmlt.
        """
        ...
    @property
    def msmmltph(self) -> NDArray[float64]: ...
    @msmmltph.setter
    def msmmltph(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Phase angle of magnetic multipoles"""
        ...
    @property
    def msmmltphp(self) -> NDArray[float64]: ...
    @msmmltphp.setter
    def msmmltphp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Axial derivatives of phase angle of magnetic
        multipoles. If not set by user,
        autoset via finite difference of msmmltph.
        """
        ...
    @property
    def mmlt_n(self) -> NDArray[float64]: ...
    @mmlt_n.setter
    def mmlt_n(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Harmonic number of magnetic multipoles"""
        ...
    @property
    def mmlt_v(self) -> NDArray[float64]: ...
    @mmlt_v.setter
    def mmlt_v(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Order of pseudomultipole of magnetic multipoles"""
        ...
    @property
    def egrddx(self) -> NDArray[float64]: ...
    @egrddx.setter
    def egrddx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X cell size"""
        ...
    @property
    def egrddy(self) -> NDArray[float64]: ...
    @egrddy.setter
    def egrddy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y cell size"""
        ...
    @property
    def egrddz(self) -> NDArray[float64]: ...
    @egrddz.setter
    def egrddz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z cell size"""
        ...
    @property
    def egrddxi(self) -> NDArray[float64]: ...
    @egrddxi.setter
    def egrddxi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """1 over X cell size (autoset)"""
        ...
    @property
    def egrddyi(self) -> NDArray[float64]: ...
    @egrddyi.setter
    def egrddyi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """1 over Y cell size (autoset)"""
        ...
    @property
    def egrddzi(self) -> NDArray[float64]: ...
    @egrddzi.setter
    def egrddzi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """1 over Z cell size (autoset)"""
        ...
    @property
    def egrdlx(self) -> NDArray[int64]: ...
    @egrdlx.setter
    def egrdlx(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of x points in grid used by egrd element"""
        ...
    @property
    def egrdly(self) -> NDArray[int64]: ...
    @egrdly.setter
    def egrdly(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of y points in grid used by egrd element"""
        ...
    @property
    def egrdlz(self) -> NDArray[int64]: ...
    @egrdlz.setter
    def egrdlz(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of z points in grid used by egrd element"""
        ...
    @property
    def egrdrz(self) -> NDArray[int64]: ...
    @egrdrz.setter
    def egrdrz(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """When true, data is RZ only"""
        ...
    @property
    def egrdex(self) -> NDArray[float64]: ...
    @egrdex.setter
    def egrdex(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ex"""
        ...
    @property
    def egrdey(self) -> NDArray[float64]: ...
    @egrdey.setter
    def egrdey(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ey"""
        ...
    @property
    def egrdez(self) -> NDArray[float64]: ...
    @egrdez.setter
    def egrdez(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ez"""
        ...
    @property
    def egrdpp(self) -> NDArray[float64]: ...
    @egrdpp.setter
    def egrdpp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Extra data components, the potential for example"""
        ...
    @property
    def bgrddx(self) -> NDArray[float64]: ...
    @bgrddx.setter
    def bgrddx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X cell size"""
        ...
    @property
    def bgrddy(self) -> NDArray[float64]: ...
    @bgrddy.setter
    def bgrddy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y cell size"""
        ...
    @property
    def bgrddz(self) -> NDArray[float64]: ...
    @bgrddz.setter
    def bgrddz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z cell size"""
        ...
    @property
    def bgrddxi(self) -> NDArray[float64]: ...
    @bgrddxi.setter
    def bgrddxi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """1 over X cell size (autoset)"""
        ...
    @property
    def bgrddyi(self) -> NDArray[float64]: ...
    @bgrddyi.setter
    def bgrddyi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """1 over Y cell size (autoset)"""
        ...
    @property
    def bgrddzi(self) -> NDArray[float64]: ...
    @bgrddzi.setter
    def bgrddzi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """1 over Z cell size (autoset)"""
        ...
    @property
    def bgrdlx(self) -> NDArray[int64]: ...
    @bgrdlx.setter
    def bgrdlx(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of x points in grid used by bgrd element"""
        ...
    @property
    def bgrdly(self) -> NDArray[int64]: ...
    @bgrdly.setter
    def bgrdly(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of y points in grid used by bgrd element"""
        ...
    @property
    def bgrdlz(self) -> NDArray[int64]: ...
    @bgrdlz.setter
    def bgrdlz(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of z points in grid used by bgrd element"""
        ...
    @property
    def bgrdrz(self) -> NDArray[int64]: ...
    @bgrdrz.setter
    def bgrdrz(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """When true, data is RZ only"""
        ...
    @property
    def bgrdbx(self) -> NDArray[float64]: ...
    @bgrdbx.setter
    def bgrdbx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Bx"""
        ...
    @property
    def bgrdby(self) -> NDArray[float64]: ...
    @bgrdby.setter
    def bgrdby(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """By"""
        ...
    @property
    def bgrdbz(self) -> NDArray[float64]: ...
    @bgrdbz.setter
    def bgrdbz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Bz"""
        ...
    @property
    def bsqgraddx(self) -> NDArray[float64]: ...
    @bsqgraddx.setter
    def bsqgraddx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X cell size"""
        ...
    @property
    def bsqgraddy(self) -> NDArray[float64]: ...
    @bsqgraddy.setter
    def bsqgraddy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y cell size"""
        ...
    @property
    def bsqgraddz(self) -> NDArray[float64]: ...
    @bsqgraddz.setter
    def bsqgraddz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z cell size"""
        ...
    @property
    def bsqgraddxi(self) -> NDArray[float64]: ...
    @bsqgraddxi.setter
    def bsqgraddxi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """1 over X cell size (autoset)"""
        ...
    @property
    def bsqgraddyi(self) -> NDArray[float64]: ...
    @bsqgraddyi.setter
    def bsqgraddyi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """1 over Y cell size (autoset)"""
        ...
    @property
    def bsqgraddzi(self) -> NDArray[float64]: ...
    @bsqgraddzi.setter
    def bsqgraddzi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """1 over Z cell size (autoset)"""
        ...
    @property
    def bsqgradrz(self) -> NDArray[int64]: ...
    @bsqgradrz.setter
    def bsqgradrz(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """When true, bsqgrad data is RZ only"""
        ...
    @property
    def bsqgrad(self) -> NDArray[float64]: ...
    @bsqgrad.setter
    def bsqgrad(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        B field stored in interleaved array. First dimension is changable,
        allowing option of storing additional data.
        """
        ...
    @property
    def bsqgradtemp(self) -> NDArray[float64]: ...
    @bsqgradtemp.setter
    def bsqgradtemp(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def pgrddx(self) -> NDArray[float64]: ...
    @pgrddx.setter
    def pgrddx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X cell size"""
        ...
    @property
    def pgrddy(self) -> NDArray[float64]: ...
    @pgrddy.setter
    def pgrddy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y cell size"""
        ...
    @property
    def pgrddz(self) -> NDArray[float64]: ...
    @pgrddz.setter
    def pgrddz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z cell size"""
        ...
    @property
    def pgrddxi(self) -> NDArray[float64]: ...
    @pgrddxi.setter
    def pgrddxi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """1 over X cell size (autoset)"""
        ...
    @property
    def pgrddyi(self) -> NDArray[float64]: ...
    @pgrddyi.setter
    def pgrddyi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """1 over Y cell size (autoset)"""
        ...
    @property
    def pgrddzi(self) -> NDArray[float64]: ...
    @pgrddzi.setter
    def pgrddzi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """1 over Z cell size (autoset)"""
        ...
    @property
    def pgrdlx(self) -> NDArray[int64]: ...
    @pgrdlx.setter
    def pgrdlx(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of x points in grid used by pgrd element"""
        ...
    @property
    def pgrdly(self) -> NDArray[int64]: ...
    @pgrdly.setter
    def pgrdly(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of y points in grid used by pgrd element"""
        ...
    @property
    def pgrdlz(self) -> NDArray[int64]: ...
    @pgrdlz.setter
    def pgrdlz(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of z points in grid used by pgrd element"""
        ...
    @property
    def pgrd(self) -> NDArray[float64]: ...
    @pgrd.setter
    def pgrd(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Potential"""
        ...
    @property
    def xpyelem(self) -> NDArray[float64]: ...
    @xpyelem.setter
    def xpyelem(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X positions where pyelem field is calculated"""
        ...
    @property
    def ypyelem(self) -> NDArray[float64]: ...
    @ypyelem.setter
    def ypyelem(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y positions where pyelem field is calculated"""
        ...
    @property
    def zpyelem(self) -> NDArray[float64]: ...
    @zpyelem.setter
    def zpyelem(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z positions where pyelem field is calculated"""
        ...
    @property
    def expyelem(self) -> NDArray[float64]: ...
    @expyelem.setter
    def expyelem(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ex from pyelem element"""
        ...
    @property
    def eypyelem(self) -> NDArray[float64]: ...
    @eypyelem.setter
    def eypyelem(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ey from pyelem element"""
        ...
    @property
    def ezpyelem(self) -> NDArray[float64]: ...
    @ezpyelem.setter
    def ezpyelem(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ez from pyelem element"""
        ...
    @property
    def bxpyelem(self) -> NDArray[float64]: ...
    @bxpyelem.setter
    def bxpyelem(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Bx from pyelem element"""
        ...
    @property
    def bypyelem(self) -> NDArray[float64]: ...
    @bypyelem.setter
    def bypyelem(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """By from pyelem element"""
        ...
    @property
    def bzpyelem(self) -> NDArray[float64]: ...
    @bzpyelem.setter
    def bzpyelem(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Bz from pyelem element"""
        ...
    @property
    def iipyelem(self) -> NDArray[int64]: ...
    @iipyelem.setter
    def iipyelem(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Element index for particles within the element"""
        ...
    @property
    def ippyelem(self) -> NDArray[int64]: ...
    @ippyelem.setter
    def ippyelem(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Particle index for particles within the element"""
        ...
    @property
    def idpyelem(self) -> NDArray[int64]: ...
    @idpyelem.setter
    def idpyelem(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Function id for particles within the element"""
        ...
    @property
    def fracpyelem(self) -> NDArray[float64]: ...
    @fracpyelem.setter
    def fracpyelem(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Fraction of step within the pyelem"""
        ...
    @property
    def zlmesh(self) -> NDArray[float64]: ...
    @zlmesh.setter
    def zlmesh(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """LatticeInternal Z mesh"""
        ...
    @property
    def odrftoi(self) -> NDArray[int64]: ...
    @odrftoi.setter
    def odrftoi(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for drft elements"""
        ...
    @property
    def odrftio(self) -> NDArray[int64]: ...
    @odrftio.setter
    def odrftio(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for drft elements"""
        ...
    @property
    def odrftii(self) -> NDArray[int64]: ...
    @odrftii.setter
    def odrftii(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for drft elements"""
        ...
    @property
    def odrftnn(self) -> NDArray[int64]: ...
    @odrftnn.setter
    def odrftnn(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of drft elements in overlap levels"""
        ...
    @property
    def obendoi(self) -> NDArray[int64]: ...
    @obendoi.setter
    def obendoi(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for bend elements"""
        ...
    @property
    def obendio(self) -> NDArray[int64]: ...
    @obendio.setter
    def obendio(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for bend elements"""
        ...
    @property
    def obendii(self) -> NDArray[int64]: ...
    @obendii.setter
    def obendii(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for bend elements"""
        ...
    @property
    def obendnn(self) -> NDArray[int64]: ...
    @obendnn.setter
    def obendnn(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of bend elements in overlap levels"""
        ...
    @property
    def odipooi(self) -> NDArray[int64]: ...
    @odipooi.setter
    def odipooi(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for dipo elements"""
        ...
    @property
    def odipoio(self) -> NDArray[int64]: ...
    @odipoio.setter
    def odipoio(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for dipo elements"""
        ...
    @property
    def odipoii(self) -> NDArray[int64]: ...
    @odipoii.setter
    def odipoii(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for dipo elements"""
        ...
    @property
    def odiponn(self) -> NDArray[int64]: ...
    @odiponn.setter
    def odiponn(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of dipo elements in overlap levels"""
        ...
    @property
    def oquadoi(self) -> NDArray[int64]: ...
    @oquadoi.setter
    def oquadoi(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for quad elements"""
        ...
    @property
    def oquadio(self) -> NDArray[int64]: ...
    @oquadio.setter
    def oquadio(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for quad elements"""
        ...
    @property
    def oquadii(self) -> NDArray[int64]: ...
    @oquadii.setter
    def oquadii(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for quad elements"""
        ...
    @property
    def oquadnn(self) -> NDArray[int64]: ...
    @oquadnn.setter
    def oquadnn(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of quad elements in overlap levels"""
        ...
    @property
    def osextoi(self) -> NDArray[int64]: ...
    @osextoi.setter
    def osextoi(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for sext elements"""
        ...
    @property
    def osextio(self) -> NDArray[int64]: ...
    @osextio.setter
    def osextio(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for sext elements"""
        ...
    @property
    def osextii(self) -> NDArray[int64]: ...
    @osextii.setter
    def osextii(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for sext elements"""
        ...
    @property
    def osextnn(self) -> NDArray[int64]: ...
    @osextnn.setter
    def osextnn(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of sext elements in overlap levels"""
        ...
    @property
    def oheleoi(self) -> NDArray[int64]: ...
    @oheleoi.setter
    def oheleoi(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for hele elements"""
        ...
    @property
    def oheleio(self) -> NDArray[int64]: ...
    @oheleio.setter
    def oheleio(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for hele elements"""
        ...
    @property
    def oheleii(self) -> NDArray[int64]: ...
    @oheleii.setter
    def oheleii(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for hele elements"""
        ...
    @property
    def ohelenn(self) -> NDArray[int64]: ...
    @ohelenn.setter
    def ohelenn(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of hele elements in overlap levels"""
        ...
    @property
    def oemltoi(self) -> NDArray[int64]: ...
    @oemltoi.setter
    def oemltoi(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for emlt elements"""
        ...
    @property
    def oemltio(self) -> NDArray[int64]: ...
    @oemltio.setter
    def oemltio(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for emlt elements"""
        ...
    @property
    def oemltii(self) -> NDArray[int64]: ...
    @oemltii.setter
    def oemltii(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for emlt elements"""
        ...
    @property
    def oemltnn(self) -> NDArray[int64]: ...
    @oemltnn.setter
    def oemltnn(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of emlt elements in overlap levels"""
        ...
    @property
    def ommltoi(self) -> NDArray[int64]: ...
    @ommltoi.setter
    def ommltoi(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for mmlt elements"""
        ...
    @property
    def ommltio(self) -> NDArray[int64]: ...
    @ommltio.setter
    def ommltio(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for mmlt elements"""
        ...
    @property
    def ommltii(self) -> NDArray[int64]: ...
    @ommltii.setter
    def ommltii(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for mmlt elements"""
        ...
    @property
    def ommltnn(self) -> NDArray[int64]: ...
    @ommltnn.setter
    def ommltnn(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of mmlt elements in overlap levels"""
        ...
    @property
    def oaccloi(self) -> NDArray[int64]: ...
    @oaccloi.setter
    def oaccloi(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for accl elements"""
        ...
    @property
    def oacclio(self) -> NDArray[int64]: ...
    @oacclio.setter
    def oacclio(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for accl elements"""
        ...
    @property
    def oacclii(self) -> NDArray[int64]: ...
    @oacclii.setter
    def oacclii(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for accl elements"""
        ...
    @property
    def oacclnn(self) -> NDArray[int64]: ...
    @oacclnn.setter
    def oacclnn(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of accl elements in overlap levels"""
        ...
    @property
    def oegrdoi(self) -> NDArray[int64]: ...
    @oegrdoi.setter
    def oegrdoi(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for egrd elements"""
        ...
    @property
    def oegrdio(self) -> NDArray[int64]: ...
    @oegrdio.setter
    def oegrdio(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for egrd elements"""
        ...
    @property
    def oegrdii(self) -> NDArray[int64]: ...
    @oegrdii.setter
    def oegrdii(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for egrd elements"""
        ...
    @property
    def oegrdnn(self) -> NDArray[int64]: ...
    @oegrdnn.setter
    def oegrdnn(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of egrd elements in overlap levels"""
        ...
    @property
    def obgrdoi(self) -> NDArray[int64]: ...
    @obgrdoi.setter
    def obgrdoi(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for bgrd elements"""
        ...
    @property
    def obgrdio(self) -> NDArray[int64]: ...
    @obgrdio.setter
    def obgrdio(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for bgrd elements"""
        ...
    @property
    def obgrdii(self) -> NDArray[int64]: ...
    @obgrdii.setter
    def obgrdii(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for bgrd elements"""
        ...
    @property
    def obgrdnn(self) -> NDArray[int64]: ...
    @obgrdnn.setter
    def obgrdnn(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of bgrd elements in overlap levels"""
        ...
    @property
    def opgrdoi(self) -> NDArray[int64]: ...
    @opgrdoi.setter
    def opgrdoi(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for pgrd elements"""
        ...
    @property
    def opgrdio(self) -> NDArray[int64]: ...
    @opgrdio.setter
    def opgrdio(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for pgrd elements"""
        ...
    @property
    def opgrdii(self) -> NDArray[int64]: ...
    @opgrdii.setter
    def opgrdii(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for pgrd elements"""
        ...
    @property
    def opgrdnn(self) -> NDArray[int64]: ...
    @opgrdnn.setter
    def opgrdnn(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of pgrd elements in overlap levels"""
        ...
    @property
    def obsqgradoi(self) -> NDArray[int64]: ...
    @obsqgradoi.setter
    def obsqgradoi(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for bsqgrad elements"""
        ...
    @property
    def obsqgradio(self) -> NDArray[int64]: ...
    @obsqgradio.setter
    def obsqgradio(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for bsqgrad elements"""
        ...
    @property
    def obsqgradii(self) -> NDArray[int64]: ...
    @obsqgradii.setter
    def obsqgradii(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for bsqgrad elements"""
        ...
    @property
    def obsqgradnn(self) -> NDArray[int64]: ...
    @obsqgradnn.setter
    def obsqgradnn(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of bsqgrad elements in overlap levels"""
        ...
    @property
    def olmapoi(self) -> NDArray[int64]: ...
    @olmapoi.setter
    def olmapoi(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for lmap elements"""
        ...
    @property
    def olmapio(self) -> NDArray[int64]: ...
    @olmapio.setter
    def olmapio(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for lmap elements"""
        ...
    @property
    def olmapii(self) -> NDArray[int64]: ...
    @olmapii.setter
    def olmapii(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for lmap elements"""
        ...
    @property
    def olmapnn(self) -> NDArray[int64]: ...
    @olmapnn.setter
    def olmapnn(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of lmap elements in overlap levels"""
        ...
    @property
    def opyelemoi(self) -> NDArray[int64]: ...
    @opyelemoi.setter
    def opyelemoi(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for pyelem elements"""
        ...
    @property
    def opyelemio(self) -> NDArray[int64]: ...
    @opyelemio.setter
    def opyelemio(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for pyelem elements"""
        ...
    @property
    def opyelemii(self) -> NDArray[int64]: ...
    @opyelemii.setter
    def opyelemii(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Overlap indices for pyelem elements"""
        ...
    @property
    def opyelemnn(self) -> NDArray[int64]: ...
    @opyelemnn.setter
    def opyelemnn(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of pyelem elements in overlap levels"""
        ...
    @property
    def cdrftzs(self) -> NDArray[float64]: ...
    @cdrftzs.setter
    def cdrftzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of drft starts"""
        ...
    @property
    def cdrftze(self) -> NDArray[float64]: ...
    @cdrftze.setter
    def cdrftze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of drft ends"""
        ...
    @property
    def cdrftid(self) -> NDArray[int64]: ...
    @cdrftid.setter
    def cdrftid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """by z, Index to drft arrays"""
        ...
    @property
    def cbendzs(self) -> NDArray[float64]: ...
    @cbendzs.setter
    def cbendzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of bend starts"""
        ...
    @property
    def cbendze(self) -> NDArray[float64]: ...
    @cbendze.setter
    def cbendze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of bend ends"""
        ...
    @property
    def cbendrc(self) -> NDArray[float64]: ...
    @cbendrc.setter
    def cbendrc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Radii of curvature of bends"""
        ...
    @property
    def cbendid(self) -> NDArray[int64]: ...
    @cbendid.setter
    def cbendid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """by z, Index to bend arrays"""
        ...
    @property
    def cdipozs(self) -> NDArray[float64]: ...
    @cdipozs.setter
    def cdipozs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of dipo starts"""
        ...
    @property
    def cdipoze(self) -> NDArray[float64]: ...
    @cdipoze.setter
    def cdipoze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of dipo ends"""
        ...
    @property
    def cdipoby(self) -> NDArray[float64]: ...
    @cdipoby.setter
    def cdipoby(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, By's of dipos"""
        ...
    @property
    def cdipobx(self) -> NDArray[float64]: ...
    @cdipobx.setter
    def cdipobx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Bx's of dipos"""
        ...
    @property
    def cdipota(self) -> NDArray[float64]: ...
    @cdipota.setter
    def cdipota(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, tan's of dipos entry angles"""
        ...
    @property
    def cdipotb(self) -> NDArray[float64]: ...
    @cdipotb.setter
    def cdipotb(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, tan's of dipos exit angles"""
        ...
    @property
    def cdipoex(self) -> NDArray[float64]: ...
    @cdipoex.setter
    def cdipoex(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Ex's of dipos"""
        ...
    @property
    def cdipoey(self) -> NDArray[float64]: ...
    @cdipoey.setter
    def cdipoey(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Ey's of dipos"""
        ...
    @property
    def cdipoid(self) -> NDArray[int64]: ...
    @cdipoid.setter
    def cdipoid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """by z, Index to dipo arrays"""
        ...
    @property
    def cquadzs(self) -> NDArray[float64]: ...
    @cquadzs.setter
    def cquadzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of quad starts"""
        ...
    @property
    def cquadze(self) -> NDArray[float64]: ...
    @cquadze.setter
    def cquadze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of quad ends"""
        ...
    @property
    def cquaddb(self) -> NDArray[float64]: ...
    @cquaddb.setter
    def cquaddb(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Magnetic quad fld gradients"""
        ...
    @property
    def cquadde(self) -> NDArray[float64]: ...
    @cquadde.setter
    def cquadde(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Electric quad fld gradients"""
        ...
    @property
    def cquadvx(self) -> NDArray[float64]: ...
    @cquadvx.setter
    def cquadvx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Voltage on x axis rods"""
        ...
    @property
    def cquadvy(self) -> NDArray[float64]: ...
    @cquadvy.setter
    def cquadvy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Voltage on y axis rods"""
        ...
    @property
    def cquadid(self) -> NDArray[int64]: ...
    @cquadid.setter
    def cquadid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """by z, Index to quad arrays"""
        ...
    @property
    def cqoffx(self) -> NDArray[float64]: ...
    @cqoffx.setter
    def cqoffx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, quad offset in x"""
        ...
    @property
    def cqoffy(self) -> NDArray[float64]: ...
    @cqoffy.setter
    def cqoffy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, quad offset in y"""
        ...
    @property
    def csextzs(self) -> NDArray[float64]: ...
    @csextzs.setter
    def csextzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of sextupole starts"""
        ...
    @property
    def csextze(self) -> NDArray[float64]: ...
    @csextze.setter
    def csextze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of sextupole ends"""
        ...
    @property
    def csextdb(self) -> NDArray[float64]: ...
    @csextdb.setter
    def csextdb(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, d^2 B/dx^2 of sext (6*V33)"""
        ...
    @property
    def csextde(self) -> NDArray[float64]: ...
    @csextde.setter
    def csextde(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, d^2 E/dx^2 of sext (6*V33)"""
        ...
    @property
    def csextid(self) -> NDArray[int64]: ...
    @csextid.setter
    def csextid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """by z, Index to sext arrays"""
        ...
    @property
    def cheleid(self) -> NDArray[int64]: ...
    @cheleid.setter
    def cheleid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """by z, Index to hele arrays"""
        ...
    @property
    def chelezs(self) -> NDArray[float64]: ...
    @chelezs.setter
    def chelezs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of h.e. element starts"""
        ...
    @property
    def cheleze(self) -> NDArray[float64]: ...
    @cheleze.setter
    def cheleze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of h.e. element ends"""
        ...
    @property
    def cemltzs(self) -> NDArray[float64]: ...
    @cemltzs.setter
    def cemltzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of electric mult starts"""
        ...
    @property
    def cemltze(self) -> NDArray[float64]: ...
    @cemltze.setter
    def cemltze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of electric mult ends"""
        ...
    @property
    def cemltph(self) -> NDArray[float64]: ...
    @cemltph.setter
    def cemltph(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Phase of electric mult"""
        ...
    @property
    def cemltsf(self) -> NDArray[float64]: ...
    @cemltsf.setter
    def cemltsf(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Scale factor of e.s. mult"""
        ...
    @property
    def cemltsc(self) -> NDArray[float64]: ...
    @cemltsc.setter
    def cemltsc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Scale factor of e.s. mult"""
        ...
    @property
    def cemltid(self) -> NDArray[int64]: ...
    @cemltid.setter
    def cemltid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """by z, Index of emlt arrays"""
        ...
    @property
    def cemltim(self) -> NDArray[int64]: ...
    @cemltim.setter
    def cemltim(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """by z, Index of multipole dataset"""
        ...
    @property
    def cemltox(self) -> NDArray[float64]: ...
    @cemltox.setter
    def cemltox(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Offset in x of mult centers"""
        ...
    @property
    def cemltoy(self) -> NDArray[float64]: ...
    @cemltoy.setter
    def cemltoy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Offset in y of mult centers"""
        ...
    @property
    def cemltot(self) -> NDArray[float64]: ...
    @cemltot.setter
    def cemltot(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Offset angle theta relative to the z-axis"""
        ...
    @property
    def cemltop(self) -> NDArray[float64]: ...
    @cemltop.setter
    def cemltop(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Offset angle phi, rotation in the transverse plane."""
        ...
    @property
    def cemltct(self) -> NDArray[float64]: ...
    @cemltct.setter
    def cemltct(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Cosine of theta"""
        ...
    @property
    def cemltst(self) -> NDArray[float64]: ...
    @cemltst.setter
    def cemltst(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Sine of theta"""
        ...
    @property
    def cemltcp(self) -> NDArray[float64]: ...
    @cemltcp.setter
    def cemltcp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Cosine of phi"""
        ...
    @property
    def cemltsp(self) -> NDArray[float64]: ...
    @cemltsp.setter
    def cemltsp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Sine of phi"""
        ...
    @property
    def cmmltzs(self) -> NDArray[float64]: ...
    @cmmltzs.setter
    def cmmltzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of magnetic mult starts"""
        ...
    @property
    def cmmltze(self) -> NDArray[float64]: ...
    @cmmltze.setter
    def cmmltze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of magnetic mult ends"""
        ...
    @property
    def cmmltph(self) -> NDArray[float64]: ...
    @cmmltph.setter
    def cmmltph(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Phase of magnetic mult"""
        ...
    @property
    def cmmltsf(self) -> NDArray[float64]: ...
    @cmmltsf.setter
    def cmmltsf(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Scale factor of m.s. mult"""
        ...
    @property
    def cmmltsc(self) -> NDArray[float64]: ...
    @cmmltsc.setter
    def cmmltsc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Scale factor of m.s. mult"""
        ...
    @property
    def cmmltid(self) -> NDArray[int64]: ...
    @cmmltid.setter
    def cmmltid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """by z, Index of mmlt arrays"""
        ...
    @property
    def cmmltim(self) -> NDArray[int64]: ...
    @cmmltim.setter
    def cmmltim(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """by z, Index of multipole dataset"""
        ...
    @property
    def cmmltox(self) -> NDArray[float64]: ...
    @cmmltox.setter
    def cmmltox(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Offset in x of mult centers"""
        ...
    @property
    def cmmltoy(self) -> NDArray[float64]: ...
    @cmmltoy.setter
    def cmmltoy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Offset in y of mult centers"""
        ...
    @property
    def cmmltot(self) -> NDArray[float64]: ...
    @cmmltot.setter
    def cmmltot(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Offset angle theta relative to the z-axis"""
        ...
    @property
    def cmmltop(self) -> NDArray[float64]: ...
    @cmmltop.setter
    def cmmltop(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Offset angle phi, rotation in the transverse plane."""
        ...
    @property
    def cmmltct(self) -> NDArray[float64]: ...
    @cmmltct.setter
    def cmmltct(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Cosine of theta"""
        ...
    @property
    def cmmltst(self) -> NDArray[float64]: ...
    @cmmltst.setter
    def cmmltst(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Sine of theta"""
        ...
    @property
    def cmmltcp(self) -> NDArray[float64]: ...
    @cmmltcp.setter
    def cmmltcp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Cosine of phi"""
        ...
    @property
    def cmmltsp(self) -> NDArray[float64]: ...
    @cmmltsp.setter
    def cmmltsp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Sine of phi"""
        ...
    @property
    def cacclzs(self) -> NDArray[float64]: ...
    @cacclzs.setter
    def cacclzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of accelerator gap start"""
        ...
    @property
    def cacclze(self) -> NDArray[float64]: ...
    @cacclze.setter
    def cacclze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of accelerator gap ends"""
        ...
    @property
    def cacclez(self) -> NDArray[float64]: ...
    @cacclez.setter
    def cacclez(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, const Ez's of accl gaps"""
        ...
    @property
    def cacclxw(self) -> NDArray[float64]: ...
    @cacclxw.setter
    def cacclxw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, x-weights for accl gap Ez's"""
        ...
    @property
    def cacclsw(self) -> NDArray[float64]: ...
    @cacclsw.setter
    def cacclsw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, switch for grid accel by gap"""
        ...
    @property
    def cacclid(self) -> NDArray[int64]: ...
    @cacclid.setter
    def cacclid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """by z, Index of accl arrays"""
        ...
    @property
    def cegrdzs(self) -> NDArray[float64]: ...
    @cegrdzs.setter
    def cegrdzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of 3-D E field start"""
        ...
    @property
    def cegrdze(self) -> NDArray[float64]: ...
    @cegrdze.setter
    def cegrdze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of 3-D E field end"""
        ...
    @property
    def cegrdid(self) -> NDArray[int64]: ...
    @cegrdid.setter
    def cegrdid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """by z, Index of egrd arrays"""
        ...
    @property
    def cbgrdzs(self) -> NDArray[float64]: ...
    @cbgrdzs.setter
    def cbgrdzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of 3-D B field start"""
        ...
    @property
    def cbgrdze(self) -> NDArray[float64]: ...
    @cbgrdze.setter
    def cbgrdze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of 3-D B field end"""
        ...
    @property
    def cbgrdid(self) -> NDArray[int64]: ...
    @cbgrdid.setter
    def cbgrdid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """by z, Index of bgrd arrays"""
        ...
    @property
    def cpgrdzs(self) -> NDArray[float64]: ...
    @cpgrdzs.setter
    def cpgrdzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of 3-D potential start"""
        ...
    @property
    def cpgrdze(self) -> NDArray[float64]: ...
    @cpgrdze.setter
    def cpgrdze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of 3-D potential end"""
        ...
    @property
    def cpgrdid(self) -> NDArray[int64]: ...
    @cpgrdid.setter
    def cpgrdid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """by z, Index of pgrd arrays"""
        ...
    @property
    def cbsqgradzs(self) -> NDArray[float64]: ...
    @cbsqgradzs.setter
    def cbsqgradzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of 3-D B field start"""
        ...
    @property
    def cbsqgradze(self) -> NDArray[float64]: ...
    @cbsqgradze.setter
    def cbsqgradze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of 3-D B field end"""
        ...
    @property
    def cbsqgradid(self) -> NDArray[int64]: ...
    @cbsqgradid.setter
    def cbsqgradid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """by z, Index of bsqgrad arrays"""
        ...
    @property
    def clmapzs(self) -> NDArray[float64]: ...
    @clmapzs.setter
    def clmapzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of lmap starts"""
        ...
    @property
    def clmapze(self) -> NDArray[float64]: ...
    @clmapze.setter
    def clmapze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of lmap ends"""
        ...
    @property
    def clmapid(self) -> NDArray[int64]: ...
    @clmapid.setter
    def clmapid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """by z, Index to lmap arrays"""
        ...
    @property
    def cpyelemzs(self) -> NDArray[float64]: ...
    @cpyelemzs.setter
    def cpyelemzs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of python element start"""
        ...
    @property
    def cpyelemze(self) -> NDArray[float64]: ...
    @cpyelemze.setter
    def cpyelemze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """by z, Z's of python element end"""
        ...
    @property
    def cpyelemid(self) -> NDArray[int64]: ...
    @cpyelemid.setter
    def cpyelemid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """by z, Index of python element arrays"""
        ...
    @property
    def lindrft(self) -> NDArray[int64]: ...
    @lindrft.setter
    def lindrft(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flag for when drft element in mesh"""
        ...
    @property
    def lindipo(self) -> NDArray[int64]: ...
    @lindipo.setter
    def lindipo(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flag for when dipo element in mesh"""
        ...
    @property
    def linquad(self) -> NDArray[int64]: ...
    @linquad.setter
    def linquad(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flag for when quad element in mesh"""
        ...
    @property
    def linsext(self) -> NDArray[int64]: ...
    @linsext.setter
    def linsext(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flag for when sext element in mesh"""
        ...
    @property
    def linhele(self) -> NDArray[int64]: ...
    @linhele.setter
    def linhele(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flag for when hele element in mesh"""
        ...
    @property
    def linemlt(self) -> NDArray[int64]: ...
    @linemlt.setter
    def linemlt(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flag for when emlt element in mesh"""
        ...
    @property
    def linmmlt(self) -> NDArray[int64]: ...
    @linmmlt.setter
    def linmmlt(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flag for when mmlt element in mesh"""
        ...
    @property
    def linaccl(self) -> NDArray[int64]: ...
    @linaccl.setter
    def linaccl(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flag for when accl element in mesh"""
        ...
    @property
    def linegrd(self) -> NDArray[int64]: ...
    @linegrd.setter
    def linegrd(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flag for when egrd element in mesh"""
        ...
    @property
    def linbgrd(self) -> NDArray[int64]: ...
    @linbgrd.setter
    def linbgrd(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flag for when bgrd element in mesh"""
        ...
    @property
    def linpgrd(self) -> NDArray[int64]: ...
    @linpgrd.setter
    def linpgrd(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flag for when pgrd element in mesh"""
        ...
    @property
    def linbsqgrad(self) -> NDArray[int64]: ...
    @linbsqgrad.setter
    def linbsqgrad(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flag for when bsqgrad element in mesh"""
        ...
    @property
    def linlmap(self) -> NDArray[int64]: ...
    @linlmap.setter
    def linlmap(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flag for when drft element in mesh"""
        ...
    @property
    def linpyelem(self) -> NDArray[int64]: ...
    @linpyelem.setter
    def linpyelem(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Flag for when pyelem element in mesh"""
        ...
    @property
    def rwindows(self) -> NDArray[float64]: ...
    @rwindows.setter
    def rwindows(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """radial 'window' limits for z-vz phase space plots"""
        ...
    @property
    def xwindows(self) -> NDArray[float64]: ...
    @xwindows.setter
    def xwindows(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """'window' limits for y-z phase space plots"""
        ...
    @property
    def ywindows(self) -> NDArray[float64]: ...
    @ywindows.setter
    def ywindows(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """'window' limits for x-z phase space plots"""
        ...
    @property
    def zwindows(self) -> NDArray[float64]: ...
    @zwindows.setter
    def zwindows(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        'window' limits for x-y phase space plots, emittance calcs
        Window 0 is set to full mesh at generation
        """
        ...
    @property
    def itmomnts(self) -> NDArray[int64]: ...
    @itmomnts.setter
    def itmomnts(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        time steps to do calculation of z moments and print one-liner of info;
        first 3 are a do loop
        """
        ...
    @property
    def itplps(self) -> NDArray[int64]: ...
    @itplps.setter
    def itplps(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """time steps to do full set of phase space plots; first 3 are a do loop"""
        ...
    @property
    def itplfreq(self) -> NDArray[int64]: ...
    @itplfreq.setter
    def itplfreq(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """time steps to do 'frequent' phase space plots; first 3 are a do loop"""
        ...
    @property
    def itplseldom(self) -> NDArray[int64]: ...
    @itplseldom.setter
    def itplseldom(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """time steps to do 'seldom' plots; first 3 are a do loop"""
        ...
    @property
    def itplalways(self) -> NDArray[int64]: ...
    @itplalways.setter
    def itplalways(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """time steps to do 'always' plots; first 3 are a do loop"""
        ...
    @property
    def zzmomnts(self) -> NDArray[float64]: ...
    @zzmomnts.setter
    def zzmomnts(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        z locations to do calculation of z moments and print one-liner of info;
        first 3 are a do loop
        """
        ...
    @property
    def zzplps(self) -> NDArray[float64]: ...
    @zzplps.setter
    def zzplps(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """z locations to do full set of phase space plots; first 3 are a do loop"""
        ...
    @property
    def zzplfreq(self) -> NDArray[float64]: ...
    @zzplfreq.setter
    def zzplfreq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """z locations to do 'frequent' phase space plots; first 3 are a do loop"""
        ...
    @property
    def zzplseldom(self) -> NDArray[float64]: ...
    @zzplseldom.setter
    def zzplseldom(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """z locations to do 'seldom' plots; first 3 are a do loop"""
        ...
    @property
    def zzplalways(self) -> NDArray[float64]: ...
    @zzplalways.setter
    def zzplalways(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """z locations to do 'always' plots; first 3 are a do loop"""
        ...
    @property
    def ttmomnts(self) -> NDArray[float64]: ...
    @ttmomnts.setter
    def ttmomnts(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        times to do calculation of z moments and print one-liner of info;
        first 3 are a do loop
        """
        ...
    @property
    def ttplps(self) -> NDArray[float64]: ...
    @ttplps.setter
    def ttplps(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """times to do full set of phase space plots; first 3 are a do loop"""
        ...
    @property
    def ttplfreq(self) -> NDArray[float64]: ...
    @ttplfreq.setter
    def ttplfreq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """times to do 'frequent' phase space plots; first 3 are a do loop"""
        ...
    @property
    def ttplseldom(self) -> NDArray[float64]: ...
    @ttplseldom.setter
    def ttplseldom(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """times to do 'seldom' plots; first 3 are a do loop"""
        ...
    @property
    def ttplalways(self) -> NDArray[float64]: ...
    @ttplalways.setter
    def ttplalways(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """times to do 'always' plots; first 3 are a do loop"""
        ...
    @property
    def npplot(self) -> NDArray[int64]: ...
    @npplot.setter
    def npplot(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Nominal no. of particles in each subset for phase space plots
        Actual no. plotted is float(ntopick)/inclump - np
        """
        ...
    @property
    def ipzx(self) -> NDArray[int64]: ...
    @ipzx.setter
    def ipzx(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """X vs Z ywindows"""
        ...
    @property
    def ipzy(self) -> NDArray[int64]: ...
    @ipzy.setter
    def ipzy(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Y vs Z xwindows"""
        ...
    @property
    def ipzxp(self) -> NDArray[int64]: ...
    @ipzxp.setter
    def ipzxp(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """XP vs Z ywindows"""
        ...
    @property
    def ipzyp(self) -> NDArray[int64]: ...
    @ipzyp.setter
    def ipzyp(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """YP vs Z xwindows"""
        ...
    @property
    def ipzvz(self) -> NDArray[int64]: ...
    @ipzvz.setter
    def ipzvz(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """VZ vs Z rwindows"""
        ...
    @property
    def ipzxy(self) -> NDArray[int64]: ...
    @ipzxy.setter
    def ipzxy(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """X vs Z and Y vs Z on one page ... subsets and all-particles only"""
        ...
    @property
    def ipxy(self) -> NDArray[int64]: ...
    @ipxy.setter
    def ipxy(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Y vs X zwindows"""
        ...
    @property
    def ipxxp(self) -> NDArray[int64]: ...
    @ipxxp.setter
    def ipxxp(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """XP vs X zwindows"""
        ...
    @property
    def ipyyp(self) -> NDArray[int64]: ...
    @ipyyp.setter
    def ipyyp(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """YP vs Y zwindows"""
        ...
    @property
    def ipxpyp(self) -> NDArray[int64]: ...
    @ipxpyp.setter
    def ipxpyp(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """YP vs XP zwindows"""
        ...
    @property
    def iptrace(self) -> NDArray[int64]: ...
    @iptrace.setter
    def iptrace(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def ipxxpco(self) -> NDArray[int64]: ...
    @ipxxpco.setter
    def ipxxpco(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """X vs XP in color, skip NSKIPCOL particles"""
        ...
    @property
    def ipyypco(self) -> NDArray[int64]: ...
    @ipyypco.setter
    def ipyypco(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Y vs YP in color, skip NSKIPCOL particles"""
        ...
    @property
    def depos(self) -> NDArray[bytes_]: ...
    @depos.setter
    def depos(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """
        Specifies charge deposition algorithm, 'scalar', 'vector', 'vector1',
        'direct', 'direct1', 'dspline2'.
        """
        ...
    @property
    def gamadv(self) -> NDArray[bytes_]: ...
    @gamadv.setter
    def gamadv(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """Specifies type of gamma advance, 'stndrd', 'fast 1', or 'fast 2'"""
        ...
    @property
    def pbounds(self) -> NDArray[int64]: ...
    @pbounds.setter
    def pbounds(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Type of boundaries at edge of mesh for particles,
        in order of lower, upper for x, y, z.
        """
        ...
    @property
    def nrestart(self) -> NDArray[bytes_]: ...
    @nrestart.setter
    def nrestart(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """Name of run from which this one is restarting"""
        ...
    @property
    def np_s(self) -> NDArray[int64]: ...
    @np_s.setter
    def np_s(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Number of particles by species: if zero, set to npmax; if npmax is zero,
        it is set to sum(np_s).
        """
        ...
    @property
    def a0_s(self) -> NDArray[float64]: ...
    @a0_s.setter
    def a0_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Initial beam width in x by species: if 1e+36, set to a0
        ;if a0 is zero, it is set to a0_s(1)
        """
        ...
    @property
    def ap0_s(self) -> NDArray[float64]: ...
    @ap0_s.setter
    def ap0_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Initial beam envelope vx/vz by species: if 1e+36, set to ap0
        ;if ap0 is zero, it is set to ap0_s(1)
        """
        ...
    @property
    def b0_s(self) -> NDArray[float64]: ...
    @b0_s.setter
    def b0_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Initial beam width in y by species: if 1e+36, set to b0
        ;if b0 is zero, it is set to b0_s(1)
        """
        ...
    @property
    def bp0_s(self) -> NDArray[float64]: ...
    @bp0_s.setter
    def bp0_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Initial beam envelope vy/vz by species: if 1e+36, set to bp0
        ;if bp0 is zero, it is set to bp0_s(1)
        """
        ...
    @property
    def x0_s(self) -> NDArray[float64]: ...
    @x0_s.setter
    def x0_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Initial beam centroid in x by species: if 1e+36, set to x0
        ;if x0 is zero, it is set to x0_s(1)
        """
        ...
    @property
    def xp0_s(self) -> NDArray[float64]: ...
    @xp0_s.setter
    def xp0_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Initial beam centroid vx/vz by species: if 1e+36, set to xp0
        ;if xp0 is zero, it is set to xp0_s(1)
        """
        ...
    @property
    def y0_s(self) -> NDArray[float64]: ...
    @y0_s.setter
    def y0_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Initial beam centroid in y by species: if 1e+36, set to y0
        ;if y0 is zero, it is set to y0_s(1)
        """
        ...
    @property
    def yp0_s(self) -> NDArray[float64]: ...
    @yp0_s.setter
    def yp0_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Initial beam centroid vy/vz by species: if 1e+36, set to yp0
        ;if yp0 is zero, it is set to yp0_s(1)
        """
        ...
    @property
    def aion_s(self) -> NDArray[float64]: ...
    @aion_s.setter
    def aion_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Atomic number by species: if 1e+36, set to aion
        ;if aion is zero, it is set to aion_s(1)
        """
        ...
    @property
    def ekin_s(self) -> NDArray[float64]: ...
    @ekin_s.setter
    def ekin_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Particle energy by species: if 1e+36, set to ekin
        ;if ekin is zero, it is set to ekin_s(1)
        """
        ...
    @property
    def emit_s(self) -> NDArray[float64]: ...
    @emit_s.setter
    def emit_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Emittance by species: if 1e+36, set to emit
        ;if emit is zero, it is set to emit_s(1)
        """
        ...
    @property
    def emitx_s(self) -> NDArray[float64]: ...
    @emitx_s.setter
    def emitx_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        X-Emittance by species: if 1e+36, set to xemit
        ;if emitx is zero, it is set to emitx_s(1)
        """
        ...
    @property
    def emity_s(self) -> NDArray[float64]: ...
    @emity_s.setter
    def emity_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Y-Emittance by species: if 1e+36, set to yemit
        ;if emit is zero, it is set to emity_s(1)
        """
        ...
    @property
    def emitn_s(self) -> NDArray[float64]: ...
    @emitn_s.setter
    def emitn_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Normalized emittance by species: if 1e+36, set to emitn
        ;if emitn is zero, it is set to emitn_s(1)
        """
        ...
    @property
    def emitnx_s(self) -> NDArray[float64]: ...
    @emitnx_s.setter
    def emitnx_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Normalized X-emittance by species: if 1e+36, set to emitnx
        ; if emitnx is zero, it is set to emitnx_s(1)
        """
        ...
    @property
    def emitny_s(self) -> NDArray[float64]: ...
    @emitny_s.setter
    def emitny_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Normalized Y-emittance by species: if 1e+36, set to emitny
        ; if emitny is zero, it is set to emitny_s(1)
        """
        ...
    @property
    def ibeam_s(self) -> NDArray[float64]: ...
    @ibeam_s.setter
    def ibeam_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Beam current magnitude by species: if 1e+36, set to ibeam
        ;if ibeam is zero, it is set to ibeam_s(1)
        """
        ...
    @property
    def zion_s(self) -> NDArray[float64]: ...
    @zion_s.setter
    def zion_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Charge state by species: if 1e+36, set to zion
        ;if zion is zero, it is set to zion_s(1)
        """
        ...
    @property
    def straight_s(self) -> NDArray[float64]: ...
    @straight_s.setter
    def straight_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Percent of beam that isn't cigar: if 1e+36, set to straight
        ;if straight is zero, it is set to straight_s
        """
        ...
    @property
    def vbeam_s(self) -> NDArray[float64]: ...
    @vbeam_s.setter
    def vbeam_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Particle axial velocity by species: if 1e+36, set to vbeam
        ;if vbeam is zero, it is set to vbeam_s(1)
        """
        ...
    @property
    def vtilt_s(self) -> NDArray[float64]: ...
    @vtilt_s.setter
    def vtilt_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Axial velocity tilt by species: if 1e+36, set to vtilt
        ;if vtilt is zero, it is set to vtilt_s(1)
        """
        ...
    @property
    def vthperp_s(self) -> NDArray[float64]: ...
    @vthperp_s.setter
    def vthperp_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Transverse thermal spread by species: if 1e+36, set to vthperp
        ;if vthperp is zero, it is set to vthperp_s(1)
        """
        ...
    @property
    def vthz_s(self) -> NDArray[float64]: ...
    @vthz_s.setter
    def vthz_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Axial thermal spread by species: if 1e+36, set to vthz
        ;if vthz is zero, it is set to vthz_s(1)
        """
        ...
    @property
    def zimin_s(self) -> NDArray[float64]: ...
    @zimin_s.setter
    def zimin_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Minimum initial z of beam by species: if 1e+36, set to zimin
        ;if zimin is zero, it is set to zimin_s(1)
        """
        ...
    @property
    def zimax_s(self) -> NDArray[float64]: ...
    @zimax_s.setter
    def zimax_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Maximum initial z of beam by species: if 1e+36, set to zimax
        ;if zimax is zero, it is set to zimax_s(1)
        """
        ...
    @property
    def sp_fract(self) -> NDArray[float64]: ...
    @sp_fract.setter
    def sp_fract(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """For each species, fraction of current that particles will make up."""
        ...
    @property
    def xcent_s(self) -> NDArray[float64]: ...
    @xcent_s.setter
    def xcent_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Center in X of each species"""
        ...
    @property
    def ycent_s(self) -> NDArray[float64]: ...
    @ycent_s.setter
    def ycent_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Center in Y of each species"""
        ...
    @property
    def xpcent_s(self) -> NDArray[float64]: ...
    @xpcent_s.setter
    def xpcent_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Center X' of each species"""
        ...
    @property
    def ypcent_s(self) -> NDArray[float64]: ...
    @ypcent_s.setter
    def ypcent_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Center Y' of each species"""
        ...
    @property
    def lhalfmaxwellinject(self) -> NDArray[int64]: ...
    @lhalfmaxwellinject.setter
    def lhalfmaxwellinject(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        If 1, then z velocities are injected to produce
        a half-Maxwellian distribution function;
        if 0, then rate of injection is Maxwellian
        """
        ...
    @property
    def efetch(self) -> NDArray[int64]: ...
    @efetch.setter
    def efetch(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Specifies type of fetch used to set internal E field
        1: direct calculation from phi
        2: (no longer supported)
        3: indirect calculation from pre-calculated E (finite differences of phi)
        4: energy conserving - uses nearest grid point interpolation
        Method 3 is generally fastest but requires lots of extra storage space.
        Next best is 1.
        """
        ...
    @property
    def depos_order(self) -> NDArray[int64]: ...
    @depos_order.setter
    def depos_order(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Specifies order of spline used to deposit charge/current and gather fields"""
        ...
    @property
    def zinject(self) -> NDArray[float64]: ...
    @zinject.setter
    def zinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z Start of injection in lab frame"""
        ...
    @property
    def rinject(self) -> NDArray[float64]: ...
    @rinject.setter
    def rinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Radius of source curvature"""
        ...
    @property
    def ainject(self) -> NDArray[float64]: ...
    @ainject.setter
    def ainject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Width of injection in x"""
        ...
    @property
    def binject(self) -> NDArray[float64]: ...
    @binject.setter
    def binject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Width of injection in y"""
        ...
    @property
    def ainjmin(self) -> NDArray[float64]: ...
    @ainjmin.setter
    def ainjmin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Minimum of injection in x (hole in source)"""
        ...
    @property
    def binjmin(self) -> NDArray[float64]: ...
    @binjmin.setter
    def binjmin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Minimum of injection in y (hole in source)"""
        ...
    @property
    def apinject(self) -> NDArray[float64]: ...
    @apinject.setter
    def apinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Convergence angle of injection in x"""
        ...
    @property
    def bpinject(self) -> NDArray[float64]: ...
    @bpinject.setter
    def bpinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Convergence angle of injection in y"""
        ...
    @property
    def xinject(self) -> NDArray[float64]: ...
    @xinject.setter
    def xinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X location of injection source"""
        ...
    @property
    def yinject(self) -> NDArray[float64]: ...
    @yinject.setter
    def yinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y location of injection source"""
        ...
    @property
    def xpinject(self) -> NDArray[float64]: ...
    @xpinject.setter
    def xpinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vx/Vz of injected particles"""
        ...
    @property
    def ypinject(self) -> NDArray[float64]: ...
    @ypinject.setter
    def ypinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vy/Vz of injected particles"""
        ...
    @property
    def thetainject(self) -> NDArray[float64]: ...
    @thetainject.setter
    def thetainject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """theta angle of injection source"""
        ...
    @property
    def phiinject(self) -> NDArray[float64]: ...
    @phiinject.setter
    def phiinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """phi angle of injection source"""
        ...
    @property
    def vzinject(self) -> NDArray[float64]: ...
    @vzinject.setter
    def vzinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Starting velocity.
        For inject == 1, autoset to vbeam
        """
        ...
    @property
    def finject(self) -> NDArray[float64]: ...
    @finject.setter
    def finject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Species fraction for each source"""
        ...
    @property
    def winject(self) -> NDArray[float64]: ...
    @winject.setter
    def winject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor on the particle weight when
        weighted particles are used (when wpid > 0)
        """
        ...
    @property
    def tempinject(self) -> NDArray[float64]: ...
    @tempinject.setter
    def tempinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        temperature of injection source for
        thermionic emission
        """
        ...
    @property
    def workinject(self) -> NDArray[float64]: ...
    @workinject.setter
    def workinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        work function of injection source for
        thermionic emission
        """
        ...
    @property
    def lambdarinject(self) -> NDArray[float64]: ...
    @lambdarinject.setter
    def lambdarinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Coefficient of emitted current density
        for thermionic emission
        """
        ...
    @property
    def fitexpinject(self) -> NDArray[float64]: ...
    @fitexpinject.setter
    def fitexpinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Exponential fitting factor for scaling
        between thermionic and space-charge limited
        emission
        """
        ...
    @property
    def inj_zstart(self) -> NDArray[float64]: ...
    @inj_zstart.setter
    def inj_zstart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Starting location relative to the emitting
        surface location.
        """
        ...
    @property
    def inj_d(self) -> NDArray[float64]: ...
    @inj_d.setter
    def inj_d(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Distance from surface where phi is fetched.
        In units of dz.
        """
        ...
    @property
    def inj_f(self) -> NDArray[float64]: ...
    @inj_f.setter
    def inj_f(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scaling factor on the number of particles
        injected.
        """
        ...
    @property
    def inj_dtemp(self) -> NDArray[float64]: ...
    @inj_dtemp.setter
    def inj_dtemp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Distance from surface where temperature is added.
        In units of dz.
        """
        ...
    @property
    def vinject(self) -> NDArray[float64]: ...
    @vinject.setter
    def vinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Voltage on the injection source"""
        ...
    @property
    def npinje_s(self) -> NDArray[int64]: ...
    @npinje_s.setter
    def npinje_s(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Number of particles injected each step
        for each species
        """
        ...
    @property
    def rnpinje_s(self) -> NDArray[float64]: ...
    @rnpinje_s.setter
    def rnpinje_s(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Number of particles to inject each step
        for each species (do not need to be integers).
        Only used when inject==1.
        """
        ...
    @property
    def npinjtmp(self) -> NDArray[int64]: ...
    @npinjtmp.setter
    def npinjtmp(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Temporary for saving actual number of
        particles injected for inject=1. Only meaningful
        in parallel version.
        """
        ...
    @property
    def jmininj(self) -> NDArray[float64]: ...
    @jmininj.setter
    def jmininj(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Minimum current density emited from the
        source.
        """
        ...
    @property
    def jmaxinj(self) -> NDArray[float64]: ...
    @jmaxinj.setter
    def jmaxinj(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Maximum current density emittable from
        the source.
        """
        ...
    @property
    def ztinjmn(self) -> NDArray[float64]: ...
    @ztinjmn.setter
    def ztinjmn(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Minimum z extent of transverse injection."""
        ...
    @property
    def ztinjmx(self) -> NDArray[float64]: ...
    @ztinjmx.setter
    def ztinjmx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Maximum z extent of transverse injection."""
        ...
    @property
    def dztinj(self) -> NDArray[float64]: ...
    @dztinj.setter
    def dztinj(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Step size in z of the transverse injection arrays"""
        ...
    @property
    def nztinj(self) -> NDArray[int64]: ...
    @nztinj.setter
    def nztinj(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of longitudinal points for transverse injection"""
        ...
    @property
    def atinject(self) -> NDArray[float64]: ...
    @atinject.setter
    def atinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X Radius of transverse emitting surface."""
        ...
    @property
    def btinject(self) -> NDArray[float64]: ...
    @btinject.setter
    def btinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y Radius of transverse emitting surface."""
        ...
    @property
    def atinjectz(self) -> NDArray[float64]: ...
    @atinjectz.setter
    def atinjectz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        X Radius as a function of z of transverse
        emitting surface.
        """
        ...
    @property
    def btinjectz(self) -> NDArray[float64]: ...
    @btinjectz.setter
    def btinjectz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Y Radius as a function of z of transverse
        emitting surface.
        """
        ...
    @property
    def thetamintinj(self) -> NDArray[float64]: ...
    @thetamintinj.setter
    def thetamintinj(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Minimum angle of transverse emitting surface
        Defaults to 0.
        """
        ...
    @property
    def thetamaxtinj(self) -> NDArray[float64]: ...
    @thetamaxtinj.setter
    def thetamaxtinj(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Maximum angle of transverse emitting surface
        Defaults to 2*pi.
        """
        ...
    @property
    def ltinj_outward(self) -> NDArray[int64]: ...
    @ltinj_outward.setter
    def ltinj_outward(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        When true, the direction of injection is
        outward, otherwise inward.
        """
        ...
    @property
    def nttinj(self) -> NDArray[int64]: ...
    @nttinj.setter
    def nttinj(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Number of azimuthal points that transverse
        injection is broken down into.
        Automatically calculated.
        """
        ...
    @property
    def vtinject(self) -> NDArray[float64]: ...
    @vtinject.setter
    def vtinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Voltage on transverse emitting surface."""
        ...
    @property
    def ftinject(self) -> NDArray[float64]: ...
    @ftinject.setter
    def ftinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Species fractions for transverse emitting surface"""
        ...
    @property
    def xtinject(self) -> NDArray[float64]: ...
    @xtinject.setter
    def xtinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X location of center of transverse emitting surface"""
        ...
    @property
    def ytinject(self) -> NDArray[float64]: ...
    @ytinject.setter
    def ytinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y location of center of transverse emitting surface"""
        ...
    @property
    def vztinject(self) -> NDArray[float64]: ...
    @vztinject.setter
    def vztinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Starting velocity.
        For inject == 1, autoset to vbeam
        """
        ...
    @property
    def wtinject(self) -> NDArray[float64]: ...
    @wtinject.setter
    def wtinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Scale factor on the particle weight when
        weighted particles are used (when wpid > 0)
        """
        ...
    @property
    def ntinject(self) -> NDArray[int64]: ...
    @ntinject.setter
    def ntinject(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Number of particles injected off of the
        transverse injection sources.
        """
        ...
    @property
    def jmaxtinj(self) -> NDArray[float64]: ...
    @jmaxtinj.setter
    def jmaxtinj(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Maximum injected current for transverse injection."""
        ...
    @property
    def tinj_phi(self) -> NDArray[float64]: ...
    @tinj_phi.setter
    def tinj_phi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Grid holding the potential drop for transverse emitting surfaces"""
        ...
    @property
    def tinj_npactual(self) -> NDArray[float64]: ...
    @tinj_npactual.setter
    def tinj_npactual(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Grid holding the number of particles injected on transverse surface."""
        ...
    @property
    def tinjprev(self) -> NDArray[float64]: ...
    @tinjprev.setter
    def tinjprev(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Grid holding number of particles injected on transverse surface
        on previous time step. Only used when inject=2
        """
        ...
    @property
    def zplmesh(self) -> NDArray[float64]: ...
    @zplmesh.setter
    def zplmesh(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z mesh used for qtys in group Z_arrays"""
        ...
    @property
    def egap(self) -> NDArray[float64]: ...
    @egap.setter
    def egap(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Gap electric field (smeared in z)"""
        ...
    @property
    def linechg(self) -> NDArray[float64]: ...
    @linechg.setter
    def linechg(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Line charge density"""
        ...
    @property
    def vzofz(self) -> NDArray[float64]: ...
    @vzofz.setter
    def vzofz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean axial speed vs z"""
        ...
    @property
    def rhoax(self) -> NDArray[float64]: ...
    @rhoax.setter
    def rhoax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """charge density on axis"""
        ...
    @property
    def phiax(self) -> NDArray[float64]: ...
    @phiax.setter
    def phiax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """potential on axis"""
        ...
    @property
    def ezax(self) -> NDArray[float64]: ...
    @ezax.setter
    def ezax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """space charge E field on axis"""
        ...
    @property
    def eearsofz(self) -> NDArray[float64]: ...
    @eearsofz.setter
    def eearsofz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """confining Eears, as a function of z"""
        ...
    @property
    def prwallz(self) -> NDArray[float64]: ...
    @prwallz.setter
    def prwallz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Radius at which particles are absorbed"""
        ...
    @property
    def prwallxz(self) -> NDArray[float64]: ...
    @prwallxz.setter
    def prwallxz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X of center of cylindrical wall"""
        ...
    @property
    def prwallyz(self) -> NDArray[float64]: ...
    @prwallyz.setter
    def prwallyz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y of center of cylindrical wall"""
        ...
    @property
    def prwelipz(self) -> NDArray[float64]: ...
    @prwelipz.setter
    def prwelipz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Ellipticity of cylindrical wall
        (ay = prwelipz*ax)
        """
        ...
    @property
    def lamkreal(self) -> NDArray[float64]: ...
    @lamkreal.setter
    def lamkreal(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Real part of FFT of lambda"""
        ...
    @property
    def lamkimag(self) -> NDArray[float64]: ...
    @lamkimag.setter
    def lamkimag(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Imaginary part of FFT of lambda"""
        ...
    @property
    def curr(self) -> NDArray[float64]: ...
    @curr.setter
    def curr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Beam current"""
        ...
    @property
    def lostpars(self) -> NDArray[int64]: ...
    @lostpars.setter
    def lostpars(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """number of lost particles by zcells"""
        ...
    @property
    def xmaxz(self) -> NDArray[float64]: ...
    @xmaxz.setter
    def xmaxz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        z-dependent locations used 
        to remove particles outside a rectangular region.
        """
        ...
    @property
    def xminz(self) -> NDArray[float64]: ...
    @xminz.setter
    def xminz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        z-dependent locations used
        to remove particles outside a rectangular region.
        """
        ...
    @property
    def ymaxz(self) -> NDArray[float64]: ...
    @ymaxz.setter
    def ymaxz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        z-dependent locations used
        to remove particles outside a rectangular region.
        """
        ...
    @property
    def yminz(self) -> NDArray[float64]: ...
    @yminz.setter
    def yminz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        z-dependent locations used 
        to remove particles outside a rectangular region.
        """
        ...
    @property
    def npsim(self) -> NDArray[float64]: ...
    @npsim.setter
    def npsim(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Total no. of simulation particles in window"""
        ...
    @property
    def pnum(self) -> NDArray[float64]: ...
    @pnum.setter
    def pnum(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Total no. of physical particles in window"""
        ...
    @property
    def xbar(self) -> NDArray[float64]: ...
    @xbar.setter
    def xbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean X coordinate in window"""
        ...
    @property
    def ybar(self) -> NDArray[float64]: ...
    @ybar.setter
    def ybar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Y coordinate in window"""
        ...
    @property
    def zbar(self) -> NDArray[float64]: ...
    @zbar.setter
    def zbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean axial location in window"""
        ...
    @property
    def xpbar(self) -> NDArray[float64]: ...
    @xpbar.setter
    def xpbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean X' in window"""
        ...
    @property
    def ypbar(self) -> NDArray[float64]: ...
    @ypbar.setter
    def ypbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Y' in window"""
        ...
    @property
    def vxbar(self) -> NDArray[float64]: ...
    @vxbar.setter
    def vxbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Vx in window"""
        ...
    @property
    def vybar(self) -> NDArray[float64]: ...
    @vybar.setter
    def vybar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Vy in window"""
        ...
    @property
    def vzbar(self) -> NDArray[float64]: ...
    @vzbar.setter
    def vzbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Vz in window"""
        ...
    @property
    def xybar(self) -> NDArray[float64]: ...
    @xybar.setter
    def xybar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of X and Y in window"""
        ...
    @property
    def xypbar(self) -> NDArray[float64]: ...
    @xypbar.setter
    def xypbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of X and Y'"""
        ...
    @property
    def yxpbar(self) -> NDArray[float64]: ...
    @yxpbar.setter
    def yxpbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Y and X'"""
        ...
    @property
    def xpypbar(self) -> NDArray[float64]: ...
    @xpypbar.setter
    def xpypbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of X' and Y'"""
        ...
    @property
    def xvybar(self) -> NDArray[float64]: ...
    @xvybar.setter
    def xvybar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of X and Vy"""
        ...
    @property
    def yvxbar(self) -> NDArray[float64]: ...
    @yvxbar.setter
    def yvxbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Y and Vx"""
        ...
    @property
    def vxvybar(self) -> NDArray[float64]: ...
    @vxvybar.setter
    def vxvybar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Vx and Vy"""
        ...
    @property
    def xsqbar(self) -> NDArray[float64]: ...
    @xsqbar.setter
    def xsqbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean X-squared in window"""
        ...
    @property
    def ysqbar(self) -> NDArray[float64]: ...
    @ysqbar.setter
    def ysqbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Y-squared in window"""
        ...
    @property
    def zsqbar(self) -> NDArray[float64]: ...
    @zsqbar.setter
    def zsqbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Z-squared in window"""
        ...
    @property
    def xpsqbar(self) -> NDArray[float64]: ...
    @xpsqbar.setter
    def xpsqbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean X' squared in window"""
        ...
    @property
    def ypsqbar(self) -> NDArray[float64]: ...
    @ypsqbar.setter
    def ypsqbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Y' squared in window"""
        ...
    @property
    def vxsqbar(self) -> NDArray[float64]: ...
    @vxsqbar.setter
    def vxsqbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Vx squared in window"""
        ...
    @property
    def vysqbar(self) -> NDArray[float64]: ...
    @vysqbar.setter
    def vysqbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Vy squared in window"""
        ...
    @property
    def vzsqbar(self) -> NDArray[float64]: ...
    @vzsqbar.setter
    def vzsqbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Vz squared in window"""
        ...
    @property
    def xxpbar(self) -> NDArray[float64]: ...
    @xxpbar.setter
    def xxpbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of X and X' in window"""
        ...
    @property
    def yypbar(self) -> NDArray[float64]: ...
    @yypbar.setter
    def yypbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Y and Y' in window"""
        ...
    @property
    def xvxbar(self) -> NDArray[float64]: ...
    @xvxbar.setter
    def xvxbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of X and Vx in window"""
        ...
    @property
    def yvybar(self) -> NDArray[float64]: ...
    @yvybar.setter
    def yvybar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Y and Vy in window"""
        ...
    @property
    def zvzbar(self) -> NDArray[float64]: ...
    @zvzbar.setter
    def zvzbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Z and Vz in window"""
        ...
    @property
    def xvzbar(self) -> NDArray[float64]: ...
    @xvzbar.setter
    def xvzbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of X and Vz in window"""
        ...
    @property
    def yvzbar(self) -> NDArray[float64]: ...
    @yvzbar.setter
    def yvzbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Y and Vz in window"""
        ...
    @property
    def vxvzbar(self) -> NDArray[float64]: ...
    @vxvzbar.setter
    def vxvzbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Vx and Vz in window"""
        ...
    @property
    def vyvzbar(self) -> NDArray[float64]: ...
    @vyvzbar.setter
    def vyvzbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Vy and Vz in window"""
        ...
    @property
    def xrms(self) -> NDArray[float64]: ...
    @xrms.setter
    def xrms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """RMS X in window"""
        ...
    @property
    def yrms(self) -> NDArray[float64]: ...
    @yrms.setter
    def yrms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """RMS Y in window"""
        ...
    @property
    def zrms(self) -> NDArray[float64]: ...
    @zrms.setter
    def zrms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """RMS Z in window"""
        ...
    @property
    def rrms(self) -> NDArray[float64]: ...
    @rrms.setter
    def rrms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """RMS R in window"""
        ...
    @property
    def xprms(self) -> NDArray[float64]: ...
    @xprms.setter
    def xprms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """RMS X' in window"""
        ...
    @property
    def yprms(self) -> NDArray[float64]: ...
    @yprms.setter
    def yprms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """RMS Y' in window"""
        ...
    @property
    def epsx(self) -> NDArray[float64]: ...
    @epsx.setter
    def epsx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X-X' emittance"""
        ...
    @property
    def epsy(self) -> NDArray[float64]: ...
    @epsy.setter
    def epsy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y-Y' emittance"""
        ...
    @property
    def epsz(self) -> NDArray[float64]: ...
    @epsz.setter
    def epsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z-Z' emittance"""
        ...
    @property
    def epsnx(self) -> NDArray[float64]: ...
    @epsnx.setter
    def epsnx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X-Vx normalized emittance"""
        ...
    @property
    def epsny(self) -> NDArray[float64]: ...
    @epsny.setter
    def epsny(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y-Vy normalized emittance"""
        ...
    @property
    def epsnz(self) -> NDArray[float64]: ...
    @epsnz.setter
    def epsnz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z-Vz normalized emittance"""
        ...
    @property
    def epsr(self) -> NDArray[float64]: ...
    @epsr.setter
    def epsr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized axisymmetric emittance"""
        ...
    @property
    def epsg(self) -> NDArray[float64]: ...
    @epsg.setter
    def epsg(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized emittance"""
        ...
    @property
    def epsh(self) -> NDArray[float64]: ...
    @epsh.setter
    def epsh(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized emittance"""
        ...
    @property
    def epsnr(self) -> NDArray[float64]: ...
    @epsnr.setter
    def epsnr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Generalized axisymmetric
        normalized emittance
        """
        ...
    @property
    def epsng(self) -> NDArray[float64]: ...
    @epsng.setter
    def epsng(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized normalized emittance"""
        ...
    @property
    def epsnh(self) -> NDArray[float64]: ...
    @epsnh.setter
    def epsnh(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized normalized emittance"""
        ...
    @property
    def vxrms(self) -> NDArray[float64]: ...
    @vxrms.setter
    def vxrms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True RMS Vx in window"""
        ...
    @property
    def vyrms(self) -> NDArray[float64]: ...
    @vyrms.setter
    def vyrms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True RMS Vy in window"""
        ...
    @property
    def vzrms(self) -> NDArray[float64]: ...
    @vzrms.setter
    def vzrms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True RMS Vz in window"""
        ...
    @property
    def rhomid(self) -> NDArray[float64]: ...
    @rhomid.setter
    def rhomid(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Charge dens. on axis at ctr of window"""
        ...
    @property
    def rhomax(self) -> NDArray[float64]: ...
    @rhomax.setter
    def rhomax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Charge dens. max-over-X,Y at ctr of win."""
        ...
    @property
    def zmntmesh(self) -> NDArray[float64]: ...
    @zmntmesh.setter
    def zmntmesh(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z mesh associated with Z moments"""
        ...
    @property
    def zmmntsq(self) -> NDArray[float64]: ...
    @zmmntsq.setter
    def zmmntsq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Particle charge of species associated with
        the moments
        """
        ...
    @property
    def zmmntsm(self) -> NDArray[float64]: ...
    @zmmntsm.setter
    def zmmntsm(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Particle mass of species associated with
        the moments
        """
        ...
    @property
    def zmmntsw(self) -> NDArray[float64]: ...
    @zmmntsw.setter
    def zmmntsw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Particle weight of species associated with
        the moments
        """
        ...
    @property
    def zmomentscalculated(self) -> NDArray[int64]: ...
    @zmomentscalculated.setter
    def zmomentscalculated(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Set to true if the moments for
        that species has been calculated
        """
        ...
    @property
    def npsimz(self) -> NDArray[float64]: ...
    @npsimz.setter
    def npsimz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """No. of simulation particles at grid point"""
        ...
    @property
    def pnumz(self) -> NDArray[float64]: ...
    @pnumz.setter
    def pnumz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """No. of physical particles at grid point"""
        ...
    @property
    def xbarz(self) -> NDArray[float64]: ...
    @xbarz.setter
    def xbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean X coordinate at grid point"""
        ...
    @property
    def ybarz(self) -> NDArray[float64]: ...
    @ybarz.setter
    def ybarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Y coordinate at grid point"""
        ...
    @property
    def zbarz(self) -> NDArray[float64]: ...
    @zbarz.setter
    def zbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean axial location at grid point"""
        ...
    @property
    def xpbarz(self) -> NDArray[float64]: ...
    @xpbarz.setter
    def xpbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean X' at grid point"""
        ...
    @property
    def ypbarz(self) -> NDArray[float64]: ...
    @ypbarz.setter
    def ypbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Y' at grid point"""
        ...
    @property
    def vxbarz(self) -> NDArray[float64]: ...
    @vxbarz.setter
    def vxbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Vx at grid point"""
        ...
    @property
    def vybarz(self) -> NDArray[float64]: ...
    @vybarz.setter
    def vybarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Vy at grid point"""
        ...
    @property
    def vzbarz(self) -> NDArray[float64]: ...
    @vzbarz.setter
    def vzbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Vz at grid point"""
        ...
    @property
    def xybarz(self) -> NDArray[float64]: ...
    @xybarz.setter
    def xybarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of X and Y at grid point"""
        ...
    @property
    def xypbarz(self) -> NDArray[float64]: ...
    @xypbarz.setter
    def xypbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of X and Y' at grid point"""
        ...
    @property
    def yxpbarz(self) -> NDArray[float64]: ...
    @yxpbarz.setter
    def yxpbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Y and X' at grid point"""
        ...
    @property
    def xpypbarz(self) -> NDArray[float64]: ...
    @xpypbarz.setter
    def xpypbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of X' and Y' at grid point"""
        ...
    @property
    def xvybarz(self) -> NDArray[float64]: ...
    @xvybarz.setter
    def xvybarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of X and Vy at grid point"""
        ...
    @property
    def yvxbarz(self) -> NDArray[float64]: ...
    @yvxbarz.setter
    def yvxbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Y and Vx at grid point"""
        ...
    @property
    def vxvybarz(self) -> NDArray[float64]: ...
    @vxvybarz.setter
    def vxvybarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Vx and Vy at grid point"""
        ...
    @property
    def xsqbarz(self) -> NDArray[float64]: ...
    @xsqbarz.setter
    def xsqbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean X-squared at grid point"""
        ...
    @property
    def ysqbarz(self) -> NDArray[float64]: ...
    @ysqbarz.setter
    def ysqbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Y-squared at grid point"""
        ...
    @property
    def zsqbarz(self) -> NDArray[float64]: ...
    @zsqbarz.setter
    def zsqbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Z-squared at grid point"""
        ...
    @property
    def xpsqbarz(self) -> NDArray[float64]: ...
    @xpsqbarz.setter
    def xpsqbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean X' squared at grid point"""
        ...
    @property
    def ypsqbarz(self) -> NDArray[float64]: ...
    @ypsqbarz.setter
    def ypsqbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Y' squared at grid point"""
        ...
    @property
    def vxsqbarz(self) -> NDArray[float64]: ...
    @vxsqbarz.setter
    def vxsqbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Vx squared at grid point"""
        ...
    @property
    def vysqbarz(self) -> NDArray[float64]: ...
    @vysqbarz.setter
    def vysqbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Vy squared at grid point"""
        ...
    @property
    def vzsqbarz(self) -> NDArray[float64]: ...
    @vzsqbarz.setter
    def vzsqbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean Vz squared at grid point"""
        ...
    @property
    def xxpbarz(self) -> NDArray[float64]: ...
    @xxpbarz.setter
    def xxpbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of X and X' at grid point"""
        ...
    @property
    def yypbarz(self) -> NDArray[float64]: ...
    @yypbarz.setter
    def yypbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Y and Y' at grid point"""
        ...
    @property
    def xvxbarz(self) -> NDArray[float64]: ...
    @xvxbarz.setter
    def xvxbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of X and Vx at grid point"""
        ...
    @property
    def yvybarz(self) -> NDArray[float64]: ...
    @yvybarz.setter
    def yvybarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Y and Vy at grid point"""
        ...
    @property
    def zvzbarz(self) -> NDArray[float64]: ...
    @zvzbarz.setter
    def zvzbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Z and Vz at grid point"""
        ...
    @property
    def xvzbarz(self) -> NDArray[float64]: ...
    @xvzbarz.setter
    def xvzbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of X and Vz at grid point"""
        ...
    @property
    def yvzbarz(self) -> NDArray[float64]: ...
    @yvzbarz.setter
    def yvzbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Y and Vz at grid point"""
        ...
    @property
    def vxvzbarz(self) -> NDArray[float64]: ...
    @vxvzbarz.setter
    def vxvzbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Vx and Vz at grid point"""
        ...
    @property
    def vyvzbarz(self) -> NDArray[float64]: ...
    @vyvzbarz.setter
    def vyvzbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean product of Vy and Vz at grid point"""
        ...
    @property
    def xrmsz(self) -> NDArray[float64]: ...
    @xrmsz.setter
    def xrmsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """RMS X at grid point"""
        ...
    @property
    def yrmsz(self) -> NDArray[float64]: ...
    @yrmsz.setter
    def yrmsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """RMS Y at grid point"""
        ...
    @property
    def zrmsz(self) -> NDArray[float64]: ...
    @zrmsz.setter
    def zrmsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """RMS Z at grid point"""
        ...
    @property
    def rrmsz(self) -> NDArray[float64]: ...
    @rrmsz.setter
    def rrmsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """RMS R at grid point"""
        ...
    @property
    def xprmsz(self) -> NDArray[float64]: ...
    @xprmsz.setter
    def xprmsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """RMS X' at grid point"""
        ...
    @property
    def yprmsz(self) -> NDArray[float64]: ...
    @yprmsz.setter
    def yprmsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """RMS Y' at grid point"""
        ...
    @property
    def epsxz(self) -> NDArray[float64]: ...
    @epsxz.setter
    def epsxz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X-X' emittance at grid point"""
        ...
    @property
    def epsyz(self) -> NDArray[float64]: ...
    @epsyz.setter
    def epsyz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y-Y' emittance at grid point"""
        ...
    @property
    def epszz(self) -> NDArray[float64]: ...
    @epszz.setter
    def epszz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z-Z' emittance at grid point"""
        ...
    @property
    def epsnxz(self) -> NDArray[float64]: ...
    @epsnxz.setter
    def epsnxz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X-Vx normalized emittance at grid point"""
        ...
    @property
    def epsnyz(self) -> NDArray[float64]: ...
    @epsnyz.setter
    def epsnyz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y-Vy normalized emittance at grid point"""
        ...
    @property
    def epsnzz(self) -> NDArray[float64]: ...
    @epsnzz.setter
    def epsnzz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z-Vz normalized emittance at grid point"""
        ...
    @property
    def epsrz(self) -> NDArray[float64]: ...
    @epsrz.setter
    def epsrz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Generalized axisymmetric
        emittance on grid
        """
        ...
    @property
    def epsgz(self) -> NDArray[float64]: ...
    @epsgz.setter
    def epsgz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized emittance on grid"""
        ...
    @property
    def epshz(self) -> NDArray[float64]: ...
    @epshz.setter
    def epshz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized emittance on grid"""
        ...
    @property
    def epsnrz(self) -> NDArray[float64]: ...
    @epsnrz.setter
    def epsnrz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Generalized axisymmetric
        normalized emittance on grid
        """
        ...
    @property
    def epsngz(self) -> NDArray[float64]: ...
    @epsngz.setter
    def epsngz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized normalized emittance on grid"""
        ...
    @property
    def epsnhz(self) -> NDArray[float64]: ...
    @epsnhz.setter
    def epsnhz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized normalized emittance on grid"""
        ...
    @property
    def vxrmsz(self) -> NDArray[float64]: ...
    @vxrmsz.setter
    def vxrmsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True RMS Vx at grid point"""
        ...
    @property
    def vyrmsz(self) -> NDArray[float64]: ...
    @vyrmsz.setter
    def vyrmsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True RMS Vy at grid point"""
        ...
    @property
    def vzrmsz(self) -> NDArray[float64]: ...
    @vzrmsz.setter
    def vzrmsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True RMS Vz at grid point"""
        ...
    @property
    def rhomidz(self) -> NDArray[float64]: ...
    @rhomidz.setter
    def rhomidz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Charge dens. on axis at grid point"""
        ...
    @property
    def rhomaxz(self) -> NDArray[float64]: ...
    @rhomaxz.setter
    def rhomaxz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Charge dens. max-over-X,Y at grid point"""
        ...
    @property
    def tempmaxp(self) -> NDArray[float64]: ...
    @tempmaxp.setter
    def tempmaxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temporary work array"""
        ...
    @property
    def tempminp(self) -> NDArray[float64]: ...
    @tempminp.setter
    def tempminp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temporary work array"""
        ...
    @property
    def tempzmmnts0(self) -> NDArray[float64]: ...
    @tempzmmnts0.setter
    def tempzmmnts0(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temporary work array"""
        ...
    @property
    def tempzmmnts(self) -> NDArray[float64]: ...
    @tempzmmnts.setter
    def tempzmmnts(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Temporary work array"""
        ...
    @property
    def zlw(self) -> NDArray[float64]: ...
    @zlw.setter
    def zlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """z for lab windows"""
        ...
    @property
    def ilabwn(self) -> NDArray[int64]: ...
    @ilabwn.setter
    def ilabwn(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of times lab frame moments have been calculated"""
        ...
    @property
    def timelw(self) -> NDArray[float64]: ...
    @timelw.setter
    def timelw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Time in lab frame"""
        ...
    @property
    def npsimlw(self) -> NDArray[float64]: ...
    @npsimlw.setter
    def npsimlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Number of simulation particles in lab frame"""
        ...
    @property
    def pnumlw(self) -> NDArray[float64]: ...
    @pnumlw.setter
    def pnumlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Number of physical particles in lab frame"""
        ...
    @property
    def xbarlw(self) -> NDArray[float64]: ...
    @xbarlw.setter
    def xbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X bar in lab frame"""
        ...
    @property
    def ybarlw(self) -> NDArray[float64]: ...
    @ybarlw.setter
    def ybarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y bar in lab frame"""
        ...
    @property
    def zbarlw(self) -> NDArray[float64]: ...
    @zbarlw.setter
    def zbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z bar in lab frame"""
        ...
    @property
    def xpbarlw(self) -> NDArray[float64]: ...
    @xpbarlw.setter
    def xpbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X' bar in lab frame"""
        ...
    @property
    def ypbarlw(self) -> NDArray[float64]: ...
    @ypbarlw.setter
    def ypbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y' bar in lab frame"""
        ...
    @property
    def vxbarlw(self) -> NDArray[float64]: ...
    @vxbarlw.setter
    def vxbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vx bar in lab frame"""
        ...
    @property
    def vybarlw(self) -> NDArray[float64]: ...
    @vybarlw.setter
    def vybarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vy bar in lab frame"""
        ...
    @property
    def vzbarlw(self) -> NDArray[float64]: ...
    @vzbarlw.setter
    def vzbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vz bar in lab frame"""
        ...
    @property
    def xybarlw(self) -> NDArray[float64]: ...
    @xybarlw.setter
    def xybarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """XY bar in lab frame"""
        ...
    @property
    def xypbarlw(self) -> NDArray[float64]: ...
    @xypbarlw.setter
    def xypbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """XY' bar in lab frame"""
        ...
    @property
    def yxpbarlw(self) -> NDArray[float64]: ...
    @yxpbarlw.setter
    def yxpbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """YX' bar in lab frame"""
        ...
    @property
    def xpypbarlw(self) -> NDArray[float64]: ...
    @xpypbarlw.setter
    def xpypbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X'Y' bar in lab frame"""
        ...
    @property
    def xvybarlw(self) -> NDArray[float64]: ...
    @xvybarlw.setter
    def xvybarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """XVy bar in lab frame"""
        ...
    @property
    def yvxbarlw(self) -> NDArray[float64]: ...
    @yvxbarlw.setter
    def yvxbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """YVx bar in lab frame"""
        ...
    @property
    def vxvybarlw(self) -> NDArray[float64]: ...
    @vxvybarlw.setter
    def vxvybarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """VxVy bar in lab frame"""
        ...
    @property
    def xsqbarlw(self) -> NDArray[float64]: ...
    @xsqbarlw.setter
    def xsqbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """XX bar in lab frame"""
        ...
    @property
    def ysqbarlw(self) -> NDArray[float64]: ...
    @ysqbarlw.setter
    def ysqbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """YY bar in lab frame"""
        ...
    @property
    def zsqbarlw(self) -> NDArray[float64]: ...
    @zsqbarlw.setter
    def zsqbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """ZZ bar in lab frame"""
        ...
    @property
    def xpsqbarlw(self) -> NDArray[float64]: ...
    @xpsqbarlw.setter
    def xpsqbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X'X' bar in lab frame"""
        ...
    @property
    def ypsqbarlw(self) -> NDArray[float64]: ...
    @ypsqbarlw.setter
    def ypsqbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y'Y' bar in lab frame"""
        ...
    @property
    def vxsqbarlw(self) -> NDArray[float64]: ...
    @vxsqbarlw.setter
    def vxsqbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """VxVx bar in lab frame"""
        ...
    @property
    def vysqbarlw(self) -> NDArray[float64]: ...
    @vysqbarlw.setter
    def vysqbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """VyVy bar in lab frame"""
        ...
    @property
    def vzsqbarlw(self) -> NDArray[float64]: ...
    @vzsqbarlw.setter
    def vzsqbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vz*Vz bar in lab frame"""
        ...
    @property
    def xxpbarlw(self) -> NDArray[float64]: ...
    @xxpbarlw.setter
    def xxpbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """XX' bar in lab frame"""
        ...
    @property
    def yypbarlw(self) -> NDArray[float64]: ...
    @yypbarlw.setter
    def yypbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """YY' bar in lab frame"""
        ...
    @property
    def xvxbarlw(self) -> NDArray[float64]: ...
    @xvxbarlw.setter
    def xvxbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """XVx bar in lab frame"""
        ...
    @property
    def yvybarlw(self) -> NDArray[float64]: ...
    @yvybarlw.setter
    def yvybarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """YVy bar in lab frame"""
        ...
    @property
    def zvzbarlw(self) -> NDArray[float64]: ...
    @zvzbarlw.setter
    def zvzbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """ZVz bar in lab frame"""
        ...
    @property
    def xvzbarlw(self) -> NDArray[float64]: ...
    @xvzbarlw.setter
    def xvzbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """XVz bar in lab frame"""
        ...
    @property
    def yvzbarlw(self) -> NDArray[float64]: ...
    @yvzbarlw.setter
    def yvzbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """YVz bar in lab frame"""
        ...
    @property
    def vxvzbarlw(self) -> NDArray[float64]: ...
    @vxvzbarlw.setter
    def vxvzbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """VxVz bar in lab frame"""
        ...
    @property
    def vyvzbarlw(self) -> NDArray[float64]: ...
    @vyvzbarlw.setter
    def vyvzbarlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """VyVz bar in lab frame"""
        ...
    @property
    def xrmslw(self) -> NDArray[float64]: ...
    @xrmslw.setter
    def xrmslw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X RMS in lab frame"""
        ...
    @property
    def yrmslw(self) -> NDArray[float64]: ...
    @yrmslw.setter
    def yrmslw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y RMS in lab frame"""
        ...
    @property
    def zrmslw(self) -> NDArray[float64]: ...
    @zrmslw.setter
    def zrmslw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z RMS in lab frame"""
        ...
    @property
    def rrmslw(self) -> NDArray[float64]: ...
    @rrmslw.setter
    def rrmslw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """R RMS in lab frame"""
        ...
    @property
    def xprmslw(self) -> NDArray[float64]: ...
    @xprmslw.setter
    def xprmslw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X' RMS in lab frame"""
        ...
    @property
    def yprmslw(self) -> NDArray[float64]: ...
    @yprmslw.setter
    def yprmslw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y' RMS in lab frame"""
        ...
    @property
    def epsxlw(self) -> NDArray[float64]: ...
    @epsxlw.setter
    def epsxlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X emittance in lab frame"""
        ...
    @property
    def epsylw(self) -> NDArray[float64]: ...
    @epsylw.setter
    def epsylw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y emittance in lab frame"""
        ...
    @property
    def epszlw(self) -> NDArray[float64]: ...
    @epszlw.setter
    def epszlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z emittance in lab frame"""
        ...
    @property
    def epsnxlw(self) -> NDArray[float64]: ...
    @epsnxlw.setter
    def epsnxlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Normalized X emittance in lab frame"""
        ...
    @property
    def epsnylw(self) -> NDArray[float64]: ...
    @epsnylw.setter
    def epsnylw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Normalized Y emittance in lab frame"""
        ...
    @property
    def epsnzlw(self) -> NDArray[float64]: ...
    @epsnzlw.setter
    def epsnzlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Normalized Z emittance in lab frame"""
        ...
    @property
    def epsrlw(self) -> NDArray[float64]: ...
    @epsrlw.setter
    def epsrlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """R emittance in lab frame"""
        ...
    @property
    def epsglw(self) -> NDArray[float64]: ...
    @epsglw.setter
    def epsglw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized emittance in lab frame"""
        ...
    @property
    def epshlw(self) -> NDArray[float64]: ...
    @epshlw.setter
    def epshlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized emittance in lab frame"""
        ...
    @property
    def epsnrlw(self) -> NDArray[float64]: ...
    @epsnrlw.setter
    def epsnrlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """R emittance in lab frame"""
        ...
    @property
    def epsnglw(self) -> NDArray[float64]: ...
    @epsnglw.setter
    def epsnglw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Normalized generalized emittance in lab frame"""
        ...
    @property
    def epsnhlw(self) -> NDArray[float64]: ...
    @epsnhlw.setter
    def epsnhlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Normalized generalized emittance in lab frame"""
        ...
    @property
    def vxrmslw(self) -> NDArray[float64]: ...
    @vxrmslw.setter
    def vxrmslw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vx RMS in lab frame"""
        ...
    @property
    def vyrmslw(self) -> NDArray[float64]: ...
    @vyrmslw.setter
    def vyrmslw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vy RMS in lab frame"""
        ...
    @property
    def vzrmslw(self) -> NDArray[float64]: ...
    @vzrmslw.setter
    def vzrmslw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vz RMS in lab frame"""
        ...
    @property
    def currlw(self) -> NDArray[float64]: ...
    @currlw.setter
    def currlw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Current in lab frame"""
        ...
    @property
    def lostparslw(self) -> NDArray[float64]: ...
    @lostparslw.setter
    def lostparslw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Number of lost particles in lab frame"""
        ...
    @property
    def linechglw(self) -> NDArray[float64]: ...
    @linechglw.setter
    def linechglw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Line-charge in lab frame"""
        ...
    @property
    def ek(self) -> NDArray[float64]: ...
    @ek.setter
    def ek(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Total Kinetic energy"""
        ...
    @property
    def ekzmbe(self) -> NDArray[float64]: ...
    @ekzmbe.setter
    def ekzmbe(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Total Z Kinetic energy minus beam energy
        1/2m(vzsqbar - vbeam**2)
        """
        ...
    @property
    def ekzbeam(self) -> NDArray[float64]: ...
    @ekzbeam.setter
    def ekzbeam(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Z Kinetic energy in the beam frame
        1/2m ave[(vz - vbeam)**2]
        """
        ...
    @property
    def ekperp(self) -> NDArray[float64]: ...
    @ekperp.setter
    def ekperp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Perp Kinetic energy"""
        ...
    @property
    def pz(self) -> NDArray[float64]: ...
    @pz.setter
    def pz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Total axial momentum (subtracting out Vbeam)"""
        ...
    @property
    def bmlen(self) -> NDArray[float64]: ...
    @bmlen.setter
    def bmlen(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """RMS beam length"""
        ...
    @property
    def xmaxp(self) -> NDArray[float64]: ...
    @xmaxp.setter
    def xmaxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Maximum X over particles (set intermittently)"""
        ...
    @property
    def xminp(self) -> NDArray[float64]: ...
    @xminp.setter
    def xminp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Minimum X over particles (set intermittently)"""
        ...
    @property
    def ymaxp(self) -> NDArray[float64]: ...
    @ymaxp.setter
    def ymaxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Maximum Y over particles (set intermittently)"""
        ...
    @property
    def yminp(self) -> NDArray[float64]: ...
    @yminp.setter
    def yminp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Minimum Y over particles (set intermittently)"""
        ...
    @property
    def zmaxp(self) -> NDArray[float64]: ...
    @zmaxp.setter
    def zmaxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Maximum Z over particles (set intermittently)"""
        ...
    @property
    def zminp(self) -> NDArray[float64]: ...
    @zminp.setter
    def zminp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Minimum Z over particles (set intermittently)"""
        ...
    @property
    def vxmaxp(self) -> NDArray[float64]: ...
    @vxmaxp.setter
    def vxmaxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Maximum Vx over particles (set intermittently)"""
        ...
    @property
    def vxminp(self) -> NDArray[float64]: ...
    @vxminp.setter
    def vxminp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Minimum Vx over particles (set intermittently)"""
        ...
    @property
    def vymaxp(self) -> NDArray[float64]: ...
    @vymaxp.setter
    def vymaxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Maximum Vy over particles (set intermittently)"""
        ...
    @property
    def vyminp(self) -> NDArray[float64]: ...
    @vyminp.setter
    def vyminp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Minimum Vy over particles (set intermittently)"""
        ...
    @property
    def vzmaxp(self) -> NDArray[float64]: ...
    @vzmaxp.setter
    def vzmaxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Maximum Vz over particles (set intermittently)"""
        ...
    @property
    def vzminp(self) -> NDArray[float64]: ...
    @vzminp.setter
    def vzminp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Minimum Vz over particles (set intermittently)"""
        ...
    @property
    def thist(self) -> NDArray[float64]: ...
    @thist.setter
    def thist(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Times at which data is saved"""
        ...
    @property
    def hzbeam(self) -> NDArray[float64]: ...
    @hzbeam.setter
    def hzbeam(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Beam frame location in lab frame"""
        ...
    @property
    def hvbeam(self) -> NDArray[float64]: ...
    @hvbeam.setter
    def hvbeam(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Beam frame velocity"""
        ...
    @property
    def hbmlen(self) -> NDArray[float64]: ...
    @hbmlen.setter
    def hbmlen(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """RMS beam length"""
        ...
    @property
    def hefld(self) -> NDArray[float64]: ...
    @hefld.setter
    def hefld(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Field energy"""
        ...
    @property
    def hekzmbe(self) -> NDArray[float64]: ...
    @hekzmbe.setter
    def hekzmbe(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Total Z Kinetic energy minus beam energy"""
        ...
    @property
    def hekzbeam(self) -> NDArray[float64]: ...
    @hekzbeam.setter
    def hekzbeam(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z Kinetic energy in the beam frame"""
        ...
    @property
    def hekperp(self) -> NDArray[float64]: ...
    @hekperp.setter
    def hekperp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Perp Kinetic energy"""
        ...
    @property
    def hxmaxp(self) -> NDArray[float64]: ...
    @hxmaxp.setter
    def hxmaxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """History of maximum X over particles"""
        ...
    @property
    def hxminp(self) -> NDArray[float64]: ...
    @hxminp.setter
    def hxminp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """History of minimum X over particles"""
        ...
    @property
    def hymaxp(self) -> NDArray[float64]: ...
    @hymaxp.setter
    def hymaxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """History of maximum Y over particles"""
        ...
    @property
    def hyminp(self) -> NDArray[float64]: ...
    @hyminp.setter
    def hyminp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """History of minimum Y over particles"""
        ...
    @property
    def hzmaxp(self) -> NDArray[float64]: ...
    @hzmaxp.setter
    def hzmaxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """History of maximum Z over particles"""
        ...
    @property
    def hzminp(self) -> NDArray[float64]: ...
    @hzminp.setter
    def hzminp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """History of minimum Z over particles"""
        ...
    @property
    def hvxmaxp(self) -> NDArray[float64]: ...
    @hvxmaxp.setter
    def hvxmaxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """History of maximum Vx over particles"""
        ...
    @property
    def hvxminp(self) -> NDArray[float64]: ...
    @hvxminp.setter
    def hvxminp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """History of minimum Vx over particles"""
        ...
    @property
    def hvymaxp(self) -> NDArray[float64]: ...
    @hvymaxp.setter
    def hvymaxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """History of maximum Vy over particles"""
        ...
    @property
    def hvyminp(self) -> NDArray[float64]: ...
    @hvyminp.setter
    def hvyminp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """History of minimum Vy over particles"""
        ...
    @property
    def hvzmaxp(self) -> NDArray[float64]: ...
    @hvzmaxp.setter
    def hvzmaxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """History of maximum Vz over particles"""
        ...
    @property
    def hvzminp(self) -> NDArray[float64]: ...
    @hvzminp.setter
    def hvzminp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """History of minimum Vz over particles"""
        ...
    @property
    def hnpinject(self) -> NDArray[float64]: ...
    @hnpinject.setter
    def hnpinject(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """History of the number of particles injected"""
        ...
    @property
    def hepsx(self) -> NDArray[float64]: ...
    @hepsx.setter
    def hepsx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X-X' emittance by window as a function of time"""
        ...
    @property
    def hepsy(self) -> NDArray[float64]: ...
    @hepsy.setter
    def hepsy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y-Y' emittance by window as a function of time"""
        ...
    @property
    def hepsz(self) -> NDArray[float64]: ...
    @hepsz.setter
    def hepsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z-Z' emittance by window as a function of time"""
        ...
    @property
    def hepsnx(self) -> NDArray[float64]: ...
    @hepsnx.setter
    def hepsnx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X-Vx normalized emittance by window as a function of time"""
        ...
    @property
    def hepsny(self) -> NDArray[float64]: ...
    @hepsny.setter
    def hepsny(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y-Vy normalized emittance by window as a function of time"""
        ...
    @property
    def hepsnz(self) -> NDArray[float64]: ...
    @hepsnz.setter
    def hepsnz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z-Vz normalized emittance by window as a function of time"""
        ...
    @property
    def hepsr(self) -> NDArray[float64]: ...
    @hepsr.setter
    def hepsr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized axisymmetric emittance by window as a function of time"""
        ...
    @property
    def hepsg(self) -> NDArray[float64]: ...
    @hepsg.setter
    def hepsg(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized emittance by window as a function of time"""
        ...
    @property
    def hepsh(self) -> NDArray[float64]: ...
    @hepsh.setter
    def hepsh(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized emittance by window as a function of time"""
        ...
    @property
    def hepsnr(self) -> NDArray[float64]: ...
    @hepsnr.setter
    def hepsnr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Generalized axisymmetric normalized emittance by window as a function
        of time
        """
        ...
    @property
    def hepsng(self) -> NDArray[float64]: ...
    @hepsng.setter
    def hepsng(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized normalized emittance by window as a function of time"""
        ...
    @property
    def hepsnh(self) -> NDArray[float64]: ...
    @hepsnh.setter
    def hepsnh(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized normalized emittance by window as a function of time"""
        ...
    @property
    def hnpsim(self) -> NDArray[float64]: ...
    @hnpsim.setter
    def hnpsim(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Number of simulation particles in each z window (species 1,0:nshist)"""
        ...
    @property
    def hpnum(self) -> NDArray[float64]: ...
    @hpnum.setter
    def hpnum(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Number of physical particles in each z window (species 1,0:nshist)"""
        ...
    @property
    def hrhomid(self) -> NDArray[float64]: ...
    @hrhomid.setter
    def hrhomid(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Charge density on axis at center of z window as a fcn of time"""
        ...
    @property
    def hrhomax(self) -> NDArray[float64]: ...
    @hrhomax.setter
    def hrhomax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Charge dens. max-over-x,y at ctr of z window as a fcn of time"""
        ...
    @property
    def hxbar(self) -> NDArray[float64]: ...
    @hxbar.setter
    def hxbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True mean x by window as a function of time"""
        ...
    @property
    def hybar(self) -> NDArray[float64]: ...
    @hybar.setter
    def hybar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True mean y by window as a function of time"""
        ...
    @property
    def hzbar(self) -> NDArray[float64]: ...
    @hzbar.setter
    def hzbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True mean z by window as a function of time"""
        ...
    @property
    def hxybar(self) -> NDArray[float64]: ...
    @hxybar.setter
    def hxybar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True mean xy by window as a function of time"""
        ...
    @property
    def hxrms(self) -> NDArray[float64]: ...
    @hxrms.setter
    def hxrms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True RMS x by window as a function of time"""
        ...
    @property
    def hyrms(self) -> NDArray[float64]: ...
    @hyrms.setter
    def hyrms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True RMS y by window as a function of time"""
        ...
    @property
    def hrrms(self) -> NDArray[float64]: ...
    @hrrms.setter
    def hrrms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True RMS r by window as a function of time"""
        ...
    @property
    def hzrms(self) -> NDArray[float64]: ...
    @hzrms.setter
    def hzrms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True RMS z by window as a function of time"""
        ...
    @property
    def hxprms(self) -> NDArray[float64]: ...
    @hxprms.setter
    def hxprms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True RMS x' by window as a function of time"""
        ...
    @property
    def hyprms(self) -> NDArray[float64]: ...
    @hyprms.setter
    def hyprms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True RMS y' by window as a function of time"""
        ...
    @property
    def hxsqbar(self) -> NDArray[float64]: ...
    @hxsqbar.setter
    def hxsqbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """x squared bar by window as a function of time"""
        ...
    @property
    def hysqbar(self) -> NDArray[float64]: ...
    @hysqbar.setter
    def hysqbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """y squared bar by window as a function of time"""
        ...
    @property
    def hvxbar(self) -> NDArray[float64]: ...
    @hvxbar.setter
    def hvxbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean vx by window as a function of time"""
        ...
    @property
    def hvybar(self) -> NDArray[float64]: ...
    @hvybar.setter
    def hvybar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean vy by window as a function of time"""
        ...
    @property
    def hvzbar(self) -> NDArray[float64]: ...
    @hvzbar.setter
    def hvzbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean vz by window as a function of time"""
        ...
    @property
    def hxpbar(self) -> NDArray[float64]: ...
    @hxpbar.setter
    def hxpbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean x' by window as a function of time"""
        ...
    @property
    def hypbar(self) -> NDArray[float64]: ...
    @hypbar.setter
    def hypbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean y' by window as a function of time"""
        ...
    @property
    def hvxrms(self) -> NDArray[float64]: ...
    @hvxrms.setter
    def hvxrms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True RMS vx by window as a function of time"""
        ...
    @property
    def hvyrms(self) -> NDArray[float64]: ...
    @hvyrms.setter
    def hvyrms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True RMS vy by window as a function of time"""
        ...
    @property
    def hvzrms(self) -> NDArray[float64]: ...
    @hvzrms.setter
    def hvzrms(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """True RMS vz by window as a function of time"""
        ...
    @property
    def hxpsqbar(self) -> NDArray[float64]: ...
    @hxpsqbar.setter
    def hxpsqbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean x' squared by window as a function of time"""
        ...
    @property
    def hypsqbar(self) -> NDArray[float64]: ...
    @hypsqbar.setter
    def hypsqbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean y' squared by window as a function of time"""
        ...
    @property
    def hxxpbar(self) -> NDArray[float64]: ...
    @hxxpbar.setter
    def hxxpbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean x * x' by window as a function of time"""
        ...
    @property
    def hyypbar(self) -> NDArray[float64]: ...
    @hyypbar.setter
    def hyypbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean y * y' by window as a function of time"""
        ...
    @property
    def hxvxbar(self) -> NDArray[float64]: ...
    @hxvxbar.setter
    def hxvxbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean x * vx by window as a function of time"""
        ...
    @property
    def hyvybar(self) -> NDArray[float64]: ...
    @hyvybar.setter
    def hyvybar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean y * vy by window as a function of time"""
        ...
    @property
    def hxypbar(self) -> NDArray[float64]: ...
    @hxypbar.setter
    def hxypbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean x * y' by window as a function of time"""
        ...
    @property
    def hyxpbar(self) -> NDArray[float64]: ...
    @hyxpbar.setter
    def hyxpbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean y * x' by window as a function of time"""
        ...
    @property
    def hxpypbar(self) -> NDArray[float64]: ...
    @hxpypbar.setter
    def hxpypbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean x' * y' by window as a function of time"""
        ...
    @property
    def hxvybar(self) -> NDArray[float64]: ...
    @hxvybar.setter
    def hxvybar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean x * vy by window as a function of time"""
        ...
    @property
    def hyvxbar(self) -> NDArray[float64]: ...
    @hyvxbar.setter
    def hyvxbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean y * vx by window as a function of time"""
        ...
    @property
    def hvxvybar(self) -> NDArray[float64]: ...
    @hvxvybar.setter
    def hvxvybar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean vx * vy by window as a function of time"""
        ...
    @property
    def hxvzbar(self) -> NDArray[float64]: ...
    @hxvzbar.setter
    def hxvzbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean x * vz by window as a function of time"""
        ...
    @property
    def hyvzbar(self) -> NDArray[float64]: ...
    @hyvzbar.setter
    def hyvzbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean y * vz by window as a function of time"""
        ...
    @property
    def hvxvzbar(self) -> NDArray[float64]: ...
    @hvxvzbar.setter
    def hvxvzbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean vx * vz by window as a function of time"""
        ...
    @property
    def hvyvzbar(self) -> NDArray[float64]: ...
    @hvyvzbar.setter
    def hvyvzbar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mean vy * vz by window as a function of time"""
        ...
    @property
    def hzmmntmax(self) -> NDArray[float64]: ...
    @hzmmntmax.setter
    def hzmmntmax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """History of moments grid maximum in Z"""
        ...
    @property
    def hzmmntmin(self) -> NDArray[float64]: ...
    @hzmmntmin.setter
    def hzmmntmin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """History of moments grid minimum in Z"""
        ...
    @property
    def hdzm(self) -> NDArray[float64]: ...
    @hdzm.setter
    def hdzm(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """History of moments grid cell size"""
        ...
    @property
    def hlinechg(self) -> NDArray[float64]: ...
    @hlinechg.setter
    def hlinechg(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Line charge density vs. space and time"""
        ...
    @property
    def hvzofz(self) -> NDArray[float64]: ...
    @hvzofz.setter
    def hvzofz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vz versus space and time"""
        ...
    @property
    def hcurrz(self) -> NDArray[float64]: ...
    @hcurrz.setter
    def hcurrz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Current versus space and time"""
        ...
    @property
    def hnpsimz(self) -> NDArray[float64]: ...
    @hnpsimz.setter
    def hnpsimz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Simulation particle number"""
        ...
    @property
    def hpnumz(self) -> NDArray[float64]: ...
    @hpnumz.setter
    def hpnumz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Physical particle number"""
        ...
    @property
    def hepsxz(self) -> NDArray[float64]: ...
    @hepsxz.setter
    def hepsxz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X emittance versus space and time"""
        ...
    @property
    def hepsyz(self) -> NDArray[float64]: ...
    @hepsyz.setter
    def hepsyz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y emittance versus space and time"""
        ...
    @property
    def hepsnxz(self) -> NDArray[float64]: ...
    @hepsnxz.setter
    def hepsnxz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X normalized emittance versus space and time"""
        ...
    @property
    def hepsnyz(self) -> NDArray[float64]: ...
    @hepsnyz.setter
    def hepsnyz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y normalized emittance versus space and time"""
        ...
    @property
    def hepsrz(self) -> NDArray[float64]: ...
    @hepsrz.setter
    def hepsrz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Generalized axisymmetric emittance versus
        space and time
        """
        ...
    @property
    def hepsgz(self) -> NDArray[float64]: ...
    @hepsgz.setter
    def hepsgz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized emittance versus space and time"""
        ...
    @property
    def hepshz(self) -> NDArray[float64]: ...
    @hepshz.setter
    def hepshz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized emittance versus space and time"""
        ...
    @property
    def hepsnrz(self) -> NDArray[float64]: ...
    @hepsnrz.setter
    def hepsnrz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Generalized axisymmetric normalized emittance
        versus space andtime
        """
        ...
    @property
    def hepsngz(self) -> NDArray[float64]: ...
    @hepsngz.setter
    def hepsngz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized nrmlzd emittance versus space andtime"""
        ...
    @property
    def hepsnhz(self) -> NDArray[float64]: ...
    @hepsnhz.setter
    def hepsnhz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Generalized nrmlzd emittance versus space andtime"""
        ...
    @property
    def hxbarz(self) -> NDArray[float64]: ...
    @hxbarz.setter
    def hxbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X bar versus space and time"""
        ...
    @property
    def hybarz(self) -> NDArray[float64]: ...
    @hybarz.setter
    def hybarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y bar versus space and time"""
        ...
    @property
    def hxybarz(self) -> NDArray[float64]: ...
    @hxybarz.setter
    def hxybarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """XY bar versus space and time"""
        ...
    @property
    def hxrmsz(self) -> NDArray[float64]: ...
    @hxrmsz.setter
    def hxrmsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X rms versus space and time"""
        ...
    @property
    def hyrmsz(self) -> NDArray[float64]: ...
    @hyrmsz.setter
    def hyrmsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y rms versus space and time"""
        ...
    @property
    def hrrmsz(self) -> NDArray[float64]: ...
    @hrrmsz.setter
    def hrrmsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X rms versus space and time"""
        ...
    @property
    def hxprmsz(self) -> NDArray[float64]: ...
    @hxprmsz.setter
    def hxprmsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X' rms versus space and time"""
        ...
    @property
    def hyprmsz(self) -> NDArray[float64]: ...
    @hyprmsz.setter
    def hyprmsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y' rms versus space and time"""
        ...
    @property
    def hxsqbarz(self) -> NDArray[float64]: ...
    @hxsqbarz.setter
    def hxsqbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X**2 bar versus space and time"""
        ...
    @property
    def hysqbarz(self) -> NDArray[float64]: ...
    @hysqbarz.setter
    def hysqbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y**2 bar versus space and time"""
        ...
    @property
    def hvxbarz(self) -> NDArray[float64]: ...
    @hvxbarz.setter
    def hvxbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vx bar versus space and time"""
        ...
    @property
    def hvybarz(self) -> NDArray[float64]: ...
    @hvybarz.setter
    def hvybarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vy bar versus space and time"""
        ...
    @property
    def hvzbarz(self) -> NDArray[float64]: ...
    @hvzbarz.setter
    def hvzbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vz bar versus space and time"""
        ...
    @property
    def hxpbarz(self) -> NDArray[float64]: ...
    @hxpbarz.setter
    def hxpbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X' bar versus space and time"""
        ...
    @property
    def hypbarz(self) -> NDArray[float64]: ...
    @hypbarz.setter
    def hypbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y' bar versus space and time"""
        ...
    @property
    def hvxrmsz(self) -> NDArray[float64]: ...
    @hvxrmsz.setter
    def hvxrmsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vx rms versus space and time"""
        ...
    @property
    def hvyrmsz(self) -> NDArray[float64]: ...
    @hvyrmsz.setter
    def hvyrmsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vy rms versus space and time"""
        ...
    @property
    def hvzrmsz(self) -> NDArray[float64]: ...
    @hvzrmsz.setter
    def hvzrmsz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Vz rms versus space and time"""
        ...
    @property
    def hxpsqbarz(self) -> NDArray[float64]: ...
    @hxpsqbarz.setter
    def hxpsqbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X'**2 bar versus space and time"""
        ...
    @property
    def hypsqbarz(self) -> NDArray[float64]: ...
    @hypsqbarz.setter
    def hypsqbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y'**2 bar versus space and time"""
        ...
    @property
    def hxxpbarz(self) -> NDArray[float64]: ...
    @hxxpbarz.setter
    def hxxpbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """XX' bar versus space and time"""
        ...
    @property
    def hyypbarz(self) -> NDArray[float64]: ...
    @hyypbarz.setter
    def hyypbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """YY' bar versus space and time"""
        ...
    @property
    def hxvxbarz(self) -> NDArray[float64]: ...
    @hxvxbarz.setter
    def hxvxbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """XVx bar versus space and time"""
        ...
    @property
    def hyvybarz(self) -> NDArray[float64]: ...
    @hyvybarz.setter
    def hyvybarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """YVy bar versus space and time"""
        ...
    @property
    def hxypbarz(self) -> NDArray[float64]: ...
    @hxypbarz.setter
    def hxypbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """XY' bar versus space and time"""
        ...
    @property
    def hyxpbarz(self) -> NDArray[float64]: ...
    @hyxpbarz.setter
    def hyxpbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """YX' bar versus space and time"""
        ...
    @property
    def hxpypbarz(self) -> NDArray[float64]: ...
    @hxpypbarz.setter
    def hxpypbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X'Y' bar versus space and time"""
        ...
    @property
    def hxvybarz(self) -> NDArray[float64]: ...
    @hxvybarz.setter
    def hxvybarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """XVy bar versus space and time"""
        ...
    @property
    def hyvxbarz(self) -> NDArray[float64]: ...
    @hyvxbarz.setter
    def hyvxbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """YVx bar versus space and time"""
        ...
    @property
    def hvxvybarz(self) -> NDArray[float64]: ...
    @hvxvybarz.setter
    def hvxvybarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """VxVy bar versus space and time"""
        ...
    @property
    def hxvzbarz(self) -> NDArray[float64]: ...
    @hxvzbarz.setter
    def hxvzbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """XVz bar versus space and time"""
        ...
    @property
    def hyvzbarz(self) -> NDArray[float64]: ...
    @hyvzbarz.setter
    def hyvzbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """YVz bar versus space and time"""
        ...
    @property
    def hvxvzbarz(self) -> NDArray[float64]: ...
    @hvxvzbarz.setter
    def hvxvzbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """VxVz bar versus space and time"""
        ...
    @property
    def hvyvzbarz(self) -> NDArray[float64]: ...
    @hvyvzbarz.setter
    def hvyvzbarz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """VyVz bar versus space and time"""
        ...
    @property
    def vxmin_fsl(self) -> NDArray[float64]: ...
    @vxmin_fsl.setter
    def vxmin_fsl(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Distribution grid minimum vx"""
        ...
    @property
    def vzmin_fsl(self) -> NDArray[float64]: ...
    @vzmin_fsl.setter
    def vzmin_fsl(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Distribution grid minimum vz"""
        ...
    @property
    def vxmax_fsl(self) -> NDArray[float64]: ...
    @vxmax_fsl.setter
    def vxmax_fsl(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Distribution grid maximum vx"""
        ...
    @property
    def vzmax_fsl(self) -> NDArray[float64]: ...
    @vzmax_fsl.setter
    def vzmax_fsl(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Distribution grid maximum vz"""
        ...
    @property
    def fgrid_fsl(self) -> NDArray[float64]: ...
    @fgrid_fsl.setter
    def fgrid_fsl(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Distribution grid"""
        ...
    @property
    def ndtstorho(self) -> NDArray[int64]: ...
    @ndtstorho.setter
    def ndtstorho(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Converts the step size factor to the
        rho array index to use.
        """
        ...
    @property
    def ndts(self) -> NDArray[int64]: ...
    @ndts.setter
    def ndts(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Timestep stride for subcycling groups"""
        ...
    @property
    def ldts(self) -> NDArray[int64]: ...
    @ldts.setter
    def ldts(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Set to true when the particle positions
        have been advanced (and the rho updated)
        """
        ...
    @property
    def lvdts(self) -> NDArray[int64]: ...
    @lvdts.setter
    def lvdts(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Set to true when the particle velocities
        have been advanced
        """
        ...
    @property
    def itndts(self) -> NDArray[int64]: ...
    @itndts.setter
    def itndts(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        The time level of the position of the
        ndts group
        """
        ...
    @property
    def zgridndts(self) -> NDArray[float64]: ...
    @zgridndts.setter
    def zgridndts(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """z location of the grid for each ndts group"""
        ...
    @property
    def fselfb(self) -> NDArray[float64]: ...
    @fselfb.setter
    def fselfb(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """The scaling factor, vz."""
        ...
    @property
    def iselfb(self) -> NDArray[int64]: ...
    @iselfb.setter
    def iselfb(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Group number for particles that are affected by
        their own magnetic field, using the 1/gamma**2
        approximation. Note that by default, group 0
        has gamma == 1.
        """
        ...
    @property
    def implicitfactor(self) -> NDArray[float64]: ...
    @implicitfactor.setter
    def implicitfactor(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Coefficients for chi for each implicit group"""
        ...
    @property
    def scr_ins(self) -> NDArray[int64]: ...
    @scr_ins.setter
    def scr_ins(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Index of first particle in species"""
        ...
    @property
    def scr_nps(self) -> NDArray[int64]: ...
    @scr_nps.setter
    def scr_nps(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of particles in species"""
        ...
    @property
    def scr_xp(self) -> NDArray[float64]: ...
    @scr_xp.setter
    def scr_xp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X-position"""
        ...
    @property
    def scr_yp(self) -> NDArray[float64]: ...
    @scr_yp.setter
    def scr_yp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y-position"""
        ...
    @property
    def scr_zp(self) -> NDArray[float64]: ...
    @scr_zp.setter
    def scr_zp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z-position"""
        ...
    @property
    def scr_uxp(self) -> NDArray[float64]: ...
    @scr_uxp.setter
    def scr_uxp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """gamma * X-velocities of particles"""
        ...
    @property
    def scr_uyp(self) -> NDArray[float64]: ...
    @scr_uyp.setter
    def scr_uyp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """gamma * Y-velocities of particles"""
        ...
    @property
    def scr_uzp(self) -> NDArray[float64]: ...
    @scr_uzp.setter
    def scr_uzp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """gamma * Z-velocities of particles"""
        ...
    @property
    def inslost(self) -> NDArray[int64]: ...
    @inslost.setter
    def inslost(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Index of first lost particles of species"""
        ...
    @property
    def npslost(self) -> NDArray[int64]: ...
    @npslost.setter
    def npslost(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of lost particles in species"""
        ...
    @property
    def smlost(self) -> NDArray[float64]: ...
    @smlost.setter
    def smlost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Mass of lost particle species"""
        ...
    @property
    def sqlost(self) -> NDArray[float64]: ...
    @sqlost.setter
    def sqlost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Charge of lost particle species"""
        ...
    @property
    def swlost(self) -> NDArray[float64]: ...
    @swlost.setter
    def swlost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Weight of lost particle species"""
        ...
    @property
    def gaminvlost(self) -> NDArray[float64]: ...
    @gaminvlost.setter
    def gaminvlost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """gamma inverse of lost particles"""
        ...
    @property
    def xplost(self) -> NDArray[float64]: ...
    @xplost.setter
    def xplost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X-positions of lost particles"""
        ...
    @property
    def yplost(self) -> NDArray[float64]: ...
    @yplost.setter
    def yplost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y-positions of lost particles"""
        ...
    @property
    def zplost(self) -> NDArray[float64]: ...
    @zplost.setter
    def zplost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z-positions of lost particles"""
        ...
    @property
    def uxplost(self) -> NDArray[float64]: ...
    @uxplost.setter
    def uxplost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """gamma * X-velocities of lost particles"""
        ...
    @property
    def uyplost(self) -> NDArray[float64]: ...
    @uyplost.setter
    def uyplost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """gamma * Y-velocities of lost particles"""
        ...
    @property
    def uzplost(self) -> NDArray[float64]: ...
    @uzplost.setter
    def uzplost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """gamma * Z-velocities of lost particles"""
        ...
    @property
    def exlost(self) -> NDArray[float64]: ...
    @exlost.setter
    def exlost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ex of lost particles"""
        ...
    @property
    def eylost(self) -> NDArray[float64]: ...
    @eylost.setter
    def eylost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ey of lost particles"""
        ...
    @property
    def ezlost(self) -> NDArray[float64]: ...
    @ezlost.setter
    def ezlost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ez of lost particles"""
        ...
    @property
    def bxlost(self) -> NDArray[float64]: ...
    @bxlost.setter
    def bxlost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Bx of lost particles"""
        ...
    @property
    def bylost(self) -> NDArray[float64]: ...
    @bylost.setter
    def bylost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """By of lost particles"""
        ...
    @property
    def bzlost(self) -> NDArray[float64]: ...
    @bzlost.setter
    def bzlost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Bz of lost particles"""
        ...
    @property
    def tplost(self) -> NDArray[float64]: ...
    @tplost.setter
    def tplost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """time particles were lost"""
        ...
    @property
    def pidlost(self) -> NDArray[float64]: ...
    @pidlost.setter
    def pidlost(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Particle ID of lost particles"""
        ...
    @property
    def izepwin(self) -> NDArray[int64]: ...
    @izepwin.setter
    def izepwin(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """List of grid locations (indx of zmntmesh)"""
        ...
    @property
    def zzepwin(self) -> NDArray[float64]: ...
    @zzepwin.setter
    def zzepwin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """List of lab frame locations"""
        ...
    @property
    def wzepwin(self) -> NDArray[float64]: ...
    @wzepwin.setter
    def wzepwin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """List of lab frame widths"""
        ...
    @property
    def nep(self) -> NDArray[int64]: ...
    @nep.setter
    def nep(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of particles in each grid location"""
        ...
    @property
    def tep(self) -> NDArray[float64]: ...
    @tep.setter
    def tep(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """time of particles at grid cell centers"""
        ...
    @property
    def xep(self) -> NDArray[float64]: ...
    @xep.setter
    def xep(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X coordinates at grid cell centers"""
        ...
    @property
    def yep(self) -> NDArray[float64]: ...
    @yep.setter
    def yep(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y coordinates at grid cell centers"""
        ...
    @property
    def uxep(self) -> NDArray[float64]: ...
    @uxep.setter
    def uxep(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X velocities at grid cell centers"""
        ...
    @property
    def uyep(self) -> NDArray[float64]: ...
    @uyep.setter
    def uyep(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y velocities at grid cell centers"""
        ...
    @property
    def uzep(self) -> NDArray[float64]: ...
    @uzep.setter
    def uzep(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z velocities at grid cell centers"""
        ...
    @property
    def gaminvep(self) -> NDArray[float64]: ...
    @gaminvep.setter
    def gaminvep(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """gamma-inverse at grid cell centers"""
        ...
    @property
    def pidep(self) -> NDArray[float64]: ...
    @pidep.setter
    def pidep(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Particle ID"""
        ...
    @property
    def izzcwin(self) -> NDArray[int64]: ...
    @izzcwin.setter
    def izzcwin(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        List of locations where crossing
        particles are saved (indx of zmntmesh)
        """
        ...
    @property
    def zzzcwin(self) -> NDArray[float64]: ...
    @zzzcwin.setter
    def zzzcwin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        List of lab frame locations where
        crossing particles are saved
        """
        ...
    @property
    def nzc(self) -> NDArray[int64]: ...
    @nzc.setter
    def nzc(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Number of crossing particles at each
        location
        """
        ...
    @property
    def tzc(self) -> NDArray[float64]: ...
    @tzc.setter
    def tzc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Time particles cross the z locations"""
        ...
    @property
    def xzc(self) -> NDArray[float64]: ...
    @xzc.setter
    def xzc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        X coordinates of particles when crossing
        the z locations
        """
        ...
    @property
    def yzc(self) -> NDArray[float64]: ...
    @yzc.setter
    def yzc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Y coordinates of particles when crossing
        the z locations
        """
        ...
    @property
    def uxzc(self) -> NDArray[float64]: ...
    @uxzc.setter
    def uxzc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        X velocities of particles when crossing
        the z locations
        """
        ...
    @property
    def uyzc(self) -> NDArray[float64]: ...
    @uyzc.setter
    def uyzc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Y velocities of particles when crossing
        the z locations
        """
        ...
    @property
    def uzzc(self) -> NDArray[float64]: ...
    @uzzc.setter
    def uzzc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Z velocities of particles when crossing
        the z locations
        """
        ...
    @property
    def gaminvzc(self) -> NDArray[float64]: ...
    @gaminvzc.setter
    def gaminvzc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        gamma-inverse of particles when crossing
        the z locations
        """
        ...
    @property
    def pidzc(self) -> NDArray[float64]: ...
    @pidzc.setter
    def pidzc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        ID of particles when crossing
        the z locations
        """
        ...
    @property
    def exzc(self) -> NDArray[float64]: ...
    @exzc.setter
    def exzc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ex of particles when crossing the z locations"""
        ...
    @property
    def eyzc(self) -> NDArray[float64]: ...
    @eyzc.setter
    def eyzc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ey of particles when crossing the z locations"""
        ...
    @property
    def ezzc(self) -> NDArray[float64]: ...
    @ezzc.setter
    def ezzc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ez of particles when crossing the z locations"""
        ...
    @property
    def bxzc(self) -> NDArray[float64]: ...
    @bxzc.setter
    def bxzc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Bx of particles when crossing the z locations"""
        ...
    @property
    def byzc(self) -> NDArray[float64]: ...
    @byzc.setter
    def byzc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """By of particles when crossing the z locations"""
        ...
    @property
    def bzzc(self) -> NDArray[float64]: ...
    @bzzc.setter
    def bzzc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Bz of particles when crossing the z locations"""
        ...
    @property
    def iprocgrid(self) -> NDArray[int64]: ...
    @iprocgrid.setter
    def iprocgrid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Processor grid indices for (x,y,z) decomposition"""
        ...
    @property
    def nprocgrid(self) -> NDArray[int64]: ...
    @nprocgrid.setter
    def nprocgrid(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of processors for (x,y,z) decomposition"""
        ...
    @property
    def procneighbors(self) -> NDArray[int64]: ...
    @procneighbors.setter
    def procneighbors(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Processor neighbors"""
        ...
    @property
    def userdecompx(self) -> NDArray[float64]: ...
    @userdecompx.setter
    def userdecompx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User supplied weighting for the x domain
        decomposition of the particles.
        """
        ...
    @property
    def userdecompy(self) -> NDArray[float64]: ...
    @userdecompy.setter
    def userdecompy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User supplied weighting for the y domain
        decomposition of the particles.
        """
        ...
    @property
    def userdecompz(self) -> NDArray[float64]: ...
    @userdecompz.setter
    def userdecompz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User supplied weighting for the z domain
        decomposition of the particles.
        """
        ...
    @property
    def zdecomp(self) -> NDArray[float64]: ...
    @zdecomp.setter
    def zdecomp(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User supplied weighting for the domain
        decomposition of the particles.
        """
        ...
    @property
    def izfsdecomp(self) -> NDArray[int64]: ...
    @izfsdecomp.setter
    def izfsdecomp(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        starting iz for which each processor does
        a field solve calculation
        """
        ...
    @property
    def nzfsdecomp(self) -> NDArray[int64]: ...
    @nzfsdecomp.setter
    def nzfsdecomp(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        number of z grid cells for which each
        processor does a field solve calculation
        """
        ...
    @property
    def izpdecomp(self) -> NDArray[int64]: ...
    @izpdecomp.setter
    def izpdecomp(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Starting iz of particle extent"""
        ...
    @property
    def nzpdecomp(self) -> NDArray[int64]: ...
    @nzpdecomp.setter
    def nzpdecomp(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """Number of Z cells of particle extent"""
        ...
    @property
    def zpslmin(self) -> NDArray[float64]: ...
    @zpslmin.setter
    def zpslmin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Particle Z minimum for each processor"""
        ...
    @property
    def zpslmax(self) -> NDArray[float64]: ...
    @zpslmax.setter
    def zpslmax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Particle Z maximum for each processor"""
        ...
    @property
    def buffer1(self) -> NDArray[float64]: ...
    @buffer1.setter
    def buffer1(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def buffer2(self) -> NDArray[float64]: ...
    @buffer2.setter
    def buffer2(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def buffer3(self) -> NDArray[float64]: ...
    @buffer3.setter
    def buffer3(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def buffer4(self) -> NDArray[float64]: ...
    @buffer4.setter
    def buffer4(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ibuffer1(self) -> NDArray[int64]: ...
    @ibuffer1.setter
    def ibuffer1(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def ibuffer2(self) -> NDArray[int64]: ...
    @ibuffer2.setter
    def ibuffer2(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def ibuffer3(self) -> NDArray[int64]: ...
    @ibuffer3.setter
    def ibuffer3(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def ibuffer4(self) -> NDArray[int64]: ...
    @ibuffer4.setter
    def ibuffer4(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def buffer2d(self) -> NDArray[float64]: ...
    @buffer2d.setter
    def buffer2d(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def z_STdiscs(self) -> NDArray[float64]: ...
    @z_STdiscs.setter
    def z_STdiscs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Positions of semitransparent discs"""
        ...
    @property
    def r_STdiscs(self) -> NDArray[float64]: ...
    @r_STdiscs.setter
    def r_STdiscs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Radii of semitransparent discs"""
        ...
    @property
    def t_STdiscs(self) -> NDArray[float64]: ...
    @t_STdiscs.setter
    def t_STdiscs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Transparency of semitransparent discs"""
        ...
    @property
    def s_STdiscs(self) -> NDArray[int64]: ...
    @s_STdiscs.setter
    def s_STdiscs(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Flag setting which species are absorbed
        by which disc
        """
        ...
    @property
    def lenvfix_STdisc(self) -> NDArray[int64]: ...
    @lenvfix_STdisc.setter
    def lenvfix_STdisc(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        When true, the perveance is scaled as the beam nears the disc to model
        the shorting out of the self fields.
        """
        ...
    @property
    def envfixzscale_STdisc(self) -> NDArray[float64]: ...
    @envfixzscale_STdisc.setter
    def envfixzscale_STdisc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Length (in meters) over which the perveance correction is applied
        to the envelope calculation.
        """
        ...
    @property
    def envfixsscale_STdisc(self) -> NDArray[float64]: ...
    @envfixsscale_STdisc.setter
    def envfixsscale_STdisc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Length (in beam radii) over which the perveance correction is applied
        to the envelope calculation.
        """
        ...
    @property
    def tslicexmin(self) -> NDArray[float64]: ...
    @tslicexmin.setter
    def tslicexmin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """min in x of temperature slices"""
        ...
    @property
    def tslicexmax(self) -> NDArray[float64]: ...
    @tslicexmax.setter
    def tslicexmax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """max in x of temperature slices"""
        ...
    @property
    def tsliceymin(self) -> NDArray[float64]: ...
    @tsliceymin.setter
    def tsliceymin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """min in y of temperature slices"""
        ...
    @property
    def tsliceymax(self) -> NDArray[float64]: ...
    @tsliceymax.setter
    def tsliceymax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """max in y of temperature slices"""
        ...
    @property
    def tslicezmin(self) -> NDArray[float64]: ...
    @tslicezmin.setter
    def tslicezmin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """min in z of temperature slices"""
        ...
    @property
    def tslicezmax(self) -> NDArray[float64]: ...
    @tslicezmax.setter
    def tslicezmax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """max in z of temperature slices"""
        ...
    @property
    def dxti(self) -> NDArray[float64]: ...
    @dxti.setter
    def dxti(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """inverse mesh size in x for temperature slices"""
        ...
    @property
    def dyti(self) -> NDArray[float64]: ...
    @dyti.setter
    def dyti(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """inverse mesh size in y for temperature slices"""
        ...
    @property
    def pnumt(self) -> NDArray[float64]: ...
    @pnumt.setter
    def pnumt(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """nb particles in temperature slices"""
        ...
    @property
    def pnumtw(self) -> NDArray[float64]: ...
    @pnumtw.setter
    def pnumtw(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """weights in temperature slices"""
        ...
    @property
    def vxbart(self) -> NDArray[float64]: ...
    @vxbart.setter
    def vxbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of vx in temperature slices"""
        ...
    @property
    def vybart(self) -> NDArray[float64]: ...
    @vybart.setter
    def vybart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of vy in temperature slices"""
        ...
    @property
    def vzbart(self) -> NDArray[float64]: ...
    @vzbart.setter
    def vzbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of vz in temperature slices"""
        ...
    @property
    def vxsqbart(self) -> NDArray[float64]: ...
    @vxsqbart.setter
    def vxsqbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of vx^2 in temperature slices"""
        ...
    @property
    def vysqbart(self) -> NDArray[float64]: ...
    @vysqbart.setter
    def vysqbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of vy^2 in temperature slices"""
        ...
    @property
    def vzsqbart(self) -> NDArray[float64]: ...
    @vzsqbart.setter
    def vzsqbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of vz^2 in temperature slices"""
        ...
    @property
    def xbart(self) -> NDArray[float64]: ...
    @xbart.setter
    def xbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of x in temperature slices"""
        ...
    @property
    def ybart(self) -> NDArray[float64]: ...
    @ybart.setter
    def ybart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of y in temperature slices"""
        ...
    @property
    def zbart(self) -> NDArray[float64]: ...
    @zbart.setter
    def zbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of z in temperature slices"""
        ...
    @property
    def xsqbart(self) -> NDArray[float64]: ...
    @xsqbart.setter
    def xsqbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of x^2 in temperature slices"""
        ...
    @property
    def ysqbart(self) -> NDArray[float64]: ...
    @ysqbart.setter
    def ysqbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of y^2 in temperature slices"""
        ...
    @property
    def zsqbart(self) -> NDArray[float64]: ...
    @zsqbart.setter
    def zsqbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of z^2 in temperature slices"""
        ...
    @property
    def xvxbart(self) -> NDArray[float64]: ...
    @xvxbart.setter
    def xvxbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of x*vx in temperature slices"""
        ...
    @property
    def xvybart(self) -> NDArray[float64]: ...
    @xvybart.setter
    def xvybart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of x*vx in temperature slices"""
        ...
    @property
    def xvzbart(self) -> NDArray[float64]: ...
    @xvzbart.setter
    def xvzbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of x*vx in temperature slices"""
        ...
    @property
    def yvxbart(self) -> NDArray[float64]: ...
    @yvxbart.setter
    def yvxbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of y*vy in temperature slices"""
        ...
    @property
    def yvybart(self) -> NDArray[float64]: ...
    @yvybart.setter
    def yvybart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of y*vy in temperature slices"""
        ...
    @property
    def yvzbart(self) -> NDArray[float64]: ...
    @yvzbart.setter
    def yvzbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of y*vy in temperature slices"""
        ...
    @property
    def zvxbart(self) -> NDArray[float64]: ...
    @zvxbart.setter
    def zvxbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of z*vz in temperature slices"""
        ...
    @property
    def zvybart(self) -> NDArray[float64]: ...
    @zvybart.setter
    def zvybart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of z*vz in temperature slices"""
        ...
    @property
    def zvzbart(self) -> NDArray[float64]: ...
    @zvzbart.setter
    def zvzbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of z*vz in temperature slices"""
        ...
    @property
    def xybart(self) -> NDArray[float64]: ...
    @xybart.setter
    def xybart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of x*vx in temperature slices"""
        ...
    @property
    def xzbart(self) -> NDArray[float64]: ...
    @xzbart.setter
    def xzbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of x*vx in temperature slices"""
        ...
    @property
    def yzbart(self) -> NDArray[float64]: ...
    @yzbart.setter
    def yzbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of x*vx in temperature slices"""
        ...
    @property
    def kebart(self) -> NDArray[float64]: ...
    @kebart.setter
    def kebart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of kinetic energy"""
        ...
    @property
    def kesqbart(self) -> NDArray[float64]: ...
    @kesqbart.setter
    def kesqbart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of square of kinetic energy"""
        ...
    @property
    def xkebart(self) -> NDArray[float64]: ...
    @xkebart.setter
    def xkebart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of kinetic energy correlations in x"""
        ...
    @property
    def ykebart(self) -> NDArray[float64]: ...
    @ykebart.setter
    def ykebart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of kinetic energy correlations in y"""
        ...
    @property
    def zkebart(self) -> NDArray[float64]: ...
    @zkebart.setter
    def zkebart(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """average of kinetic energy correlations in z"""
        ...
    @property
    def tempx(self) -> NDArray[float64]: ...
    @tempx.setter
    def tempx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """x-temperature in temperature slices"""
        ...
    @property
    def tempy(self) -> NDArray[float64]: ...
    @tempy.setter
    def tempy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """y-temperature in temperature slices"""
        ...
    @property
    def tempz(self) -> NDArray[float64]: ...
    @tempz.setter
    def tempz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """z-temperature in temperature slices"""
        ...
    @property
    def dke(self) -> NDArray[float64]: ...
    @dke.setter
    def dke(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """local energy spread"""
        ...
    @property
    def tempxz(self) -> NDArray[float64]: ...
    @tempxz.setter
    def tempxz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """x-temperature in temperature slices"""
        ...
    @property
    def tempyz(self) -> NDArray[float64]: ...
    @tempyz.setter
    def tempyz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """y-temperature in temperature slices"""
        ...
    @property
    def tempzz(self) -> NDArray[float64]: ...
    @tempzz.setter
    def tempzz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """z-temperature in temperature slices"""
        ...
    @property
    def ntl(self) -> NDArray[int64]: ...
    @ntl.setter
    def ntl(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """nb of slices in locator temperature slices"""
        ...
    @property
    def tslice_locator(self) -> NDArray[int64]: ...
    @tslice_locator.setter
    def tslice_locator(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """locator array for temperature array"""
        ...
