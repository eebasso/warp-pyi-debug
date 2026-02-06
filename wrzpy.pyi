"""
wrzpy module
===
Copyright (c) 1990-1998, The Regents of the University of California.

All rights reserved.  See LEGAL.LLNL for full text and disclaimer.

This is the parameter and variable database for package WRZ of code WARP

RZ - PIC package of rz particle code

Alex Friedman, LLNL, (510)422-0827

David P. Grote, LLNL, (510)423-7194

Debbie Callahan, LLNL, (510)423-5926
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

wrz: _Forthon_wrz
"""PIC package of RZ particle code."""
fcompname: str
realsize: int

def extbrz(*args):
    """
    extbrz(np,rp:real,tp:real,zp:real,uzp:real,gaminv:real,br:real,bt:real,
            bz:real)
    Sets external B field
    """
    ...
def exterz(*args):
    """
    exterz(np,zp:real,uzp:real,zbeam:real,rp:real,ez0:real,er:real,et:real,
            ez:real,dedr:real)
    Sets external E field
    """
    ...
def fixrhorz():
    """'Fixes' charge density by 1-beta^2, curvature"""
    ...
def geteserz():
    """Computes electrostatic energy"""
    ...
def getforce():
    """Computes external force to balance space-charge force"""
    ...
def gtlchgrz():
    """Computes line charge density"""
    ...
def padvncrz(*args):
    """
    padvncrz(center:string)
    Advances particles and rho
    """
    ...
def perphirz(*args):
    """
    perphirz(phi:real,nr,nz)
    Equates end slices of phi for periodicity
    """
    ...
def perrhorz(*args):
    """
    perrhorz(rho:real,nr,nz)
    Sums end slices of rho for periodicity
    """
    ...
def prntparz(*args):
    """
    prntparz(lprntpara:logical)
    Prints out rz specific stuff (like prntpara())
    """
    ...
def pushrz(*args):
    """
    pushrz(center:string,np,rp:real,tp:real,zp:real,urp:real,utp:real,
            uzp:real,gaminv:real,er:real,et:real,ez:real,br:real,bt:real,
            bz:real,frext:real,q:real,m:real,dt:real,gamadv:real)
    Particle advance
    """
    ...
def seterzrz(*args):
    """
    seterzrz(itask,phi:real,force:real,np,rp:real,zp:real,zbeam:real,
            rmmin:real,zmmin:real,zmmax:real,dr:real,dz:real,nr,nz,
            efetch:integer,
            er:real,et:real,ez:real,frext:real,erfld:real,
            ezfld:real,eoffrz:real)
    Sets internal E field
    """
    ...
def setrhorz(*args):
    """
    setrhorz(rho1d:real,np,rp:real,zp:real,zbeam:real,uzp:real,q:real,
              wght:real,depos)
    Computes charge density
    """
    ...
def stckyrz(*args):
    """
    stckyrz(np,rp:real,rmmax:real,rmmin:real,dr:real,zp:real,zmmin:real,
            dz:real,urp:real,utp:real,uzp:real,zgrid:real,ipmin,it)
    Enforces sticky r walls
    """
    ...
def stptclrz():
    """Particle initializer"""
    ...
def fieldsolrz(*args):
    """
    fieldsolrz(iwhich:integer)
    Full Piosson solver, calls vprz.
    """
    ...
def vprz(*args):
    """
    vprz(iwhich)
    The rz Poisson solver
    """
    ...
def pltfldrz(*args):
    """
    pltfldrz(fld:string,freqflag:integer)
    Controls field plots
    """
    ...
def setsc(*args):
    """
    setsc(schrg:real,a0:real,rmesh:real,rho:real,nr,nz,dz:real,eta:real)
    Sets surface charge for resistive wall
    """
    ...
def sezaxrz():
    """Sets E_z on axis for plotting by onedplts"""
    ...
def sphiaxrz():
    """Sets Phi on axis for plotting by onedplts"""
    ...
def srhoaxrz():
    """Sets Rho on axis for plotting by onedplts"""
    ...
def fldrz(*args):
    """
    fldrz(nstep)
    1-d fluid code
    """
    ...

class wrzerror(Exception): ...

@type_check_only
class _Forthon_wrz(_ForthonObject):
    """
    Forthon type of the singleton object `wrz`.
    This class is for type checking only.
    """
    icrhorz: int
    """rho contours"""
    icphirz: int
    """phi contours"""
    ipphivz: int
    """phi on axis and Vz vs Z for videos"""
    ipphivzc: int
    """phi on axis and Vz vs Z (color)"""
    rwallfac: float
    """
    factor for g factor in wrzgen
    Filtering coefficients for fieldsolve
    """
    fftdiag: int
    vecrho: int
    """Controls use of vector depos."""
    eta: float
    """Surface resistivity (Ohm/meter)"""
    taurc: float
    """RC time"""
    lbeforefs: int
    """Turns on call to Python function 'beforefs'"""
    lafterfs: int
    """Turns on call to Python function 'afterfs'"""
    cigarld: int
    """specifies whether or not to do a cigar load (finite beam)"""
    cylinder: int
    """specifies whether or not to load a cylinder"""
    hollow: int
    """specifies type of hollow beam (0:none, 1:linear in r^2, 2:n(r)~(1+(h-1)r^2))"""
    hollow_h: float
    """
    Hollowness factor used for hollow=2, Note: cannot be 1.
    shell logical /.false./
    specifies whether or not to load a shell
    variable is kept in Fieldsrz
    """
    kzpert: float
    """kz perturbation"""
    vzpert: float
    """uz perturbation"""
    phipert: float
    """phase shift for perturbation"""
    zjig: float
    """Controls 'jiggling' of initial positions in z, for grid loading"""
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
    nr: int
    """Mesh points are 0,...,nr"""
    nz: int
    """Mesh points are 0,...,nz"""
    rmmin: float
    """Lower limit of mesh"""
    rmmax: float
    """Upper limit of mesh"""
    zmmin: float
    """Lower limit of mesh"""
    zmmax: float
    """Upper limit of mesh"""
    ignmax: int
    """Number of groups-psort sets it"""
    npsort: int
    """number of particles-set in wrzgen"""
    eoffrz: float
    vphase: float
    """Calculated phase velocity of wave"""
    shell: int
    """specifies whether or not to load a shell"""
    linbeam: int
    """specifies whether or not to load a 'linear' beam"""
    nfrstrz: int
    """starting time step"""
    ihist: int
    ikmode: int
    nhistrz: int
    dr: float
    """mesh spacing in r"""
    dz: float
    """mesh spacing in z"""
    nmrz: int
    """larger of nr, nz"""
    nrz: int
    """size of a field array, (nr+1)*(nz+1)"""
    npgrp: int
    indxk: int
    nzfft: int
    @property
    def filt(self) -> NDArray[float64]: ...
    @filt.setter
    def filt(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """filtering coeffs for fieldsolve"""
        ...
    @property
    def frcetype(self) -> NDArray[bytes_]: ...
    @frcetype.setter
    def frcetype(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """Method used to calculate external radial force--regress or analytic"""
        ...
    @property
    def distrbtn(self) -> NDArray[bytes_]: ...
    @distrbtn.setter
    def distrbtn(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """particle distribution, either 'semigaus' or 'K-V'"""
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
        """load profile 'streamls' or 'stripes'"""
        ...
    @property
    def igrp(self) -> NDArray[int64]: ...
    @igrp.setter
    def igrp(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def ipgrp(self) -> NDArray[int64]: ...
    @ipgrp.setter
    def ipgrp(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def npic(self) -> NDArray[int64]: ...
    @npic.setter
    def npic(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def nig(self) -> NDArray[int64]: ...
    @nig.setter
    def nig(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def ipnt(self) -> NDArray[int64]: ...
    @ipnt.setter
    def ipnt(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def ipindex(self) -> NDArray[int64]: ...
    @ipindex.setter
    def ipindex(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def index(self) -> NDArray[int64]: ...
    @index.setter
    def index(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def s(self) -> NDArray[float64]: ...
    @s.setter
    def s(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ibc(self) -> NDArray[bytes_]: ...
    @ibc.setter
    def ibc(self, value: _ArrayLikeBytes_co | _ArrayLikeStr_co) -> None: # type: ignore
        """
        Boundary condition for fieldsolve
        ereq0--E_r=0 for r > rmmax
        bessel--E_r~K_1(kr) for r > rmmax
        """
        ...
    @property
    def rmesh(self) -> NDArray[float64]: ...
    @rmesh.setter
    def rmesh(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """R coordinates of mesh points"""
        ...
    @property
    def rhalf(self) -> NDArray[float64]: ...
    @rhalf.setter
    def rhalf(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """R coordinate on half mesh point"""
        ...
    @property
    def zmesh(self) -> NDArray[float64]: ...
    @zmesh.setter
    def zmesh(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z coordinates of mesh points"""
        ...
    @property
    def scrtch(self) -> NDArray[float64]: ...
    @scrtch.setter
    def scrtch(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Scratch for plots"""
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
        """
        Charge density
        Must come after scrtch, to protect lost particle phi lookup
        """
        ...
    @property
    def rhov(self) -> NDArray[float64]: ...
    @rhov.setter
    def rhov(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """temporary rho"""
        ...
    @property
    def currv(self) -> NDArray[float64]: ...
    @currv.setter
    def currv(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """temporary current"""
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
        """Discrete analog to kz^2/4Pi"""
        ...
    @property
    def force(self) -> NDArray[float64]: ...
    @force.setter
    def force(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Radial external force"""
        ...
    @property
    def erfld(self) -> NDArray[float64]: ...
    @erfld.setter
    def erfld(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """R component of E field"""
        ...
    @property
    def ezfld(self) -> NDArray[float64]: ...
    @ezfld.setter
    def ezfld(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Z component of E field"""
        ...
    @property
    def schrg(self) -> NDArray[float64]: ...
    @schrg.setter
    def schrg(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Surface charge for resistive wall"""
        ...
    @property
    def rfsmat(self) -> NDArray[float64]: ...
    @rfsmat.setter
    def rfsmat(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Tridiagonal matrix for field solve"""
        ...
    @property
    def rwwork(self) -> NDArray[float64]: ...
    @rwwork.setter
    def rwwork(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Workspace for resistive wall"""
        ...
    @property
    def rwwork2(self) -> NDArray[float64]: ...
    @rwwork2.setter
    def rwwork2(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Workspace for resistive wall"""
        ...
    @property
    def phikold(self) -> NDArray[float64]: ...
    @phikold.setter
    def phikold(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """FFT of phi at wall at last timestep"""
        ...
    @property
    def eearsrz(self) -> NDArray[float64]: ...
    @eearsrz.setter
    def eearsrz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Eears over whole beam bunch"""
        ...
    @property
    def eearsave(self) -> NDArray[float64]: ...
    @eearsave.setter
    def eearsave(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ears saved for intermittent ears"""
        ...
    @property
    def ezext(self) -> NDArray[float64]: ...
    @ezext.setter
    def ezext(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Ext. E field for resistive wall"""
        ...
    @property
    def curr0(self) -> NDArray[float64]: ...
    @curr0.setter
    def curr0(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Current at t=0 for capacitance"""
        ...
    @property
    def phiresist(self) -> NDArray[float64]: ...
    @phiresist.setter
    def phiresist(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """Int I*eta for phi on axis plots"""
        ...
    @property
    def lamfld(self) -> NDArray[complex128]: ...
    @lamfld.setter
    def lamfld(self, value: _ArrayLikeComplex_co) -> None: # type: ignore
        """Line charge for fluid code"""
        ...
    @property
    def vzfld(self) -> NDArray[complex128]: ...
    @vzfld.setter
    def vzfld(self, value: _ArrayLikeComplex_co) -> None: # type: ignore
        """Fluid velocity"""
        ...
    @property
    def e1fld(self) -> NDArray[complex128]: ...
    @e1fld.setter
    def e1fld(self, value: _ArrayLikeComplex_co) -> None: # type: ignore
        """Electric Field"""
        ...
    @property
    def lamold(self) -> NDArray[complex128]: ...
    @lamold.setter
    def lamold(self, value: _ArrayLikeComplex_co) -> None: # type: ignore
        """Line charge at last time step"""
        ...
    @property
    def ikdt(self) -> NDArray[complex128]: ...
    @ikdt.setter
    def ikdt(self, value: _ArrayLikeComplex_co) -> None: # type: ignore
        """i*kz*dt"""
        ...
    @property
    def arryr(self) -> NDArray[float64]: ...
    @arryr.setter
    def arryr(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """scratch array"""
        ...
    @property
    def arryi(self) -> NDArray[float64]: ...
    @arryi.setter
    def arryi(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """scratch array"""
        ...
    @property
    def thistrz(self) -> NDArray[float64]: ...
    @thistrz.setter
    def thistrz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def lamrhist(self) -> NDArray[float64]: ...
    @lamrhist.setter
    def lamrhist(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def lamihist(self) -> NDArray[float64]: ...
    @lamihist.setter
    def lamihist(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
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
    def vzt(self) -> NDArray[float64]: ...
    @vzt.setter
    def vzt(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def epsxt(self) -> NDArray[float64]: ...
    @epsxt.setter
    def epsxt(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def epsyt(self) -> NDArray[float64]: ...
    @epsyt.setter
    def epsyt(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ibeamt(self) -> NDArray[float64]: ...
    @ibeamt.setter
    def ibeamt(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def xreal(self) -> NDArray[float64]: ...
    @xreal.setter
    def xreal(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ximag(self) -> NDArray[float64]: ...
    @ximag.setter
    def ximag(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
