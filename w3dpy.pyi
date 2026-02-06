"""
w3dpy module
===
Copyright (c) 1990-1998, The Regents of the University of California.

All rights reserved.  See LEGAL.LLNL for full text and disclaimer.

This is the parameter and variable database for package W3D of code WARP

3D - PIC package of 3d particle code

Alex Friedman, LLNL, (510)422-0827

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
from .toppy import _Forthon_ParticleGroup

w3d: _Forthon_w3d
"""PIC package of 3D particle code."""
fcompname: str
realsize: int

def langevincollisions3d(*args):
    """
    langevincollisions3d(lself:logical,np:integer,
                         ux1(np):real,uy1(np):real,uz1(np):real,
                         vxmi(np):real,vymi(np):real,vzmi(np):real,
                         density2(np):real,vthsqi2(np):real,
                         q1:real,q2:real,m1:real,m2:real,
                         vthsqinit1:real,vthsqinit2:real,
                         dt:real,loglambda(np):real,epvth:real)
    Langevin collision operator for like and
    unlike particle species
    """
    ...
def compton_scatter_electrons(*args):
    """
    compton_scatter_electrons(photon_energy:real,
                              photon_density(0:nx,0:ny,0:nz):real,
                              photon_px(0:nx,0:ny,0:nz):real,
                              photon_py(0:nx,0:ny,0:nz):real,
                              photon_pz(0:nx,0:ny,0:nz):real,
                              nx:integer, ny:integer, nz:integer, dx:real, dy:real, dz:real,
                              xmmin:real, ymmin:real, zmmin:real, zgrid0:real, dt:real,
                              boost_gamma:real, time:real, weightingmethod:integer,
                              anglethreshold:real,
                              electrongroup:ParticleGroup, electrons:integer,
                              photongroup:ParticleGroup, photons:integer,
                              tbirthpid:integer, scattercountpid:integer,
                              withgammaeffective:logical, scatterelectron:logical)
    Scatters electrons off of a background photon density
    """
    ...
def mugrdbpush(*args):
    """
    mugrdbpush(pgroup:ParticleGroup,np,is,ipmin,dtb:real,needcalcgradb)
    does the mu grad B parallel acceleration
    and corresponding change to vperp
    """
    ...
def xpush3dintrp(*args):
    """
    xpush3dintrp(pgroup:ParticleGroup,np,is,ipmin,dt:real)
    does the interpolated x push
    """
    ...
def getvperpparsq(*args):
    """
    getvperpparsq(pgroup:ParticleGroup,np,ipmin)
    finds v_perp^2, v_parallel^2, vparallel/B,v^2
    of particles
    """
    ...
def getveff(*args):
    """
    getveff(pgroup:ParticleGroup,np,is,ipmin,x(np):real,y(np):real,z(np):real,
            ex(np):real,ey(np):real,ez(np):real,bx(np):real,by(np):real,bz(np):real,
            predcor:string,dt:real)
    gets components of interpolated velocity used in x push
    """
    ...
def getvdrift(*args):
    """
    getvdrift(np,is,x(np):real,y(np):real,z(np):real,gaminv(np):real,
              ex(np):real,ey(np):real,ez(np):real,bx(np):real,by(np):real,bz(np):real)
    calculates vdrift from ExB and gradB
    """
    ...
def setfields(*args):
    """
    setfields(pgroup:ParticleGroup,np,is,ipmin,x(np):real,y(np):real,z(np):real,
              ex(np):real,ey(np):real,ez(np):real,bx(np):real,by(np):real,bz(np):real,
              dt:real)
    sets E,B at particle arrays; determines interpolation
    parameter alpha and its complement alphabar
    """
    ...
def getgradbsq(*args):
    """
    getgradbsq(np,is,x(np):real,y(np):real,z(np):real,
               bx(np):real,by(np):real,bz(np):real)
    calculates or fetches grad B^2 components
    """
    ...
def getalphas(*args):
    """
    getalphas(np,is,ipmin,x(np):real,y(np):real,z(np):real,dt:real)
    calculate interpolation parameter alpha
    """
    ...
def geteb(*args):
    """
    geteb(pgroup:ParticleGroup,np,is,ipmin,x(np):real,y(np):real,z(np):real,dt:real)
    fetch E and B fields
    """
    ...
def set_polarization(*args):
    """
    set_polarization(rho(0:nx,0:nz),nx,nz,dx:real,dz:real,xmin:real,zmin:real)
    calculates x polarization and ratio of z to x polarization
    x-y geometry only, for now.
    """
    ...
def oldsetup():
    """sets up pid indices for interpolation routines"""
    ...
def w3dgen(): ...
def w3dexe(): ...
def w3dfin(): ...
def divxy(*args):
    """
    divxy(pgroup:ParticleGroup,iz,ndiv,
          divx(0:ndiv):real,divy(0:ndiv):real,divvx(0:ndiv):real,
          divvx2(0:ndiv):real,divvy(0:ndiv):real,
          divvy2(0:ndiv):real,wnpx(0:ndiv):real,wnpy(0:ndiv):real,itask)
    calculates RMS vx and vy versus x and y
    """
    ...
def exteb3d(*args):
    """
    exteb3d(np:integer,xp(np):real,yp(np):real,zp(np):real,uzp(np):real,
            gaminv(np):real,dtl:real,dtr:real,
            bx(np):real,by(np):real,bz(np):real,
            ex(np):real,ey(np):real,ez(np):real,
            m:real,q:real,bendres(np):real,bendradi(np):real,dt:real)
    Sets external E and B fields
    """
    ...
def othere3d(*args):
    """
    othere3d(np:integer,xp(np):real,yp(np):real,zp(np):real,
             zbeam:real,zimax:real,zimin:real,
             straight:real,ifeears,eears:real,eearsofz(0:nzzarr):real,
             dzzi:real,nzzarr,
             zzmin:real,dedr:real,dexdx:real,deydy:real,dbdr:real,
             dbxdy:real,dbydx:real,
             ex(np):real,ey(np):real,ez(np):real,
             bx(np):real,by(np):real,bz(np):real)
    Sets external E field
    """
    ...
def getese3d():
    """Computes electrostatic energy"""
    ...
def getese():
    """Computes electrostatic energy"""
    ...
def gtlchg3d():
    """Computes line charge density"""
    ...
def gtlchg():
    """Computes line charge density"""
    ...
def gtlchg3dfromrho(*args):
    """
    gtlchg3dfromrho(nxlocal:integer,nylocal:integer,nzlocal:integer,
                    nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
                    rho(-nxguardrho:nxlocal+nxguardrho,
                        -nyguardrho:nylocal+nyguardrho,
                        -nzguardrho:nzlocal+nzguardrho):real,
                    dx:real,dy:real,dz:real,
                    zgrid:real,zmminlocal:real,
                    l2symtry:logical,l4symtry:logical,islastproc:logical)
    Computes line charge density from the rho array in 3D
    """
    ...
def gtlchgrzfromrho(*args):
    """
    gtlchgrzfromrho(nxlocal:integer,nzlocal:integer,
                    nxguardrho:integer,nzguardrho:integer,
                    rho:real,dx:real,dz:real,
                    zgrid:real,zmminlocal:real,islastproc:logical)
    Computes line charge density from the rho array in RZ
    """
    ...
def getese3dfromrhophi(*args):
    """
    getese3dfromrhophi(nx:integer,ny:integer,nz:integer,
                       nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
                       nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
                       rho:real,phi:real,
                       dx:real,dy:real,dz:real,
                       l4symtry:logical,l2symtry:logical,ese:real)
    Computes electrostatic energy from the input arrays
    """
    ...
def geteserzfromrhophi(*args):
    """
    geteserzfromrhophi(nx:integer,nz:integer,
                       nxguardphi:integer,nzguardphi:integer,
                       nxguardrho:integer,nzguardrho:integer,
                       rho:real,phi:real,
                       dx:real,dz:real,xmmin:real,ese:real)
    Computes electrostatic energy from the input arrays
    """
    ...
def inject3d(*args):
    """
    inject3d(itask:integer,pgroup:ParticleGroup)
    Injection routine
    """
    ...
def injctint(*args):
    """
    injctint(pgroup:ParticleGroup)
    Initialization for injection
    """
    ...
def fill_inj():
    """
    Initializes arrays describing the geometry of the
    emitting surface. Automatically called.
    """
    ...
def inj_sete(*args):
    """
    inj_sete(pgroup:ParticleGroup,ipmin:integer,np:integer,
             ex(np):real,ey(np):real,ez(np):real)
    Calculate the E field for particles near the
    emitting surface.
    """
    ...
def inj_sete3d(*args):
    """
    inj_sete3d(np:integer,xp(np):real,yp(np):real,zp(np):real,pid(np):real,
               ex(np):real,ey(np):real,ez(np):real)
    Calculate the E field for particles near the
    emitting surface.
    """
    ...
def inj_transform(*args):
    """
    inj_transform(np:integer,x(np):real,y(np):real,z(np):real,
                  ni:integer,ijp(ni):integer,
                  tsign:integer,lshift:logical)
    Transforms coordinates into and out of frame
    of injection sources
    """
    ...
def createparticlesincells(*args):
    """
    createparticlesincells(nx:integer,ny:integer,nz:integer,
                           rnn(0:nx,0:ny,0:nz):real,
                           exgrid(0:nx+1,0:ny,0:nz):real,
                           eygrid(0:nx,0:ny+1,0:nz):real,
                           ezgrid(0:nx,0:ny,0:nz+1):real,
                           condid(0:nx,0:ny,0:nz):real,
                           lcylindrical:logical,
                           dx:real,dy:real,dz:real,
                           nn:integer,xx(nn):real,yy(nn):real,zz(nn):real,
                           ex(nn):real,ey(nn):real,ez(nn):real,pp(nn):real)
    Creates particles at each grid cell
    """
    ...
def loadrho3d(*args):
    """
    loadrho3d(pgroup:ParticleGroup,ins:integer,nps:integer,is:integer,
              lzero:logical,lfinalize_rho:logical)
    Provides a simple interface to the charge density
    loading routine setrho3d
    """
    ...
def finalizerho():
    """
    Finish the rho accumulation, taking care of parallel
    communication and boundary conditions
    """
    ...
def fetchphi(*args):
    """
    fetchphi(n:integer,x(n):real,y(n):real,z(n):real,p(n):real)
    Fetches the electrostatic potential at the given
    list of locations. It uses whatever geometry and
    field solver that is active.
    """
    ...
def setupFields3dParticles():
    """Sets up the Fields3dParticles group"""
    ...
def setrhoandphiforfieldsolve(*args):
    """
    setrhoandphiforfieldsolve(rhop:real,phip:real)
    Copies data from rhop to rho - mainly for parallel
    """
    ...
def setrhoforfieldsolve3d(*args):
    """
    setrhoforfieldsolve3d(nxlocal:integer,nylocal:integer,nzlocal:integer,
                          rho(-nxguardrho:nxlocal+nxguardrho,
                              -nyguardrho:nylocal+nyguardrho,
                              -nzguardrho:nzlocal+nzguardrho):real,
                          nxp:integer,nyp:integer,nzp:integer,
                          rhop(-nxguardrho:nxp+nxguardrho,
                               -nyguardrho:nyp+nyguardrho,
                               -nzguardrho:nzp+nzguardrho):real,
                          nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
                          fsdecomp:Decomposition,ppdecomp:Decomposition)
    Copies data from rhop to rho - for parallel
    """
    ...
def getphipforparticles(*args):
    """
    getphipforparticles(indts:integer)
    Copies data from phi to phip - mainly for parallel
    """
    ...
def getphipforparticles3d(*args):
    """
    getphipforparticles3d(nc:integer,nxlocal:integer,nylocal:integer,
                          nzlocal:integer,
                          nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
                          phi:real,
                          nxp:integer,nyp:integer,nzp:integer,phip:real,
                          fsdecomp:Decomposition,ppdecomp:Decomposition)
    Calls the parallel routine for copying phi into phip
    """
    ...
def allocateselfepforparticles(*args):
    """
    allocateselfepforparticles(lforce:logical)
    Allocates selfep if needed
    """
    ...
def allocateselfeforfieldsolve():
    """Allocates selfe if needed"""
    ...
def padvnc3d(*args):
    """
    padvnc3d(center:string,pgroup:ParticleGroup)
    Advances particles and rho
    """
    ...
def perphi3d():
    """Equates end slices of phi for periodicity"""
    ...
def setboundsfromflags(*args):
    """
    setboundsfromflags(bounds(0:5):integer,boundxy:integer,bound0:integer,
                       boundnz:integer,
                       l2symtry:integer,l4symtry:integer)
    """
    ...
def applyrhoboundaryconditions():
    """Applies boundary conditions to rho"""
    ...
def applyrhoboundaryconditions3d(*args):
    """
    applyrhoboundaryconditions3d(nc:integer,
                         nxlocal:integer,nylocal:integer,nzlocal:integer,
                         nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
                         rho:real,bounds(0:5):integer,fsdecomp:Decomposition,
                         lrz:logical)
    Applies boundary conditions to 3-D rho
    """
    ...
def prntpa3d(*args):
    """
    prntpa3d(lprntpara:logical)
    Prints out 3d specific stuff (like prntpara())
    """
    ...
def bendez3d(*args):
    """
    bendez3d(np,xp(np):real,zp(np):real,ez(np):real,
             bendres(np):real,bendradi(np):real,
             bends:logical,bnezflag:logical,linbend:logical)
    Corrects axial electric field for warped geometry
    """
    ...
def epush3d(*args):
    """
    epush3d(np,uxp(np):real,uyp(np):real,uzp(np):real,
            ex(np):real,ey(np):real,ez(np):real,q:real,m:real,dt:real)
    Particle velocity advance from E field
    """
    ...
def epusht3d(*args):
    """
    epusht3d(np,uxp(np):real,uyp(np):real,uzp(np):real,
            ex(np):real,ey(np):real,ez(np):real,q:real,m:real,dt:real,fdt:real)
    Particle velocity advance from E field with varying dt
    """
    ...
def bpush3d(*args):
    """
    bpush3d(np,uxp(np):real,uyp(np):real,uzp(np):real,gaminv(np):real,
            bx(np):real,by(np):real,bz(np):real,
            q:real,m:real,dt:real,ibpush:integer)
    Particle velocity advance from B field
    """
    ...
def bpusht3d(*args):
    """
    bpusht3d(np,uxp(np):real,uyp(np):real,uzp(np):real,gaminv(np):real,
             bx(np):real,by(np):real,bz(np):real,
             q:real,m:real,dtp(np):real,fdt:real,ibpush:integer)
    Particle velocity advance from B field with varying dt
    """
    ...
def xpush3d(*args):
    """
    xpush3d(np,xp(np):real,yp(np):real,zp(np):real,
            uxp(np):real,uyp(np):real,uzp(np):real,gaminv(np):real,dt:real)
    Particle position advance
    """
    ...
def xpusht3d(*args):
    """
    xpusht3d(np,xp(np):real,yp(np):real,zp(np):real,
            uxp(np):real,uyp(np):real,uzp(np):real,gaminv(np):real,fdt:real)
    Particle position advance with varying dt
    """
    ...
def ebcancelpush3d(*args):
    """
    ebcancelpush3d(np,uxp(np):real,uyp(np):real,uzp(np):real,gi(np):real,
                      exp(np):real,eyp(np):real,ezp(np):real,
                      bxp(np):real,byp(np):real,bzp(np):real,
                      q:real,m:real,dt:real,which:integer)
    velocity push with E+vxB cancellation
    """
    ...
def ebcancelpush3dt(*args):
    """
    ebcancelpush3dt(np,uxp(np):real,uyp(np):real,uzp(np):real,gi(np):real,
                      exp(np):real,eyp(np):real,ezp(np):real,
                      bxp(np):real,byp(np):real,bzp(np):real,
                      q:real,m:real,dt(np):real,which:integer)
    velocity push with E+vxB cancellation
    """
    ...
def seteears():
    """Sets eearsofz, the axial confining field"""
    ...
def sete3d(*args):
    """
    sete3d(phi1d:real,selfe:real,np,xp(np):real,yp(np):real,zp(np):real,zgrid:real,
           xmmin:real,ymmin:real,zmmin:real,dx:real,dy:real,dz:real,
           nx:integer,ny:integer,nz:integer,
           nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
           nxguarde:integer,nyguarde:integer,nzguarde:integer,
           efetch:integer,depos_order(0:2):integer,
           ex(np):real,ey(np):real,ez(np):real,
           l2symtry:logical,l4symtry:logical,lcylindrical:logical)
    Sets internal E field
    """
    ...
def getselfe3d(*args):
    """
    getselfe3d(phi(-nxguardphi:nx+nxguardphi,
                   -nyguardphi:ny+nyguardphi,
                   -nzguardphi:nz+nzguardphi):real,
               nx:integer,ny:integer,nz:integer,
               nxguardphi:integer,nyguardphi:integer,nzguardphi:integer,
               selfe(0:2,-nxguarde:nx+nxguarde,
                         -nyguarde:ny+nyguarde,
                         -nzguarde:nz+nzguarde):real,
               nxguarde:integer,nyguarde:integer,nzguarde:integer,
               dx:real,dy:real,dz:real,
               lzero:logical)
    Calculates the self-E via finite difference of phi
    """
    ...
def setrho3d(*args):
    """
    setrho3d(rho(-nxguardrho:nx+nxguardrho,
                 -nyguardrho:ny+nyguardrho,
                 -nzguardrho:nz+nzguardrho):real,
             np:integer,xp(np):real,yp(np):real,zp(np):real,zgrid:real,
             q:real,wght:real,depos:string,depos_order(0:2):integer,
             nx:integer,ny:integer,nz:integer,
             nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
             dx:real,dy:real,dz:real,xmmin:real,ymmin:real,zmmin:real,
             l2symtry:logical,l4symtry:logical,lcylindrical:logical)
    Computes charge density on a 3D grid.
    Calls one of several different routines based on the
    value of depos.
    """
    ...
def setrho3dw(*args):
    """
    setrho3dw(rho(-nxguardrho:nx+nxguardrho,
                  -nyguardrho:ny+nyguardrho,
                  -nzguardrho:nz+nzguardrho):real,
              np:integer,xp(np):real,yp(np):real,zp(np):real,zgrid:real,
              wfact(np):real,
              q:real,wght:real,depos:string,depos_order(0:2):integer,
              nx:integer,ny:integer,nz:integer,
              nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
              dx:real,dy:real,dz:real,xmmin:real,ymmin:real,zmmin:real,
              l2symtry:logical,l4symtry:logical,lcylindrical:logical)
    Computes charge density on a 3D grid
    using variable weighted particles
    """
    ...
def setrho3ddirect2(*args):
    """
    setrho3ddirect2(rho(-nxguardrho:nx+nxguardrho,
                        -nyguardrho:ny+nyguardrho,
                        -nzguardrho:nz+nzguardrho):real,
                    np:integer,
                    xp(np):real,yp(np):real,zp(np):real,zgrid:real,q:real,wght:real,
                    nx:integer,ny:integer,nz:integer,
                    nxguardrho:integer,nyguardrho:integer,nzguardrho:integer,
                    dx:real,dy:real,dz:real,xmmin:real,ymmin:real,zmmin:real,
                    l2symtry:logical,l4symtry:logical,lcylindrical:logical)
    Computes charge density on a 2D or 3D grid, with
    the option of cylindrical coordinates.
    """
    ...
def sezax3d():
    """Sets EZAX, Ez on axix"""
    ...
def sezax():
    """Sets EZAX, Ez on axix"""
    ...
def sphiax3d():
    """Sets PHIAX, E. S. potential on axis"""
    ...
def sphiax():
    """Sets PHIAX, E. S. potential on axis"""
    ...
def srhoax3d():
    """Sets RHOAX, charge density on axis"""
    ...
def srhoax():
    """Sets RHOAX, charge density on axis"""
    ...
def rhodia3d():
    """Sets rhomid and rhomax diagnostics"""
    ...
def rhodia():
    """Sets rhomid and rhomax diagnostics"""
    ...
def stckxy3d(*args):
    """
    stckxy3d(pgroup:ParticleGroup,js:integer,zbeam:real,lcountaslost:logical)
    Enforces transverse absorbing boundaries
    """
    ...
def stptcl3d(*args):
    """
    stptcl3d(pgroup:ParticleGroup)
    Particle initializer
    """
    ...
def setrstar(*args):
    """
    setrstar(rstar(-1:nz+1):real,nz:integer,dz:real,zmmin:real,zgrid:real)
    Loads radius of reference orbit into rstar array
    """
    ...
def fieldsol3d(*args):
    """
    fieldsol3d(iwhich)
    Bent-self-field iterative solver
    """
    ...
def vp3d(*args):
    """
    vp3d(iwhich)
    The 3d Poisson solver
    """
    ...
def pltfld3d(*args):
    """
    pltfld3d(fld:string,freqflag:integer)
    Controls field plots
    """
    ...
def multpole(*args):
    """
    multpole(lmod:integer,nlmod:integer,irpowmx:integer,
             lcosex:logical,lsinex:logical,aper:real,xcen:real,ycen:real,
             nmult:integer,nres:integer,tol:real)
    calculate the multipole moments of the potential
    """
    ...
def inj_smoother(*args):
    """
    inj_smoother(nx:integer,ny:integer,inj_phi(0:nx,0:ny):real,
                 dx:real,dy:real,xmmin:real,ymmin:real,
                 x0:real,y0:real,a0:real,b0:real,
                 inj_nsmooth:integer)
    """
    ...
def getinj_phi(): ...
def getinj_phi_3d(): ...
def gettinj_phi(): ...
def fetche3d(*args):
    """fetche3d(pgroup:ParticleGroup,ipmin:integer,ip:integer,is:integer)"""
    ...
def fetchb3d(*args):
    """fetchb3d(pgroup:ParticleGroup,ipmin:integer,ip:integer,is:integer)"""
    ...
def fetche3dfrompositions(*args):
    """
    fetche3dfrompositions(jsid:integer,indts:integer,n:integer,
                          x(n):real,y(n):real,z(n):real,
                          ex(n):real,ey(n):real,ez(n):real,
                          bx(n):real,by(n):real,bz(n):real)
    """
    ...
def particlegridboundaries3d(*args):
    """particlegridboundaries3d(pgroup:ParticleGroup,js:integer)"""
    ...
def particleboundaries3d(*args):
    """particleboundaries3d(pgroup:ParticleGroup,js:integer,lcallcontrollers:logical)"""
    ...
def particleboundariesxy(*args):
    """particleboundariesxy(pgroup:ParticleGroup,js:integer,lcallcontrollers:logical)"""
    ...
def loadperpdist0(*args):
    """
    loadperpdist0(kioff:integer,np:integer,
                  x(np):real,y(np):real,xp(np):real,yp(np):real,
                  rx(np):real,ry(np):real,rxp(np):real,ryp(np):real,
                  epsx(np):real,epsy(np):real)
    """
    ...
def loadperpdist(*args):
    """
    loadperpdist(kioff:integer,np:integer,
                 x(np):real,y(np):real,r(np):real,t(np):real,
                 xp(np):real,yp(np):real,
                 rx(np):real,ry(np):real,rxp(np):real,ryp(np):real,
                 epsx(np):real,epsy(np):real)
    """
    ...
def check_cc3d(*args):
    """check_cc3d(pgroup:ParticleGroup,is:integer,ipmin:integer,np:integer)"""
    ...
def set_aperture_e(): ...
def setuppadvncsubcyclingaveraging(*args):
    """setuppadvncsubcyclingaveraging(it:integer,center:string,pgroup:ParticleGroup)"""
    ...
def ijcoll2d(*args):
    """
    ijcoll2d(i1:integer,i2:integer,np1:integer,np2:integer,
             nxp:integer,nzp:integer,ux1:real,ux2:real,uy1:real,uy2:real,
             uz1:real,uz2:real,depvth:real,x1:real,z1:real,x2:real,z2:real,
             lx:real,lz:real,aion1:real,zion1:real,aion2:real,zion2:real,
             nion1:real,nion2:real,vthmisq1:real,vthmisq2:real,dnudt:real,
             dncint:integer,ixbc:integer,izbc:integer)
    Unlike particle collision routine
    """
    ...
def pdiag2d(*args):
    """
    pdiag2d(x2:real,y2:real,ux2:real,uy2:real,uz2:real,pdmy2:real,np2:integer,
            lx:real,ly:real,nxp:integer,nyp:integer,s0:real,
            svx:real,svy:real,svz:real,se:real,ixbc:integer,izbc:integer)
    Computes grid deposition of moments
    """
    ...
def setupgridextent():
    """Sets up grid cell sizes and mesh arrays"""
    ...
def sortparticlesbyindex1(*args):
    """
    sortparticlesbyindex1(n:integer,indx(n):integer,x(n):real,y(n):real,z(n):real,
                          uz(n):real,nw:integer,wfact(nw):real,nblocks:integer,
                          xout(n):real,yout(n):real,zout(n):real,uzout(n):real,
                          wfactout(nw):real,pcounts(0:nblocks-1):integer)
    """
    ...
def sortparticlesbyindex2(*args):
    """
    sortparticlesbyindex2(n:integer,indx(n):integer,x(n):real,y(n):real,z(n):real,
                          ux(n):real,uy(n):real,uz(n):real,gaminv(n):real,
                          nw:integer,wght(nw):real,
                          nblocks:integer,
                          xout(n):real,yout(n):real,zout(n):real,
                          uxout(n):real,uyout(n):real,uzout(n):real,
                          gaminvout(n):real,wghtout(nw):real,
                          pcounts(0:nblocks-1):integer)
    """
    ...
def sortparticlesbyindexgetisort(*args):
    """
    sortparticlesbyindexgetisort(n:integer,indx(n):integer,
                                 x(n):real,y(n):real,z(n):real,
                                 nblocks:integer,
                                 xout(n):real,yout(n):real,zout(n):real,
                                 isort(n):integer,pcounts(0:nblocks-1):integer)
    """
    ...
def getichild(*args):
    """
    getichild(gridnumb:integer,np:integer,x(np):real,y(np):real,z(np):real,
              ichild(np):integer,
              nx:integer,ny:integer,nz:integer,grid(0:nx,0:ny,0:nz):integer,
              xmin:real,xmax:real,ymin:real,ymax:real,
              zmin:real,zmax:real,
              zgrid:real,l2symtry:logical,l4symtry:logical)
    Gathers data from a 3-D grid using nearest grid point.
    """
    ...
def getichildpositiveonly(*args):
    """
    getichildpositiveonly(gridnumb:integer,np:integer,
                          x(np):real,y(np):real,z(np):real,
                          ichild(np):integer,
                          nx:integer,ny:integer,nz:integer,
                          grid(0:nx,0:ny,0:nz):integer,
                          xmin:real,xmax:real,ymin:real,ymax:real,
                          zmin:real,zmax:real,
                          zgrid:real,l2symtry:logical,l4symtry:logical)
    Gathers data from a 3-D grid using nearest grid point.
    Only gathers positive values.
    """
    ...
def smooth121nonzero(*args):
    """
    smooth121nonzero(uin:real,uout:real,nx:integer,ny:integer,nz:integer)
    Perform a 1/4-1/2-1/4 smoothing on only the nonzero data
    """
    ...
def smooth121nonzerorz(*args):
    """
    smooth121nonzerorz(uin:real,uout:real,nx:integer,nz:integer)
    Perform a 1/4-1/2-1/4 smoothing on only the nonzero data for RZ array
    """
    ...
def getabsgrad3d(*args):
    """
    getabsgrad3d(nx:integer,ny:integer,nz:integer,
                 f(0:nx,0:ny,0:nz):real,gr(0:nx,0:ny,0:nz):real,
                 dx:real,dy:real,dz:real)
    """
    ...
def addsortedefield(*args):
    """
    addsortedefield(n:integer,isort(0:n-1):integer,
                    tex(0:n-1):real,tey(0:n-1):real,tez(0:n-1):real,
                    ex(0:n-1):real,ey(0:n-1):real,ez(0:n-1):real)
    """
    ...
def addsortedpotential(*args):
    """
    addsortedpotential(n:integer,isort(0:n-1):integer,
                    tpotential(0:n-1):real,
                    potential(0:n-1):real)
    """
    ...
def getextpart(*args):
    """getextpart(pgroup:ParticleGroup)"""
    ...
def setupgrid3dtype(*args):
    """
    setupgrid3dtype(grid:Grid3dtype,check:logical)
    Checks the consistency of Grid3dtype input and allocates the grid
    If check is false, then the input is inconsistent.
    """
    ...
def setupgrid2dtype(*args):
    """
    setupgrid2dtype(grid:Grid2dtype,check:logical)
    Checks the consistency of Grid3dtype input and allocates the grid
    If check is false, then the input is inconsistent.
    """
    ...
def setupdecompositionw3d():
    """Setup the domain decomposition"""
    ...
def domaindecomposefields(*args):
    """
    domaindecomposefields(nz:integer,nprocs:integer,lfsautodecomp:logical,
            izfsdecomp(0:nprocs-1):integer,nzfsdecomp(0:nprocs-1):integer,
            overlap:integer)
    Do the domain decomposition for the field solver
    """
    ...
def domaindecomposeparticles(*args):
    """
    domaindecomposeparticles(nz:integer,nprocs:integer,
                    nzguardrho:integer,zmmin:real,
                    dz:real,zdecomp(0:nprocs-1):real,lautodecomp:logical,
                    izpdecomp(0:nprocs-1):integer,nzpdecomp(0:nprocs-1):integer,
                    zpslmin(0:nprocs-1):real,zpslmax(0:nprocs-1):real)
    Do the domain decomposition for the particles
    """
    ...
def initializedecomp(*args):
    """
    initializedecomp(decomp:Decomposition)
    Does some setup for a decompostion object
    """
    ...
def flagparticlesbysortedssn(*args):
    """
    flagparticlesbysortedssn(flag:real,np:integer,ssn(np):real,pflag(np):real,
                             nflagged:integer,ssnflagged(nflagged):real)
    Flag all of the particles listed in the sorted ssnflagged array
    """
    ...
def transferarray1toarray23d(*args):
    """
    transferarray1toarray23d(nx1:integer,ny1:integer,nz1:integer,
                             array1(-nxguard:nx1+nxguard,
                                    -nyguard:ny1+nyguard,
                                    -nzguard:nz1+nzguard):real,
                             nx2:integer,ny2:integer,nz2:integer,
                             array2(-nxguard:nx2+nxguard,
                                    -nyguard:ny2+nyguard,
                                    -nzguard:nz2+nzguard):real,
                             nxguard:integer,nyguard:integer,nzguard:integer,
                             lsendguards:logical,
                             decomp1:Decomposition,decomp2:Decomposition)
    Transfers data from one decomposition to another
    """
    ...
def perp_cfe_den():
    """Calculates the CFE density profile"""
    ...
def bessi0(*args):
    """
    bessi0(x:real)
    Modified Bessel function I_0(x) for real x
    """
    ...
def bessi1(*args):
    """
    bessi1(x:real)
    Modified Bessel function I_1(x) for real x
    """
    ...
def bessi(*args):
    """
    bessi(n:integer,x:real)
    Modified Bessel function I_n(x)
    for real x and integer n >= 2
    """
    ...
def te_den_exp_coeff(*args):
    """
    te_den_exp_coeff(delta:real,nterm:integer,alpha(0:nterm):real)
    Calculate expansion coefficients for CF TE density profile
    """
    ...
def te_den_exp(*args):
    """
    te_den_exp(rho:real,delta:real,nterm:integer,alpha(0:nterm):real,tol:real)
    Calculate the density of a CF TE using a series expansion
    """
    ...
def te_denp_exp(*args):
    """
    te_denp_exp(rho:real,delta:real,nterm:integer,alpha(0:nterm):real,tol:real)
    Calculate the derivative with respect of rho of the density of a
    CF TE using a series expansion
    """
    ...
def te_rho_max(*args):
    """
    te_rho_max(delta:real,frac:real)
    Estimate max value of norm radius rho where norm density = frac for CF TE
    """
    ...
def te_delta_est(*args):
    """
    te_delta_est(sc_param:real)
    Estimate the value of delta needed for an rms equiv TE
    """
    ...
def te_radial_den(*args):
    """
    te_radial_den(delta:real)
    Calculate the normalized radial density profile of TE for dimensionless
    space-charge parameter delta
    """
    ...
def integrate_test(*args):
    """
    integrate_test(y(nvar,nstep):real,nvar:integer,nstep:integer,x1:real,x2:real)
    temp routine link for debugging
    """
    ...
def te_constr_test(*args):
    """
    te_constr_test(sc_param:real,delta:real)
    temp routine link for debugging
    """
    ...
def te_delta_root_test(*args):
    """
    te_delta_root_test(sc_param:real,delta_1:real,delta_2:real,tol:real)
    temp routine link for debugging
    """
    ...
def smooth3d_121(*args):
    """
    smooth3d_121(q(0:nx,0:ny,0:nz):real,nx:integer,ny:integer,nz:integer,
                   npass(3):integer,alpha(3):real)
    three points linear smoothing
    """
    ...
def smooth3d_121withbounds(*args):
    """
    smooth3d_121withbounds(q(0:nx,0:ny,0:nz):real,nx:integer,ny:integer,nz:integer,
                   npass(3):integer,alpha(3):real,bounds(0:5):integer)
    three points linear smoothing, taking into account boundary conditions
    """
    ...
def smooth3d_121_stride(*args):
    """
    smooth3d_121_stride(q(0:nx,0:ny,0:nz):real,nx:integer,ny:integer,nz:integer,
                        npass(3):integer,alpha(3):real,stride(3):integer)
    three points linear smoothing with stride
    """
    ...
def smoothcirc_121_stride(*args):
    """
    smoothcirc_121_stride(q(0:nx,0:nz,0:nm):complex,nx:integer,nz:integer,
                        nm:integer,npass(3):integer,alpha(3):real,stride(3):integer)
    three points linear smoothing with stride
    """
    ...
def smooth3d_121_stride_mask(*args):
    """
    smooth3d_121_stride_mask(q(0:nx,0:ny,0:nz):real,mask(0:nx,0:ny,0:nz):real,
                        nx:integer,ny:integer,nz:integer,
                        npass(3):integer,alpha(3):real,stride(3):integer)
    three points linear smoothing with stride
    """
    ...
def smooth_poly(*args):
    """
    smooth_poly(q(0:nx,0:ny,0:nz):real,nx:integer,ny:integer,nz:integer,sten(0:4):real)
    performs smoothing in z with nine points stencil
    """
    ...

class w3derror(Exception): ...

def Grid3dtype() -> _Forthon_Grid3dtype:
    """Creates a new instance of fortran derived type Grid3dtype"""
    ...
@type_check_only
class _Forthon_Grid3dtype(_ForthonObject):
    """
    Forthon derived type of instances made by the `Grid3dtype()` constructor.
    This class is for type checking only.
    """
    nx: int
    ny: int
    nz: int
    nxguard: int
    nyguard: int
    nzguard: int
    dx: float
    dy: float
    dz: float
    dxi: float
    dyi: float
    dzi: float
    xmin: float
    xmax: float
    ymin: float
    ymax: float
    zmin: float
    zmax: float
    @property
    def grid(self) -> NDArray[float64]: ...
    @grid.setter
    def grid(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore

def Grid2dtype() -> _Forthon_Grid2dtype:
    """Creates a new instance of fortran derived type Grid2dtype"""
    ...
@type_check_only
class _Forthon_Grid2dtype(_ForthonObject):
    """
    Forthon derived type of instances made by the `Grid2dtype()` constructor.
    This class is for type checking only.
    """
    nx: int
    ny: int
    nxguard: int
    nyguard: int
    dx: float
    dy: float
    dxi: float
    dyi: float
    xmin: float
    xmax: float
    ymin: float
    ymax: float
    @property
    def grid(self) -> NDArray[float64]: ...
    @grid.setter
    def grid(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore

@type_check_only
class _Forthon_w3d(_ForthonObject):
    """
    Forthon type of the singleton object `w3d`.
    This class is for type checking only.
    """
    icrhoxy4: int
    """rho contours 4 zwindows / page"""
    icrhozx4: int
    """rho contours 4 ywindows / page"""
    icrhozy4: int
    """rho contours 4 xwindows / page"""
    icphixy4: int
    """phi contours 4 zwindows / page"""
    icphizx4: int
    """phi contours 4 ywindows / page"""
    icphizy4: int
    """phi contours 4 xwindows / page"""
    rwallfac: float
    """factor for g factor in w3dgen"""
    bndftol: float
    """relative tol for b-s-f iteration"""
    bndfflag: int
    """flag, bent-self-field iteration"""
    bnprflag: int
    """flag, printing b-s-f iterations"""
    bnezflag: int
    """flag, bend Ez correction"""
    bnjtflag: int
    """flag, bend 'jump term' correction"""
    bndfitmx: int
    """maximum number of b-s-f iterations"""
    l2symtry: int
    """Turns on 2-fold symmetry"""
    l4symtry: int
    """Turns on 4-fold symmetry"""
    lbeforefs: int
    """Turns on call to python function 'beforefs'"""
    lafterfs: int
    """Turns on call to python function 'afterfs'"""
    lbeforelr: int
    """Turns on call to python function 'beforelr'"""
    lafterloadrho: int
    """Turns on call to python function 'afterloadrho'"""
    lothereuser: int
    """Turns on call to python function 'othereuser'"""
    lbeforescraper: int
    """Turns on call to python function 'beforescraper'"""
    lafterscraper: int
    """Turns on call to python function 'afterscraper'"""
    lcallscraper: int
    """Turns on call to python function 'callscraper'"""
    lcallparticleloader: int
    """Turns on call to python function 'callparticleloader'"""
    luserappliedfields: int
    """
    Turns on call to python function 'userappliedfields'
    just before particle advance
    """
    lmiddlexpush: int
    """Turns on call to python function 'usermiddlexpush'"""
    lmiddlevpush: int
    """Turns on call to python function 'usermiddlevpush'"""
    laftervpush: int
    """Turns on call to python function 'useraftervpush'"""
    solvergeom: int
    """Geometry of field solver"""
    XYZgeom: int
    """3D-XYZ geometry will be used if solvergeom=XYZgeom"""
    RZgeom: int
    """axisymmetric RZ geometry will be used if solvergeom=RZgeom"""
    AMRgeom: int
    """3D geometry using AMR if solvergeom=AMRgeom"""
    XZgeom: int
    """2-D sheath geometry"""
    XYgeom: int
    """2-D planar geometry"""
    Zgeom: int
    """1-D planar geometry"""
    Rgeom: int
    """1-D radial geometry"""
    Ygeom: int
    """1-D planar geometry"""
    lgetese3d: int
    """
    Sets whether electrostatic-energy is calculated,
    the product of rho and phi.
    This calculation is expense so this flag was
    added to turn it off if desired.
    """
    lgtlchg3d: int
    """
    Sets whether the line-charge is gathered.
    This calculation is expense so this flag was
    added to turn it off if desired.
    """
    lrhodia3d: int
    """
    Sets whether rho diagnostics are done,
    calculating rhomid and rhomax along the axis.
    This calculation is expense so this flag was
    added to turn it off if desired.
    """
    lpltfld3d: int
    """
    When true, the compiled pltfld3d calls the
    interpreter function 'pltfld3d' with the
    appropriate arguments and then returns.
    """
    lgetvzofz: int
    """Sets wether vzofz is calculated"""
    lsrhoax3d: int
    """Sets wether the charge density on axis is calculated"""
    lsphiax3d: int
    """Sets wether the potential on axis is calculated"""
    lsezax3d: int
    """Sets wether the longitudinal electric field on axis is calculated"""
    lsetcurr: int
    """Sets wether the current on axis is calculated"""
    zjig: float
    """Controls 'jiggling' of initial positions in z, for grid loading"""
    cigarld: int
    """specifies whether or not to do a cigar load (finite beam)"""
    cylinder: int
    """specifies whether or not to load a cylinder"""
    hollow: int
    """specifies type of hollow beam(0:none, 1:linear in r^2, 2:n(r)~(h+(1-h)r^2))"""
    hollow_h: float
    """Hollowness factor used for hollow=2, Note: cannot be 1."""
    nxstripe: int
    """Number of x stripes on which particles are loaded, for grid loading"""
    nystripe: int
    """Number of y stripes on which particles are loaded, for grid loading"""
    nzstripe: int
    """Number of z stripes on which particles are loaded, for grid loading"""
    nfibgrps: int
    """Number used fibonacci groups"""
    fibg1: int
    """Number used for fibonacci loading (See S.K. Zaremba ref. in setptcls)"""
    fibg2: int
    """Number used for fibonacci loading (See S.K. Zaremba ref. in setptcls)"""
    fibg3: int
    """Number used for fibonacci loading (See S.K. Zaremba ref. in setptcls)"""
    fibg4: int
    """Number used for fibonacci loading (See S.K. Zaremba ref. in setptcls)"""
    dig1: int
    """first base used for digit reversed loading"""
    dig2: int
    """second base used for digit reversed loading"""
    dig3: int
    """third base used for digit reversed loading"""
    dig4: int
    """fourth base used for digit reversed loading"""
    dig5: int
    """fifth base used for digit reversed loading"""
    dig6: int
    """sixth base used for digit reversed loading"""
    dig7: int
    """seventh base used for digit reversed loading"""
    dig8: int
    """eigth base used for digit reversed loading"""
    dig9: int
    """ninth base used for digit reversed loading"""
    dig10: int
    """tenth base used for digit reversed loading"""
    nrdist: int
    """number of data points for arbitrary particle distribution in r"""
    nvrdist: int
    """number of data points for arbitrary particle velocity distribution in r"""
    nzdist: int
    """number of data points for arbitrary particle distribution in z"""
    lnormalize_zdist: int
    """
    When true, zdist will be normalized so that the total number of particles
    and total charge are unchanged. When false, zdist will be used as is, as
    a direct scaling factor on the line-charge - where zdist is one, the
    specified line-charge will be loaded. This case has the nice property
    that if zdist is changed in one place, the number of particles loaded
    elsewhere will not be affected.
    """
    nenvofz: int
    """Number of data points for the axially varying envelope"""
    nvbeamofz: int
    """Number of data points for the axially varying axial velocity"""
    nvthzofz: int
    """Number of data points for the axially varying axial velocity spread"""
    nemitofz: int
    """
    Number of data points for axially varying transverse emittances
    emitxofz and emityofz.
    """
    xmmin: float
    """Lower limit of mesh"""
    xmmax: float
    """Upper limit of mesh"""
    ymmin: float
    """Lower limit of mesh"""
    ymmax: float
    """Upper limit of mesh"""
    zmmin: float
    """Lower limit of mesh"""
    zmmax: float
    """Upper limit of mesh"""
    nx: int
    """Mesh points are 0,...,nx"""
    ny: int
    """Mesh points are 0,...,ny"""
    nz: int
    """Full size of nz"""
    nxlocal: int
    """Mesh points are 0,...,nxlocal"""
    nylocal: int
    """Mesh points are 0,...,nylocal"""
    nzlocal: int
    """Mesh points are 0,...,nzlocal"""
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
    xmminglobal: float
    """Global value of xmmin"""
    xmmaxglobal: float
    """Global value of xmmax"""
    ymminglobal: float
    """Global value of ymmin"""
    ymmaxglobal: float
    """Global value of ymmax"""
    zmminglobal: float
    """Global value of zmmin"""
    zmmaxglobal: float
    """Global value of zmmax"""
    nxguardphi: int
    """Number of guard cells in x for phi arrays"""
    nyguardphi: int
    """Number of guard cells in y for phi arrays"""
    nzguardphi: int
    """Number of guard cells in z for phi arrays"""
    nxguardrho: int
    """Number of guard cells in x for rho arrays"""
    nyguardrho: int
    """Number of guard cells in y for rho arrays"""
    nzguardrho: int
    """Number of guard cells in z for rho arrays"""
    nxguarde: int
    """Number of guard cells in x for e arrays"""
    nyguarde: int
    """Number of guard cells in y for e arrays"""
    nzguarde: int
    """Number of guard cells in z for e arrays"""
    bound0: int
    """
    Type of boundary condition at plane z=0
    0 is constant potential, 1 is zero normal derivative,
    and 2 is periodic
    """
    boundnz: int
    """
    Type of boundary condition at plane z=nz
    0 is constant potential, 1 is zero normal derivative,
    and 2 is periodic
    """
    boundxy: int
    """
    Type of boundary condition at sides
    0 is constant potential, 1 is zero normal derivative,
    and 2 is periodic
    """
    lzerophiedge: int
    """
    When true and when gridmode == 0, the edge of
    the phi array is zeroed out. This clears phi at any
    conductor points on the edge of the mesh.
    """
    eomdamp: float
    """EOM Damping param and switch"""
    itdamp: int
    """Timestep when damping starts"""
    exeomoldpid: int
    """Electric field pid index at particle one step back"""
    eyeomoldpid: int
    """Electric field pid index at particle one step back"""
    ezeomoldpid: int
    """Electric field pid index at particle one step back"""
    exeomlagpid: int
    """Electric field pid index, lag-averaged for damping"""
    eyeomlagpid: int
    """Electric field pid index, lag-averaged for damping"""
    ezeomlagpid: int
    """Electric field pid index, lag-averaged for damping"""
    bndferr: float
    """Error after bent-self-field solve"""
    bndfit: int
    """Iters used, bent-self-field solve"""
    nmxy: int
    """larger of nx, ny"""
    nmxyz: int
    """largest of nx, ny, nz"""
    nxp: int
    """Number of grid cells in x axis for phip and rhop"""
    nyp: int
    """Number of grid cells in y axis for phip and rhop"""
    nzp: int
    """Number of grid cells in z axis for phip and rhop"""
    nxpextra: int
    """Extra number of grid cells in x axis for phip and rhop"""
    nypextra: int
    """Extra number of grid cells in y axis for phip and rhop"""
    nzpextra: int
    """Extra number of grid cells in z axis for phip and rhop"""
    xmminp: float
    """Lower limit of x for grid for particles"""
    xmmaxp: float
    """Upper limit of x for grid for particles"""
    ymminp: float
    """Lower limit of y for grid for particles"""
    ymmaxp: float
    """Upper limit of y for grid for particles"""
    zmminp: float
    """Lower limit of z for grid for particles"""
    zmmaxp: float
    """Upper limit of z for grid for particles"""
    nrhopndtscopies3d: int
    """Copy of nrhopndtscopies from top"""
    nsndts3d: int
    """Copy of nsndts from top"""
    nsndtsphi3d: int
    """Copy of nsndtsphi from top"""
    lrhofinalized: int
    """
    Flags whether the boundary conditions and other processing
    of rho has been done, so that its ready to be used in a
    field solve. Anytime rhop is changed, this flag is set
    to false. Just before a field solve, the flag is checked,
    and if needed, the appropriate operations done.
    """
    nsselfb3d: int
    """Copy of nsselfb from top"""
    nxc: int
    """Number of grid cells in x axis for isnearbycond"""
    nyc: int
    """Number of grid cells in y axis for isnearbycond"""
    nzc: int
    """Number of grid cells in z axis for isnearbycond"""
    jmin: int
    """
    index start of current particle chunk in top.pgroup
    (PYTHON indexed: based 0)
    """
    jmax: int
    """
    index end of current particle chunk in top.pgroup
    (PYTHON indexed: based 0)
    """
    jsfsapi: int
    js1fsapi: int
    js2fsapi: int
    ndtsfsapi: int
    npfsapi: int
    ipminfsapi: int
    lzerorhofsapi: int
    lfinalizerhofsapi: int
    pgroupfsapi: _Forthon_ParticleGroup
    api_xlf2: int
    nberegions: int
    """Number of regions where Boltzmann-Electrons are"""
    lnormtoavboltzfac: int
    """
    If true, divide Boltzmann factor by its z average.
    Use in conjunction with luseparticledensity = 2
    """
    luselinboltz: int
    """
    If 1, use linearized Boltzmann response
    to get Boltzmann electron response whose z-av
    value = z-av value of ion density (quasineutral)
    """
    useriondensitygrid3d: _Forthon_Grid3dtype
    """
    Allows a spatially varying iondensity,
    or is used when luseparticleldensity is
    true
    """
    electrontemperaturegrid3d: _Forthon_Grid3dtype
    """
    Allows a spatially varying electron
    temperature
    """
    iondensitygrid2d: _Forthon_Grid2dtype
    """
    Allows a spatially varying iondensity,
    or is used when luseparticleldensity is
    true
    """
    electrontemperaturegrid2d: _Forthon_Grid2dtype
    """Electron temperature on code's 2D grid"""
    dx: float
    """mesh spacing in x"""
    dy: float
    """mesh spacing in y"""
    dz: float
    """mesh spacing in z"""
    nxyz: int
    """size of a field array, (nx+1)*(ny+1)*(nz+1)"""
    ix_axis: int
    """x location of axis in mesh"""
    iy_axis: int
    """y location of axis in mesh"""
    iz_axis: int
    """z location of axis in mesh"""
    ixlocal_axis: int
    """x location of axis in mesh relative to local coordinates"""
    iylocal_axis: int
    """y location of axis in mesh relative to local coordinates"""
    izlocal_axis: int
    """z location of axis in mesh relative to local coordinates"""
    inj_ninj: int
    """
    Auto set to either 1 or ninject. Set to 1
    when no emitting source are within two grid
    cells of each other.
    """
    inj_ns: int
    """
    Auto set to either 1 or ns. Set to 1
    when only one species is being injected from
    each source.
    """
    inj_ij: int
    """
    Currently active injection source Useful for
    generateuserparticlesforinjection.
    """
    inj_js: int
    """
    Current speices being injected. Useful for
    generateuserparticlesforinjection.
    """
    inj_nx: int
    """size injection arrays in x"""
    inj_ny: int
    """size injection arrays in y"""
    inj_nz: int
    """size injection arrays in z"""
    inj_dx: float
    """mesh spacing in x for injection"""
    inj_dy: float
    """mesh spacing in y for injection"""
    inj_dz: float
    """mesh spacing in z for injection"""
    inj_dz0: float
    """mesh spacing in z for injection"""
    inj_xwide: int
    """number of cells in x for each emitting pad"""
    inj_ywide: int
    """number of cells in y for each emitting pad"""
    inj_addfdz: float
    """
    fraction of dz to add to z position at
    injection
    """
    l_inj_rz: int
    """
    if true, make RZ injection with
    variable weights and axisymmetric
    injection grid
    """
    l_inj_rz_grid: int
    """
    if true, axisymmetric injection grid
    is used
    """
    l_inj_regular: int
    """
    if true, inject one particle at each
    grid node and adjust weight accordingly
    """
    l_inj_delay_temp: int
    """
    if true, add temperature only after
    particles at distance inj_dtemp from
    emitter
    """
    l_inj_addtempz_abs: int
    """
    if true, longitudinal thermal velocity
    is positive
    """
    l_inj_zero_theta: int
    """
    When true, and l_inj_rz or
    l_inj_rz_grid is true, then particles
    are only created with the transverse
    angle theta=0.
    """
    l_inj_rec_inittime: int
    """
    if true, time of creation is recorded
    in pid
    """
    l_inj_rec_initradius: int
    """
    if true, radius of creation is
    recorded in pid
    """
    l_inj_exact: int
    """
    if true, position and angle of
    injected particle computed
    analytically rather than interpolated
    """
    l_inj_area: int
    """
    if false, when l_inj_rz=true, adjust
    inj_dx so that inj_area is not used
    (no effect if l_inj_rz=false)
    """
    l_inj_no_rho_on_emit: int
    """If true, no rho deposited on emitter"""
    l_inj_use_rho_with_mr: int
    """
    When true, use the deposited rho
    in the mr calculation of phi
    in the emitting region.
    """
    l_inj_user_particles: int
    """
    When true, user specified particles
    will be injected using arrays from
    Setpwork3d. Only works with
    inject=1.
    """
    l_inj_user_particles_z: int
    """
    When true, the user also provides
    the z-position of specified injected
    particles. They are set
    automatically otherwise
    from zinject and rinject (default).
    """
    l_inj_user_particles_v: int
    """
    When true, the user also provides
    the velocity of specified injected
    particles. They are set
    automatically otherwise (default).
    """
    l_inj_user_particles_dt: int
    """
    When true, the user also provides
    the fractional time steps
    of specified injected particles.
    They are set automatically
    otherwise (default).
    """
    l_inj_zmminmmaxglobal: int
    """
    When true, sets inj_zmmin/max to
    global values in parallel
    """
    npgrp: int
    npidgrp: int
    nmom: int
    """number of terms in multipole expansion"""
    nzmom: int
    """
    Number of z grid points in the
    multipolar decomposition, should be the
    same as w3d.nz
    """
    napertures: int
    """Number of special apertures"""
    aper_zmax: int
    """Maximum z length of the apertures"""
    dksmall: float
    """small parameter for safe divides"""
    igradb: int
    """
    parameter to select method of calculating grad B
    1 for lookup table, 2 for assumed quadrupole
    3 for lookup in z, quad in x,y
    """
    impinterp: int
    """
    set to 1 for implicit version of interpolated
    mover
    """
    alphcoef: float
    """
    coefficient multiplying (omegac dt)**2
    in setting alpha
    """
    ipalpha: int
    """
    power of sqrt(1+omegadt) in setting alpha.
    allowed values for now are 1 or 2.
    If any other value, then uses the arbitrary
    (real) power palpha in a slower calculation
    Note, only absolute value matters for alpha.
    Sign of ipalpha determines whether omegadt
    is multiplied by 2 (2x as long dt) for
    ipredcor = 0. (Done for ipalpha>0, not
    for ipalpha < 0.)
    """
    palpha: float
    """
    power of (1+omegadt) in setting alpha
    used only if ipalpha != 1 or 2.
    """
    npredcorv: int
    """
    number of times to do predictor-corrector
    update of effective velocities
    """
    npcmax: int
    """
    maximum number of corrector steps for
    global predictor-corrector. If it is negative,
    do old-style prediction from step 0 to 1; number
    of iterations is then -npcmax - 1.
    """
    ipcmax: int
    """
    max number of predictor-corrector iterations
    used (0 if no interpolated species, npcmax if
    there IS an interpolated species and npcmax>0).
    Calculated by code.
    """
    ipredcor: int
    """flag to designate predictor/corrector for step3d"""
    icalceps: int
    """
    flag to calculate polarization
    correction to Poisson solver if interpolating
    """
    iusing2deps: int
    """flag set by code if 2D polarization is calcluated"""
    polfac: float
    """multiplier on polarization term"""
    lnonlinpol: int
    """
    if 1, use nonlinear polarization; if 0, linear with a constant
    value for omega_p^2/omega_c^2 given by omegpsqomegcsq
    """
    igetextdrift: int
    """
    flag to invoke a python method 'getextradrift'
    added directly to veff's after getveff.
    """
    epsilon2d: _Forthon_Grid2dtype
    """Allows a spatially varying dielectric constant"""
    epszfac2d: _Forthon_Grid2dtype
    """spatially varying epsilon_z/epsilon_x"""
    npint: int
    """dimension for interpolation arrays"""
    AMRlevels: int
    """
    number of mesh refinement levels
    (0 = no mesh refinement)
    """
    AMRrefinement: int
    """refinement ratio between levels"""
    AMRtransit: int
    """
    number of transition cells around
    each patch, in units of parent cells.
    """
    AMRgenerate_periodicity: int
    """
    periodicity at which to generate new
    set of AMR blocks, in units of time
    steps.
    """
    AMRmaxlevel_density: int
    """
    maximum level for automatic
    refinement based in charge density
    """
    AMRmaxlevel_gradient: int
    """
    maximum level for automatic
    refinement based in charge density
    gradient
    """
    AMRthreshold_gradient: float
    """
    threshold above which to refine for
    automatic refinement based on
    gradient
    """
    AMRmaxsize_isolated_blocks: int
    """
    maximum size of isolated blocks.
    Blocks which contain
    AMRmaxsize_isolated_blocks^dim
    (where dim=2 in 2D and dim=3 in 3D)
    cells or less are removed. The goal
    is to prevent the creation of
    refinement blocks due to statistical
    noise.
    THIS IS EXPERIMENTAL: this might be
    partially implemented or not
    implemented at all. There is no
    guaranty at this stage that this
    would effectively remove all
    isolated blocks nor that it would
    not remove isolated blocks which are
    not due to statistical noise.
    """
    AMRuse_inactive_regions: int
    """
    When true, the fields in inactive
    regions of refined patches will be
    used. An inactive region is a region
    that was not flagged to be refined,
    but is refined because of its
    proximity to other refined areas,
    for example between two patches
    that are coalesced. Normally, the
    fields in these regions are not
    used.
    """
    r_b: float
    """Code set: CFE rms equivalent beam radius"""
    emit_b: float
    """Code set: CFE rms equivalent beam emittance"""
    q_perv: float
    """Code set: CFE rms equivalent beam perveance"""
    k_beta0: float
    """Code set: CFE rms equivalent beam foc. wavenumber"""
    k1re: float
    """Code set: CFE WB distribution k_1*r_e"""
    f_2: float
    """Code set: CFE WB distribution norm f_2"""
    r_e: float
    """Code set: CFE WB distribution edge radius"""
    delta: float
    """Code set: CFE TE distribution delta parameter"""
    logdeltarad: float
    """
    Bracket radius in log(delta) for delta sol
    in TE root find: default: logdeltarad = 3.0
    """
    logdeltatol: float
    """
    Tolerance to calculate log(delta) for delta sol
    in TE root find: default: logdeltarad = 1.e-4
    """
    glambdad: float
    """Code set: CFE TE distribution gamma*lambda_Debye"""
    tscaled: float
    """Code set: CFE TE distribution scaled temperature"""
    den0: float
    """Code set: CFE TE distribuiton on-axis density"""
    hl_rmax: float
    """
    maximum radius of continuous focusing (CF) equivalent
    Hamiltonian equilibrium density and angle spreads
    """
    hl_nrdist: int
    """
    number of radial data points of CF Hamiltonian eq
    ranging from [0:hl_nrdist] -> [0,hl_rmax].
    """
    te_rhomax: float
    """Code set: max value of norm radius rho to use for TE"""
    te_rhotrans: float
    """Code set: transition value of rho in norm density calc"""
    te_denptrans: float
    """Value of d den/d rho at transition in TE density calc"""
    te_rhodenint: float
    """Code set: integral of rho*den(rho) on rho grid"""
    te_nrho: int
    """number of radial grid points in rho to use for TE"""
    te_exp_nterm: int
    """
    max number of terms to use in series expansion for
    TE density. Should set this to at least 100.
    """
    lw3dtimesubs: int
    timew3dinit: float
    timew3dvers: float
    timew3dgen: float
    timew3dexe: float
    timew3dfin: float
    timestep3d: float
    timeexteb3d: float
    timeothere3d: float
    timegetese3d: float
    timerhodia: float
    timegtlchg: float
    timesrhoax: float
    timegetese: float
    timesphiax: float
    timesezax: float
    timegtlchg3d: float
    timegtlchg3dfromrho: float
    timegtlchgrzfromrho: float
    timegetese3dfromrhophi: float
    timegeteserzfromrhophi: float
    timeseteears: float
    timepositionadvance3d: float
    timepadvnc3d: float
    timegetextpart: float
    timeperphi3d: float
    timeperb3d: float
    timeapplyrhoboundaryconditions: float
    timeepush: float
    timeepush3d: float
    timeepusht3d: float
    timebpush: float
    timebpush3d: float
    timebpusht3d: float
    timexpush3d: float
    timexpusht3d: float
    timeebcancelpush3d: float
    timecheck_cc3d: float
    timesete3d_relativity: float
    timeedamp: float
    timegetbend: float
    timebendez3d: float
    timesete3d: float
    timesete2d: float
    timegetselfe3d: float
    timestptcl3d: float
    timesetrho3d: float
    timeloadrho3d: float
    timefinalizerho: float
    timesetrhoandphiforfieldsolve: float
    timesetrhoforfieldsolve3d: float
    timefetche3d: float
    timefetche3dfrompositions: float
    timefetchb3d: float
    timeparticlegridboundaries3d: float
    timeparticleboundaries3d: float
    timeparticleboundariesxy: float
    timestckxy3d: float
    timesetrstar: float
    timefetchphi: float
    timeinject3d: float
    timeinjctint: float
    timefill_inj: float
    timeinj_transform: float
    timegetinj_phi: float
    timegettinj_phi: float
    timegetinj_phi_mr: float
    timeinj_sete: float
    timeinj_sete3d: float
    timeinj_sete_3darray: float
    timetinj_sete3d: float
    timeinj_addtemp3d: float
    timeinj_setrho3d: float
    timeinj_setrhomr: float
    timesete3d_aperture: float
    timeset_aperture_e: float
    timegetphipforparticles: float
    timegetphiforfields: float
    timefieldsol3d: float
    timevp3d: float
    timesortpart_byindex: float
    timesortpart_byindexgetisort: float
    timegetichild: float
    timegetichildpositiveonly: float
    timeaddrhotoowner: float
    timegetrhofromowner: float
    timegetabsgrad: float
    timeaddsortedefield: float
    timeaddsortedpotential: float
    timeinit_w3d_parallel: float
    timesw_globalsum: float
    timesumsourcepondomainboundaries: float
    timeapplyrhoboundaryconditions3d: float
    timesetsourceforfieldsolve3d_parallel: float
    timemakesourceperiodic_parallel_work: float
    timeperpot3d_parallel: float
    timegetphipforparticles3d_parallel: float
    timegetphiforparticles3d: float
    timegetphiforfields3d: float
    timegetsourcetransfermessagedata: float
    timetransfersourceptosource3d: float
    timetransferarray1toarray23d: float
    timemugrdbpush: float
    timexpush3dintrp: float
    timegetvperpparsq: float
    timegetveff: float
    timegetvdrift: float
    timesetfields: float
    timegetgradbsq: float
    timegetalphas: float
    timegeteb: float
    timefetche3d1: float
    timeoldsetup: float
    timeswapxarrays: float
    timestoreoldu: float
    timeswapxarr2: float
    timeset_polarization: float
    timesetTotalE: float
    @property
    def icrhoxy(self) -> NDArray[int64]: ...
    @icrhoxy.setter
    def icrhoxy(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """rho contours zwindows"""
        ...
    @property
    def icrhozx(self) -> NDArray[int64]: ...
    @icrhozx.setter
    def icrhozx(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """rho contours ywindows"""
        ...
    @property
    def icrhozy(self) -> NDArray[int64]: ...
    @icrhozy.setter
    def icrhozy(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """rho contours xwindows"""
        ...
    @property
    def icphixy(self) -> NDArray[int64]: ...
    @icphixy.setter
    def icphixy(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """phi contours zwindows"""
        ...
    @property
    def icphizx(self) -> NDArray[int64]: ...
    @icphizx.setter
    def icphizx(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """phi contours ywindows"""
        ...
    @property
    def icphizy(self) -> NDArray[int64]: ...
    @icphizy.setter
    def icphizy(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """phi contours xwindows"""
        ...
    @property
    def filt(self) -> NDArray[float64]: ...
    @filt.setter
    def filt(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Filtering coeffs for fieldsolve"""
        ...
    @property
    def pipeshpe(self) -> NDArray[bytes_]: ...
    @pipeshpe.setter
    def pipeshpe(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """
        Shape of pipe for Kz capacity matrix (default circle; 'quad' hyperbola)
        Shape of pipe for 3D capacity matrix (default circle; 'hyp' hyperbola)
        """
        ...
    @property
    def distrbtn(self) -> NDArray[bytes_]: ...
    @distrbtn.setter
    def distrbtn(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """
        transvese particle distribution:
        'none' = no distribution (user must define in interpreter)
        'semigaus' or 'SG' or 'SemiGaussian' = semi-Gaussian
        'K-V' or 'KV' = Kapchinskij-Vladimirskij
        'KV0' = alternative Kapchinskij-Vladimirskij
        Based on transformations of Hamiltonian defined equilibria in continuous
        applied focusing channels (not presently implemented, future addition):
        'WB' or 'Waterbag' = water-bag
        'PA' or 'Parabolic' = parabolic
        'TE' or 'ThermalEquilibrium' = thermal equilibrium
        Based on zero-space-charge Courant-Snyder invariants of lattices with
        axially varying linear applied focusing:
        'WB0' or 'Waterbag0' = water-bag
        'PA0' or 'Parabolic0' = parabolic
        'GA0' or 'Gaussian0' = Gaussian
        'preload' = User preloaded distribution - in this case, the species
        quantities are calculated from base quantities
        """
        ...
    @property
    def distr_l(self) -> NDArray[bytes_]: ...
    @distr_l.setter
    def distr_l(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """
        longitudinal velocity distribution for cigar load: either 'neuffer'
        for hard edged distribution (Vlasov equilibrium), or 'gaussian' for
        gaussian distribution with same rms variation in z.
        """
        ...
    @property
    def distr_t(self) -> NDArray[bytes_]: ...
    @distr_t.setter
    def distr_t(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """
        transverse velocity distribution: either 'uniform'
        for uniform distribution, or 'gaussian' for gaussian distribution.
        """
        ...
    @property
    def xrandom(self) -> NDArray[bytes_]: ...
    @xrandom.setter
    def xrandom(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """random numbers used for x,y, and z. 'pseudo','fibonacc','digitrev','grid'"""
        ...
    @property
    def vtrandom(self) -> NDArray[bytes_]: ...
    @vtrandom.setter
    def vtrandom(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """random numbers used for vx and vy. 'pseudo' or 'digitrev'"""
        ...
    @property
    def vzrandom(self) -> NDArray[bytes_]: ...
    @vzrandom.setter
    def vzrandom(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """random numbers used for vz. 'pseudo' or 'digitrev'"""
        ...
    @property
    def ldprfile(self) -> NDArray[bytes_]: ...
    @ldprfile.setter
    def ldprfile(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """load profile 'polar', 'streamls' or 'stripes'"""
        ...
    @property
    def rdist(self) -> NDArray[float64]: ...
    @rdist.setter
    def rdist(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User specified arbitrary particle distribution in r
        Data is assumed to be uniformly spaced in a normalized range from 0 to 1
        with 0 being at rmin and 1 being at rmax.
        """
        ...
    @property
    def nrmrdist(self) -> NDArray[float64]: ...
    @nrmrdist.setter
    def nrmrdist(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Normalized rdist. sum(nrmrdist)=1. Calculated automatically."""
        ...
    @property
    def intrdist(self) -> NDArray[float64]: ...
    @intrdist.setter
    def intrdist(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Integral of rdist. Calculated automatically."""
        ...
    @property
    def vthrofr(self) -> NDArray[float64]: ...
    @vthrofr.setter
    def vthrofr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """User specified radial thermal velocity as a function of radius."""
        ...
    @property
    def vrbarofr(self) -> NDArray[float64]: ...
    @vrbarofr.setter
    def vrbarofr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """User specified average radial velocity as a function of radius."""
        ...
    @property
    def zdist(self) -> NDArray[float64]: ...
    @zdist.setter
    def zdist(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User specified arbitrary particle distribution in z
        Data is assumed to be uniformly spaced in a normalized range from 0 to 1
        with 0 being at zimin and 1 being at zimax.
        """
        ...
    @property
    def nrmzdist(self) -> NDArray[float64]: ...
    @nrmzdist.setter
    def nrmzdist(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Normalized zdist. sum(nrmzdist)=1. Calculated automatically."""
        ...
    @property
    def intzdist(self) -> NDArray[float64]: ...
    @intzdist.setter
    def intzdist(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Integral of zdist. Calculated automatically."""
        ...
    @property
    def aofz(self) -> NDArray[float64]: ...
    @aofz.setter
    def aofz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User specified axially varying X envelope.
        Data is assumed to be uniformly spaced from zimin to zimax.
        Data is assumed to have units of meters.
        """
        ...
    @property
    def bofz(self) -> NDArray[float64]: ...
    @bofz.setter
    def bofz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User specified axially varying Y envelope.
        Data is assumed to be uniformly spaced from zimin to zimax.
        Data is assumed to have units of meters.
        """
        ...
    @property
    def apofz(self) -> NDArray[float64]: ...
    @apofz.setter
    def apofz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User specified axially varying X' envelope.
        Data is assumed to be uniformly spaced from zimin to zimax.
        Data is assumed to have units of radians.
        """
        ...
    @property
    def bpofz(self) -> NDArray[float64]: ...
    @bpofz.setter
    def bpofz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User specified axially varying Y' envelope.
        Data is assumed to be uniformly spaced from zimin to zimax.
        Data is assumed to have units of radians.
        """
        ...
    @property
    def xofz(self) -> NDArray[float64]: ...
    @xofz.setter
    def xofz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User specified axially varying X centroid
        Data is assumed to be uniformly spaced from zimin to zimax.
        Data is assumed to have units of meters.
        """
        ...
    @property
    def yofz(self) -> NDArray[float64]: ...
    @yofz.setter
    def yofz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User specified axially varying Y centroid
        Data is assumed to be uniformly spaced from zimin to zimax.
        Data is assumed to have units of meters.
        """
        ...
    @property
    def xpofz(self) -> NDArray[float64]: ...
    @xpofz.setter
    def xpofz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User specified axially varying X' centroid
        Data is assumed to be uniformly spaced from zimin to zimax.
        Data is assumed to have units of radians.
        """
        ...
    @property
    def ypofz(self) -> NDArray[float64]: ...
    @ypofz.setter
    def ypofz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User specified axially varying Y' centroid
        Data is assumed to be uniformly spaced from zimin to zimax.
        Data is assumed to have units of radians.
        """
        ...
    @property
    def vbeamofz(self) -> NDArray[float64]: ...
    @vbeamofz.setter
    def vbeamofz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User specified axially varying axial velocity
        Data is assumed to be uniformly spaced in a normalized range from 0 to 1
        with 0 being at zimin and 1 being at zimax.
        """
        ...
    @property
    def vthzofz(self) -> NDArray[float64]: ...
    @vthzofz.setter
    def vthzofz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User specified axially varying axial velocity spread.
        Data is assumed to be uniformly spaced from zimin to zimax.
        Data is assumed to have units of meter/second.
        """
        ...
    @property
    def emitxofz(self) -> NDArray[float64]: ...
    @emitxofz.setter
    def emitxofz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User specified axially varying transverse x-emittances
        Data is assumed to be uniformly spaced in a normalized range from 0 to 1
        with 0 being at zimin and 1 being at zimax.
        """
        ...
    @property
    def emityofz(self) -> NDArray[float64]: ...
    @emityofz.setter
    def emityofz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        User specified axially varying transverse y-emittances
        with same mesh as emitxofz.
        """
        ...
    @property
    def bounds(self) -> NDArray[int64]: ...
    @bounds.setter
    def bounds(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        Type of boundaries at edge of mesh, in order of
        lower, upper for x, y, z.
        """
        ...
    @property
    def xmesh(self) -> NDArray[float64]: ...
    @xmesh.setter
    def xmesh(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X coordinates of mesh points"""
        ...
    @property
    def ymesh(self) -> NDArray[float64]: ...
    @ymesh.setter
    def ymesh(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y coordinates of mesh points"""
        ...
    @property
    def zmesh(self) -> NDArray[float64]: ...
    @zmesh.setter
    def zmesh(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z coordinates of global mesh points"""
        ...
    @property
    def xmeshlocal(self) -> NDArray[float64]: ...
    @xmeshlocal.setter
    def xmeshlocal(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """x coordinates of local mesh points"""
        ...
    @property
    def ymeshlocal(self) -> NDArray[float64]: ...
    @ymeshlocal.setter
    def ymeshlocal(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """y coordinates of local mesh points"""
        ...
    @property
    def zmeshlocal(self) -> NDArray[float64]: ...
    @zmeshlocal.setter
    def zmeshlocal(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z coordinates of local mesh points"""
        ...
    @property
    def phi(self) -> NDArray[float64]: ...
    @phi.setter
    def phi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Electrostatic potential"""
        ...
    @property
    def rho(self) -> NDArray[float64]: ...
    @rho.setter
    def rho(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Charge density"""
        ...
    @property
    def selfe(self) -> NDArray[float64]: ...
    @selfe.setter
    def selfe(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Self E field
        calculated from phi via finite difference.
        Only used when top.efetch = 3
        """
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
        """Radius of curv of refrnce orbit"""
        ...
    @property
    def phiprv(self) -> NDArray[float64]: ...
    @phiprv.setter
    def phiprv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Prev phi at y_mid, for error test"""
        ...
    @property
    def phisav(self) -> NDArray[float64]: ...
    @phisav.setter
    def phisav(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Phi at current y slice (scratch)"""
        ...
    @property
    def scrtch(self) -> NDArray[float64]: ...
    @scrtch.setter
    def scrtch(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Scratch for fieldsolve, plots"""
        ...
    @property
    def xywork3d(self) -> NDArray[float64]: ...
    @xywork3d.setter
    def xywork3d(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Work space for transverse FFTs"""
        ...
    @property
    def zwork(self) -> NDArray[float64]: ...
    @zwork.setter
    def zwork(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Work space used to optimize vsftz"""
        ...
    @property
    def phip(self) -> NDArray[float64]: ...
    @phip.setter
    def phip(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Potential used by the particles to calculate
        the field from the solution of Poisson's equation.
        This will be pointed to each of the different ndts
        groups as needed.
        """
        ...
    @property
    def rhop(self) -> NDArray[float64]: ...
    @rhop.setter
    def rhop(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Charge density from the particles.
        This will be pointed to each of the different ndts
        groups as needed.
        """
        ...
    @property
    def selfep(self) -> NDArray[float64]: ...
    @selfep.setter
    def selfep(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Self E field for the particles,
        calculated from phi via finite difference.
        Only used when top.efetch = 3
        """
        ...
    @property
    def rhopndts(self) -> NDArray[float64]: ...
    @rhopndts.setter
    def rhopndts(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Charge density from the particles
        for groups with different time step sizes.
        This includes the time averaged charge density from
        faster particles and the old rho from the slower particles.
        """
        ...
    @property
    def phipndts(self) -> NDArray[float64]: ...
    @phipndts.setter
    def phipndts(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Potential from the particles
        for groups with different time step sizes.
        This includes the effect of time averaged charge density
        from faster particles and the old rho from the slower
        particles. With only sampling, the same phip is used
        for all groups, i.e. nsndtsphi==1.
        """
        ...
    @property
    def rhopselfb(self) -> NDArray[float64]: ...
    @rhopselfb.setter
    def rhopselfb(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Charge density from the particles
        for groups which require correction for their self B.
        This includes the time averaged charge density from
        faster particles and the old rho from the slower particles.
        """
        ...
    @property
    def phipselfb(self) -> NDArray[float64]: ...
    @phipselfb.setter
    def phipselfb(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Temporary copy of the potential from the particles
        for groups which require correction for their self B.
        This includes the effect of time averaged charge density
        from faster particles and the old rho from the slower
        particles.
        """
        ...
    @property
    def isnearbycond(self) -> NDArray[int64]: ...
    @isnearbycond.setter
    def isnearbycond(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def exfsapi(self) -> NDArray[float64]: ...
    @exfsapi.setter
    def exfsapi(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def eyfsapi(self) -> NDArray[float64]: ...
    @eyfsapi.setter
    def eyfsapi(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ezfsapi(self) -> NDArray[float64]: ...
    @ezfsapi.setter
    def ezfsapi(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bxfsapi(self) -> NDArray[float64]: ...
    @bxfsapi.setter
    def bxfsapi(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def byfsapi(self) -> NDArray[float64]: ...
    @byfsapi.setter
    def byfsapi(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bzfsapi(self) -> NDArray[float64]: ...
    @bzfsapi.setter
    def bzfsapi(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def xfsapi(self) -> NDArray[float64]: ...
    @xfsapi.setter
    def xfsapi(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def yfsapi(self) -> NDArray[float64]: ...
    @yfsapi.setter
    def yfsapi(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def zfsapi(self) -> NDArray[float64]: ...
    @zfsapi.setter
    def zfsapi(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def phifsapi(self) -> NDArray[float64]: ...
    @phifsapi.setter
    def phifsapi(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def afsapi(self) -> NDArray[float64]: ...
    @afsapi.setter
    def afsapi(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def iondensity(self) -> NDArray[float64]: ...
    @iondensity.setter
    def iondensity(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Base ion charge density, multiplier on Boltzmann
        exponential for field solvers including Boltzmann electrons
        """
        ...
    @property
    def electrontemperature(self) -> NDArray[float64]: ...
    @electrontemperature.setter
    def electrontemperature(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Electron temperature in units of eV
        for field solvers including Boltzmann electrons
        """
        ...
    @property
    def plasmapotential(self) -> NDArray[float64]: ...
    @plasmapotential.setter
    def plasmapotential(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Potential of plasma for field solvers including Boltzmann electrons"""
        ...
    @property
    def electrondensitymaxscale(self) -> NDArray[float64]: ...
    @electrondensitymaxscale.setter
    def electrondensitymaxscale(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Limit of electron density relative to iondensity. This should be large
        enough to not affect the solution, but small enough to prevent
        divergences during field solve.
        """
        ...
    @property
    def logelecdenmaxscale(self) -> NDArray[float64]: ...
    @logelecdenmaxscale.setter
    def logelecdenmaxscale(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Log of electrondensitymaxscale,
        calculated by code
        """
        ...
    @property
    def xbemin(self) -> NDArray[float64]: ...
    @xbemin.setter
    def xbemin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Minimum of the extent in x over which Boltzmann electrons are included"""
        ...
    @property
    def xbemax(self) -> NDArray[float64]: ...
    @xbemax.setter
    def xbemax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Maximum of the extent in x over which Boltzmann electrons are included"""
        ...
    @property
    def ybemin(self) -> NDArray[float64]: ...
    @ybemin.setter
    def ybemin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Minimum of the extent in y over which Boltzmann electrons are included"""
        ...
    @property
    def ybemax(self) -> NDArray[float64]: ...
    @ybemax.setter
    def ybemax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Maximum of the extent in y over which Boltzmann electrons are included"""
        ...
    @property
    def zbemin(self) -> NDArray[float64]: ...
    @zbemin.setter
    def zbemin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Minimum of the extent in z over which Boltzmann electrons are included"""
        ...
    @property
    def zbemax(self) -> NDArray[float64]: ...
    @zbemax.setter
    def zbemax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Maximum of the extent in z over which Boltzmann electrons are included"""
        ...
    @property
    def lincludeiondensityinrho(self) -> NDArray[int64]: ...
    @lincludeiondensityinrho.setter
    def lincludeiondensityinrho(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def luseparticledensity(self) -> NDArray[int64]: ...
    @luseparticledensity.setter
    def luseparticledensity(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        When nonzero, use density from the particles
        rather than the specified constant iondensity.
        For 1, uses local density; for 2, uses value
        averaged over z.
        Only applies now to the RZ solver.
        """
        ...
    @property
    def lclampphitophimax(self) -> NDArray[int64]: ...
    @lclampphitophimax.setter
    def lclampphitophimax(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        When true, the potential is clamped to phimax, which is calculated
        assuming that the max electron density is the max of iondensity and
        the density from ion particles. Only applies now to the RZ solver.
        """
        ...
    @property
    def liondensitygrid3d(self) -> NDArray[int64]: ...
    @liondensitygrid3d.setter
    def liondensitygrid3d(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def lelectrontemperaturegrid3d(self) -> NDArray[int64]: ...
    @lelectrontemperaturegrid3d.setter
    def lelectrontemperaturegrid3d(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def liondensitygrid2d(self) -> NDArray[int64]: ...
    @liondensitygrid2d.setter
    def liondensitygrid2d(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def lelectrontemperaturegrid2d(self) -> NDArray[int64]: ...
    @lelectrontemperaturegrid2d.setter
    def lelectrontemperaturegrid2d(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def inj_xmmin(self) -> NDArray[float64]: ...
    @inj_xmmin.setter
    def inj_xmmin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Min x extent of injection mesh"""
        ...
    @property
    def inj_ymmin(self) -> NDArray[float64]: ...
    @inj_ymmin.setter
    def inj_ymmin(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Min y extent of injection mesh"""
        ...
    @property
    def inj_grid(self) -> NDArray[float64]: ...
    @inj_grid.setter
    def inj_grid(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Grid giving axial field grid location of injection sources in the lab frame"""
        ...
    @property
    def inj_angl(self) -> NDArray[float64]: ...
    @inj_angl.setter
    def inj_angl(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Grid giving angle of injection sources for each transverse location"""
        ...
    @property
    def inj_throttle(self) -> NDArray[float64]: ...
    @inj_throttle.setter
    def inj_throttle(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Modifies the rate of particle injection"""
        ...
    @property
    def inj_lambda(self) -> NDArray[float64]: ...
    @inj_lambda.setter
    def inj_lambda(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Spatially varying coefficient for thermionic emission"""
        ...
    @property
    def inj_np(self) -> NDArray[float64]: ...
    @inj_np.setter
    def inj_np(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Grid holding number of particles injected on the current time step."""
        ...
    @property
    def inj_prev(self) -> NDArray[float64]: ...
    @inj_prev.setter
    def inj_prev(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Grid holding number of particles injected on previous time step."""
        ...
    @property
    def inj_npactual(self) -> NDArray[float64]: ...
    @inj_npactual.setter
    def inj_npactual(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Grid holding actual number of particles injected on the current time step."""
        ...
    @property
    def inj_rho(self) -> NDArray[float64]: ...
    @inj_rho.setter
    def inj_rho(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Surface charge density at the emitting surface."""
        ...
    @property
    def inj_phi(self) -> NDArray[float64]: ...
    @inj_phi.setter
    def inj_phi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Electrostatic potential at the emitting surface."""
        ...
    @property
    def inj_ex(self) -> NDArray[float64]: ...
    @inj_ex.setter
    def inj_ex(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def inj_ey(self) -> NDArray[float64]: ...
    @inj_ey.setter
    def inj_ey(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def inj_area(self) -> NDArray[float64]: ...
    @inj_area.setter
    def inj_area(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Inverse of the fraction of the grid cell's area within the emitting surface"""
        ...
    @property
    def inj_q(self) -> NDArray[float64]: ...
    @inj_q.setter
    def inj_q(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Charge in bins in the emitting region."""
        ...
    @property
    def inj_phi_3d(self) -> NDArray[float64]: ...
    @inj_phi_3d.setter
    def inj_phi_3d(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Electrostatic potential in the emitting region."""
        ...
    @property
    def inj_ex_3d(self) -> NDArray[float64]: ...
    @inj_ex_3d.setter
    def inj_ex_3d(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Tangential field in the emitting region."""
        ...
    @property
    def inj_ey_3d(self) -> NDArray[float64]: ...
    @inj_ey_3d.setter
    def inj_ey_3d(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Tangential field in the emitting region."""
        ...
    @property
    def inj_ez_3d(self) -> NDArray[float64]: ...
    @inj_ez_3d.setter
    def inj_ez_3d(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Normal field in the emitting region."""
        ...
    @property
    def indx(self) -> NDArray[int64]: ...
    @indx.setter
    def indx(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def xt(self) -> NDArray[float64]: ...
    @xt.setter
    def xt(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def yt(self) -> NDArray[float64]: ...
    @yt.setter
    def yt(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def zt(self) -> NDArray[float64]: ...
    @zt.setter
    def zt(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def rt(self) -> NDArray[float64]: ...
    @rt.setter
    def rt(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def tt(self) -> NDArray[float64]: ...
    @tt.setter
    def tt(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def uxt(self) -> NDArray[float64]: ...
    @uxt.setter
    def uxt(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def uyt(self) -> NDArray[float64]: ...
    @uyt.setter
    def uyt(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def uzt(self) -> NDArray[float64]: ...
    @uzt.setter
    def uzt(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def perpscal(self) -> NDArray[float64]: ...
    @perpscal.setter
    def perpscal(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def at(self) -> NDArray[float64]: ...
    @at.setter
    def at(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def apt(self) -> NDArray[float64]: ...
    @apt.setter
    def apt(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bt(self) -> NDArray[float64]: ...
    @bt.setter
    def bt(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bpt(self) -> NDArray[float64]: ...
    @bpt.setter
    def bpt(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def xct(self) -> NDArray[float64]: ...
    @xct.setter
    def xct(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def xpct(self) -> NDArray[float64]: ...
    @xpct.setter
    def xpct(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def yct(self) -> NDArray[float64]: ...
    @yct.setter
    def yct(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ypct(self) -> NDArray[float64]: ...
    @ypct.setter
    def ypct(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def pidt(self) -> NDArray[float64]: ...
    @pidt.setter
    def pidt(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def lazi(self) -> NDArray[int64]: ...
    @lazi.setter
    def lazi(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """azimuthal mode numbers of moments"""
        ...
    @property
    def irpow(self) -> NDArray[int64]: ...
    @irpow.setter
    def irpow(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """radial powers of moments"""
        ...
    @property
    def rmomcex(self) -> NDArray[float64]: ...
    @rmomcex.setter
    def rmomcex(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """multipoles, cos(theta) expansion terms"""
        ...
    @property
    def rmomsex(self) -> NDArray[float64]: ...
    @rmomsex.setter
    def rmomsex(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """multipoles, sin(theta) expansion terms"""
        ...
    @property
    def aper_zs(self) -> NDArray[float64]: ...
    @aper_zs.setter
    def aper_zs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z start in lab frame of special apertures."""
        ...
    @property
    def aper_ze(self) -> NDArray[float64]: ...
    @aper_ze.setter
    def aper_ze(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z end in lab frame of special apertures."""
        ...
    @property
    def aper_rad(self) -> NDArray[float64]: ...
    @aper_rad.setter
    def aper_rad(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Radius of special apertures."""
        ...
    @property
    def aper_x(self) -> NDArray[float64]: ...
    @aper_x.setter
    def aper_x(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """X of special apertures center."""
        ...
    @property
    def aper_y(self) -> NDArray[float64]: ...
    @aper_y.setter
    def aper_y(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Y of special apertures center."""
        ...
    @property
    def aper_volt(self) -> NDArray[float64]: ...
    @aper_volt.setter
    def aper_volt(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Voltage on special apertures."""
        ...
    @property
    def aper_ex(self) -> NDArray[float64]: ...
    @aper_ex.setter
    def aper_ex(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Calculated Ex on special apertures."""
        ...
    @property
    def aper_ey(self) -> NDArray[float64]: ...
    @aper_ey.setter
    def aper_ey(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Calculated Ey on special apertures."""
        ...
    @property
    def m_over_q(self) -> NDArray[float64]: ...
    @m_over_q.setter
    def m_over_q(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """mass over charge, calc. by code"""
        ...
    @property
    def qovermsq(self) -> NDArray[float64]: ...
    @qovermsq.setter
    def qovermsq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """(charge/mass)**2, calc. by code"""
        ...
    @property
    def alpha0(self) -> NDArray[float64]: ...
    @alpha0.setter
    def alpha0(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Interpolation parameter if not to be automatically set
        Note alpha0=0 for pure drift kinetics
        """
        ...
    @property
    def acntr(self) -> NDArray[float64]: ...
    @acntr.setter
    def acntr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """centering parameter for predictor-corrector"""
        ...
    @property
    def usealphacalc(self) -> NDArray[float64]: ...
    @usealphacalc.setter
    def usealphacalc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        fraction of calculated interpolation parameter
        to use; will use (1-usealphacalc)*alpha0.
        """
        ...
    @property
    def notusealphcalc(self) -> NDArray[float64]: ...
    @notusealphcalc.setter
    def notusealphcalc(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """alpha0*(1-usealphacalc), calculated by code"""
        ...
    @property
    def interpdk(self) -> NDArray[int64]: ...
    @interpdk.setter
    def interpdk(self, value: _ArrayLikeInt_co) -> None: # type: ignore
        """
        parameter specifies whether and how to do orbit
        interpolation: 0, full orbit. 1, interpolate
        """
        ...
    @property
    def omegpomegcsq(self) -> NDArray[float64]: ...
    @omegpomegcsq.setter
    def omegpomegcsq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """The constant value of omega_p^2/omega_c^2 per species"""
        ...
    @property
    def grdbsq(self) -> NDArray[float64]: ...
    @grdbsq.setter
    def grdbsq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """components of gradbsq (z,x,y)"""
        ...
    @property
    def dbsqdz(self) -> NDArray[float64]: ...
    @dbsqdz.setter
    def dbsqdz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """dB^2/dz"""
        ...
    @property
    def bsqi(self) -> NDArray[float64]: ...
    @bsqi.setter
    def bsqi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """1/B^2"""
        ...
    @property
    def bsq(self) -> NDArray[float64]: ...
    @bsq.setter
    def bsq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """B^2"""
        ...
    @property
    def uparoverB(self) -> NDArray[float64]: ...
    @uparoverB.setter
    def uparoverB(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """v_parallel/B"""
        ...
    @property
    def uparsq(self) -> NDArray[float64]: ...
    @uparsq.setter
    def uparsq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """vparallel^2"""
        ...
    @property
    def uparsq_new(self) -> NDArray[float64]: ...
    @uparsq_new.setter
    def uparsq_new(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        vparallel^2, udated v's
        for implicit, eval at predicted x's
        """
        ...
    @property
    def uperpsq(self) -> NDArray[float64]: ...
    @uperpsq.setter
    def uperpsq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """vperpendicular^2"""
        ...
    @property
    def usq(self) -> NDArray[float64]: ...
    @usq.setter
    def usq(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """v^2"""
        ...
    @property
    def usq_new(self) -> NDArray[float64]: ...
    @usq_new.setter
    def usq_new(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """v^2, updated v's"""
        ...
    @property
    def vbx(self) -> NDArray[float64]: ...
    @vbx.setter
    def vbx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """x magnetic drift velocity"""
        ...
    @property
    def vby(self) -> NDArray[float64]: ...
    @vby.setter
    def vby(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """y magnetic drift velocity"""
        ...
    @property
    def vbz(self) -> NDArray[float64]: ...
    @vbz.setter
    def vbz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """z magnetic drift velocity"""
        ...
    @property
    def vex(self) -> NDArray[float64]: ...
    @vex.setter
    def vex(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """x electric drift velocity"""
        ...
    @property
    def vey(self) -> NDArray[float64]: ...
    @vey.setter
    def vey(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """y electric drift velocity"""
        ...
    @property
    def vez(self) -> NDArray[float64]: ...
    @vez.setter
    def vez(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """z electric drift velocity"""
        ...
    @property
    def vdx(self) -> NDArray[float64]: ...
    @vdx.setter
    def vdx(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """V_dx"""
        ...
    @property
    def vdy(self) -> NDArray[float64]: ...
    @vdy.setter
    def vdy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """V_dy"""
        ...
    @property
    def vdz(self) -> NDArray[float64]: ...
    @vdz.setter
    def vdz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """V_dz"""
        ...
    @property
    def uxeff(self) -> NDArray[float64]: ...
    @uxeff.setter
    def uxeff(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """interpolated ux"""
        ...
    @property
    def uyeff(self) -> NDArray[float64]: ...
    @uyeff.setter
    def uyeff(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """interpolated uy"""
        ...
    @property
    def uzeff(self) -> NDArray[float64]: ...
    @uzeff.setter
    def uzeff(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """interpolated uz"""
        ...
    @property
    def alpha(self) -> NDArray[float64]: ...
    @alpha.setter
    def alpha(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """interepolation parameter"""
        ...
    @property
    def alphabar(self) -> NDArray[float64]: ...
    @alphabar.setter
    def alphabar(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """complement of interp param"""
        ...
    @property
    def AMRcoalescing(self) -> NDArray[float64]: ...
    @AMRcoalescing.setter
    def AMRcoalescing(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        coefficient controlling coalescence
        for each refinement level;
        ranges between 0 and 1;
        1=minimal coalescence;
        0=most aggressive coalescence
        """
        ...
    @property
    def hl_rdist(self) -> NDArray[float64]: ...
    @hl_rdist.setter
    def hl_rdist(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Code set: particle density in r calculated for CF Hamiltonian eq load"""
        ...
    @property
    def hl_nrmrdist(self) -> NDArray[float64]: ...
    @hl_nrmrdist.setter
    def hl_nrmrdist(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Code set: normalized hl_rdist with sum(hl_nrmrdist)=1."""
        ...
    @property
    def hl_intrdist(self) -> NDArray[float64]: ...
    @hl_intrdist.setter
    def hl_intrdist(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Code set: integral of r*rdist from r=0 to r where r is a scaled radius."""
        ...
    @property
    def te_rho(self) -> NDArray[float64]: ...
    @te_rho.setter
    def te_rho(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Code set: normalized radial coordinate grid ranging from 0 to te_rhomax"""
        ...
    @property
    def te_den(self) -> NDArray[float64]: ...
    @te_den.setter
    def te_den(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """
        Code set: TE radial density profile on te_rho grid:
        te_den(1,:) = normalized density
        te_den(2,:) = derivative of normalized density wrt rho
        """
        ...
    @property
    def te_exp_alpha(self) -> NDArray[float64]: ...
    @te_exp_alpha.setter
    def te_exp_alpha(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Code set: Coefficients of series expansion for TE density profile"""
        ...
    @property
    def timerdata(self) -> NDArray[float64]: ...
    @timerdata.setter
    def timerdata(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
