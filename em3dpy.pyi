"""
em3dpy module
===
Copyright (c) 1990-1998, The Regents of the University of California.

All rights reserved.  See LEGAL.LLNL for full text and disclaimer.

This is the parameter and variable database for the 3-D EM solver of code WARP

Jean-Luc Vay,   LBNL, (510)486-4934

David P. Grote, LLNL, (510)423-7194

Alex Friedman,  LLNL, (510)422-0827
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

em3d: _Forthon_em3d
"""3D EM solver."""
fcompname: str
realsize: int

def push_em3d_e(*args):
    """push_em3d_e(f:EM3D_YEEFIELDtype,dt:real)"""
    ...
def push_em3d_b(*args):
    """push_em3d_b(f:EM3D_YEEFIELDtype,dt:real)"""
    ...
def push_em3d_ef(*args):
    """push_em3d_ef(f:EM3D_YEEFIELDtype,dt:real)"""
    ...
def push_em3d_f(*args):
    """push_em3d_f(f:EM3D_YEEFIELDtype,dt:real)"""
    ...
def push_em3d_phi(*args):
    """push_em3d_phi(f:EM3D_YEEFIELDtype,dt:real)"""
    ...
def push_em3d_a(*args):
    """push_em3d_a(f:EM3D_YEEFIELDtype,dt:real)"""
    ...
def push_em3d_block(*args):
    """push_em3d_block(f:EM3D_BLOCKtype,dt:real,which:integer)"""
    ...
def push_em3d_eef(*args):
    """push_em3d_eef(f:EM3D_BLOCKtype,dt:real,which:integer,l_pushf:logical,l_pushpot:logical,l_pushe:logical)"""
    ...
def push_em3d_bf(*args):
    """push_em3d_bf(f:EM3D_BLOCKtype,dt:real,which:integer,l_pushf:logical,l_pushpot:logical,l_pushb:logical)"""
    ...
def push_em3d_blockbnde(*args):
    """push_em3d_blockbnde(b:EM3D_BLOCKtype,dt:real,which:integer)"""
    ...
def push_em3d_blockbndb(*args):
    """push_em3d_blockbndb(b:EM3D_BLOCKtype,dt:real,which:integer)"""
    ...
def push_em3d_blockbndef(*args):
    """push_em3d_blockbndef(b:EM3D_BLOCKtype,dt:real,which:integer)"""
    ...
def push_em3d_blockbndf(*args):
    """push_em3d_blockbndf(b:EM3D_BLOCKtype,dt:real,which:integer)"""
    ...
def scale_em3d_split_fields(*args):
    """scale_em3d_split_fields(sf:EM3D_SPLITYEEFIELDtype,dt:real,l_pushf:logical)"""
    ...
def scale_em3d_bnd_fields(*args):
    """scale_em3d_bnd_fields(b:EM3D_BLOCKtype,dt:real,l_pushf:logical,l_pushg:logical)"""
    ...
def init_splitfield(*args):
    """
    init_splitfield(sf:EM3D_SPLITYEEFIELDtype,
                    nx:integer,ny:integer,nz:integer,
                    nxguard:integer,nyguard:integer,nzguard:integer,
                    dt:real,dx:real,dy:real,dz:real,
                    xmin:real,ymin:real,zmin:real,clight:real,
                    lsx:integer,lsy:integer,lsz:integer,
                    nnx:integer, smaxx:real, sdeltax:real,
                    nny:integer, smaxy:real, sdeltay:real,
                    nnz:integer, smaxz:real, sdeltaz:real,
                    l_2dxz:logical, l_1dz:logical, l_2drz:logical,
                    norderx:integer,nordery:integer,norderz:integer,
                    xcoefs(norderx/2):real,ycoefs(nordery/2):real,zcoefs(norderz/2):real,
                    l_nodalgrid:logical,pml_method:integer)
    """
    ...
def depose_jxjyjz_esirkepov_linear_serial(*args):
    """
    depose_jxjyjz_esirkepov_linear_serial(jx:real,jy:real,jz:real,
                               n:integer,x(n):real,y(n):real,z(n):real,
                               ux(n):real,uy(n):real,uz(n):real,
                               gaminv(n):real,w:real,q:real,
                               xmin:real,ymin:real,zmin:real,
                               dt:real,dx:real,dy:real,dz:real,
                               nx:integer,ny:integer,nz:integer,
                               nxguard:integer,nyguard:integer,nzguard:integer,
                               l_particles_weight:logical)
    """
    ...
def depose_jxjyjz_esirkepov_n(*args):
    """
    depose_jxjyjz_esirkepov_n(jx:real,jy:real,jz:real,
                               n:integer,x(n):real,y(n):real,z(n):real,
                               vx(n):real,vy(n):real,vz(n):real,gaminv(n):real,
                               w:real,q:real,
                               xmin:real,ymin:real,zmin:real,
                               dt:real,dx:real,dy:real,dz:real,
                               nx:integer,ny:integer,nz:integer,
                               nxguard:integer,nyguard:integer,nzguard:integer,
                               nox:integer,noy:integer,noz:integer,
                               l_particles_weight:logical,
                               l4symtry:logical)
    """
    ...
def depose_jxjyjz_pxpypz_esirkepov_linear_serial(*args):
    """
    depose_jxjyjz_pxpypz_esirkepov_linear_serial(jx:real,jy:real,jz:real,mp:real,
                               n:integer,x(n):real,y(n):real,z(n):real,
                               ux(n):real,uy(n):real,uz(n):real,
                               gaminv(n):real,w:real,q:real,m:real,
                               xmin:real,ymin:real,zmin:real,
                               dt:real,dx:real,dy:real,dz:real,
                               nx:integer,ny:integer,nz:integer,
                               nxguard:integer,nyguard:integer,nzguard:integer,
                               l_particles_weight:logical,
                               l_relativ:logical)
    """
    ...
def depose_rho_linear_serial(*args):
    """
    depose_rho_linear_serial(rho:real,
                               n:integer,x(n):real,y(n):real,z(n):real,
                               w(n):real,q:real,
                               xmin:real,ymin:real,zmin:real,
                               dx:real,dy:real,dz:real,
                               nx:integer,ny:integer,nz:integer,
                               nxguard:integer,nyguard:integer,nzguard:integer,
                               l_particles_weight:logical)
    """
    ...
def depose_rho_n(*args):
    """
    depose_rho_n(rho:real,
                               n:integer,x(n):real,y(n):real,z(n):real,
                               w:real,q:real,
                               xmin:real,ymin:real,zmin:real,
                               dx:real,dy:real,dz:real,
                               nx:integer,ny:integer,nz:integer,
                               nxguard:integer,nyguard:integer,nzguard:integer,
                               nox:integer,noy:integer,noz:integer,
                               l_particles_weight:logical,
                               l4symtry:logical)
    """
    ...
def depose_rho_n_2dxz(*args):
    """
    depose_rho_n_2dxz(rho:real,
                               n:integer,x(n):real,y(n):real,z(n):real,
                               w:real,q:real,
                               xmin:real,zmin:real,
                               dx:real,dz:real,
                               nx:integer,nz:integer,
                               nxguard:integer,nzguard:integer,
                               nox:integer,noz:integer,
                               l_particles_weight:logical,
                               l4symtry:logical,l_2drz:logical,
                               type_rz_depose:integer)
    """
    ...
def depose_rho_n_2d_circ(*args):
    """
    depose_rho_n_2d_circ(rho:real,rho_circ:complex,circ_n:integer,
                               n:integer,x(n):real,y(n):real,z(n):real,
                               w:real,q:real,
                               xmin:real,zmin:real,
                               dx:real,dz:real,
                               nx:integer,nz:integer,
                               nxguard:integer,nzguard:integer,
                               nox:integer,noz:integer,
                               l_particles_weight:logical,
                               type_rz_depose:integer)
    """
    ...
def depose_j_n_1dz(*args):
    """
    depose_j_n_1dz(jx:real,jy:real,jz:real,
                               n:integer,z(n):real,
                               ux(n):real,uy(n):real,uz(n):real,
                               gaminv(n):real,w:real,q:real,
                               zmin:real,
                               dt:real,dz:real,
                               nz:integer,
                               nzguard:integer,
                               noz:integer,
                               l_particles_weight:logical)
    """
    ...
def depose_j_n_2dxz(*args):
    """
    depose_j_n_2dxz(jx:real, jy:real,jz:real,
                               n:integer,x(n):real,z(n):real,
                               ux(n):real,uy(n):real,uz(n):real,
                               gaminv(n):real,w:real,q:real,
                               xmin:real,zmin:real,
                               dt:real,dx:real,dz:real,
                               nx:integer,nz:integer,
                               nxguard:integer,nzguard:integer,
                               nox:integer,noz:integer,
                               l_particles_weight:logical,
                               l4symtry:logical,
                               l_deposit_nodal:logical,
                               l_lower_order_in_v:logical)
    """
    ...
def depose_j_n_2dxz_direct(*args):
    """
    depose_j_n_2dxz_direct(cj:real,
                               n:integer,x(n):real,z(n):real,
                               ux(n):real,uy(n):real,uz(n):real,
                               gaminv(n):real,w:real,q:real,
                               xmin:real,zmin:real,
                               dt:real,dx:real,dz:real,
                               nx:integer,nz:integer,
                               nxguard:integer,nzguard:integer,
                               nox:integer,noz:integer,
                               l_particles_weight:logical,
                               l4symtry:logical)
    """
    ...
def depose_j_n_2dxz_spectral(*args):
    """
    depose_j_n_2dxz_spectral(jx:real,jy:real,jz:real,
                               n:integer,x(n):real,z(n):real,
                               ux(n):real,uy(n):real,uz(n):real,
                               gaminv(n):real,w:real,q:real,
                               xmin:real,zmin:real,
                               dt:real,dx:real,dz:real,
                               nx:integer,nz:integer,
                               nxguard:integer,nzguard:integer,
                               nox:integer,noz:integer,
                               l_particles_weight:logical,
                               l4symtry:logical)
    """
    ...
def depose_rhoold_n_2dxz(*args):
    """
    depose_rhoold_n_2dxz(rhoold:real,
                               n:integer,x(n):real,z(n):real,
                               ux(n):real,uy(n):real,uz(n):real,
                               gaminv(n):real,w:real,q:real,
                               xmin:real,zmin:real,
                               dt:real,dx:real,dz:real,
                               nx:integer,nz:integer,
                               nxguard:integer,nzguard:integer,
                               nox:integer,noz:integer,
                               l_particles_weight:logical,
                               l4symtry:logical)
    """
    ...
def depose_rhoold_n_3d(*args):
    """
    depose_rhoold_n_3d(rhoold:real,
                               n:integer,x(n):real,y(n):real,z(n):real,
                               ux(n):real,uy(n):real,uz(n):real,
                               gaminv(n):real,w:real,q:real,
                               xmin:real,ymin:real,zmin:real,
                               dt:real,dx:real,dy:real,dz:real,
                               nx:integer,ny:integer,nz:integer,
                               nxguard:integer,nyguard:integer,nzguard:integer,
                               nox:integer,noy:integer,noz:integer,
                               l_particles_weight:logical,
                               l4symtry:logical)
    """
    ...
def getf3d_linear(*args):
    """
    getf3d_linear(n:integer,xp(n):real,yp(n):real,zp(n):real,
                   ex(n):real,ey(n):real,ez(n):real,
                   xmin:real,ymin:real,zmin:real,
                   dx:real,dy:real,dz:real,
                   nx:integer,ny:integer,nz:integer,
                   nxguard:integer,nyguard:integer,nzguard:integer,
                   exg:real,eyg:real,ezg:real)
    """
    ...
def getf3d_n(*args):
    """
    getf3d_n(n:integer,xp(n):real,yp(n):real,zp(n):real,
             ex(n):real,ey(n):real,ez(n):real,
             xmin:real,ymin:real,zmin:real,
             dx:real,dy:real,dz:real,
             nx:integer,ny:integer,nz:integer,
             nxguard:integer,nyguard:integer,nzguard:integer,
             nox:integer,noy:integer,noz:integer,
             exg:real,eyg:real,ezg:real,l4symtry:logical)
    """
    ...
def averagef3d_rz(*args):
    """
    averagef3d_rz(nx:integer,ny:integer,nz:integer,
                  nxguard:integer,nyguard:integer,nzguard:integer,
                  fxg:real,fyg:real,fzg:real,ntheta:integer)
    """
    ...
def getf1dz_n(*args):
    """
    getf1dz_n(n:integer,zp(n):real,
             ex(n):real,ey(n):real,ez(n):real,
             zmin:real,
             dz:real,
             nz:integer,
             nzguard:integer,
             noz:integer,
             exg:real,eyg:real,ezg:real)
    """
    ...
def getf2dxz_n(*args):
    """
    getf2dxz_n(n:integer,xp(n):real,yp(n):real,zp(n):real,
             ex(n):real,ey(n):real,ez(n):real,
             xmin:real,zmin:real,
             dx:real,dz:real,
             nx:integer,ny:integer,nz:integer,
             nxguard:integer,nyguard:integer,nzguard:integer,
             nox:integer,noz:integer,
             exg:real,eyg:real,ezg:real,l4symtry:logical,l_2drz:logical)
    """
    ...
def getfs2dxz_n(*args):
    """
    getfs2dxz_n(n:integer,xp(n):real,yp(n):real,zp(n):real,
             fs(n):real,
             xmin:real,zmin:real,
             dx:real,dz:real,
             nx:integer,ny:integer,nz:integer,
             nxguard:integer,nyguard:integer,nzguard:integer,
             nox:integer,noz:integer,
             fsg:real,l4symtry:logical,l_2drz:logical)
    """
    ...
def getf2drz_n(*args):
    """
    getf2drz_n(n:integer,xp(n):real,yp(n):real,zp(n):real,
             ex(n):real,ey(n):real,ez(n):real,
             xmin:real,zmin:real,
             dx:real,dz:real,
             nx:integer,ny:integer,nz:integer,
             nxguard:integer,nyguard:integer,nzguard:integer,
             nox:integer,noz:integer,
             exg:real,eyg:real,ezg:real,l4symtry:logical,l_2drz:logical)
    """
    ...
def getf2drz_circ_n(*args):
    """
    getf2drz_circ_n(n:integer,xp(n):real,yp(n):real,zp(n):real,
             ex(n):real,ey(n):real,ez(n):real,
             xmin:real,zmin:real,
             dx:real,dz:real,
             nx:integer,ny:integer,nz:integer,
             nxguard:integer,nyguard:integer,nzguard:integer,
             nox:integer,noz:integer,
             exg:real,eyg:real,ezg:real,
             exg_circ:complex,eyg_circ:complex,ezg_circ:complex,circ_m:integer)
    """
    ...
def gete3d_linear_energy_conserving(*args):
    """
    gete3d_linear_energy_conserving(n:integer,xp(n):real,yp(n):real,zp(n):real,
                   ex(n):real,ey(n):real,ez(n):real,
                   xmin:real,ymin:real,zmin:real,
                   dx:real,dy:real,dz:real,
                   nx:integer,ny:integer,nz:integer,
                   nxguard:integer,nyguard:integer,nzguard:integer,
                   exg:real,eyg:real,ezg:real)
    """
    ...
def getb3d_linear_energy_conserving(*args):
    """
    getb3d_linear_energy_conserving(n:integer,xp(n):real,yp(n):real,zp(n):real,
                   bx(n):real,by(n):real,bz(n):real,
                   xmin:real,ymin:real,zmin:real,
                   dx:real,dy:real,dz:real,
                   nx:integer,ny:integer,nz:integer,
                   nxguard:integer,nyguard:integer,nzguard:integer,
                   bxg:real,byg:real,bzg:real)
    """
    ...
def geteb3d_linear_energy_conserving(*args):
    """
    geteb3d_linear_energy_conserving(n:integer,xp(n):real,yp(n):real,zp(n):real,
                   ex(n):real,ey(n):real,ez(n):real,
                   bx(n):real,by(n):real,bz(n):real,
                   xmin:real,ymin:real,zmin:real,
                   dx:real,dy:real,dz:real,
                   nx:integer,ny:integer,nz:integer,
                   nxguard:integer,nyguard:integer,nzguard:integer,
                   exg:real,eyg:real,ezg:real,
                   bxg:real,byg:real,bzg:real)
    """
    ...
def gete3d_n_energy_conserving(*args):
    """
    gete3d_n_energy_conserving(n:integer,xp(n):real,yp(n):real,zp(n):real,
                   ex(n):real,ey(n):real,ez(n):real,
                   xmin:real,ymin:real,zmin:real,
                   dx:real,dy:real,dz:real,
                   nx:integer,ny:integer,nz:integer,
                   nxguard:integer,nyguard:integer,nzguard:integer,
                   nox:integer,noy:integer,noz:integer,
                   exg:real,eyg:real,ezg:real,
                               l4symtry:logical,
                               l_lower_order_in_v:logical)
    """
    ...
def getb3d_n_energy_conserving(*args):
    """
    getb3d_n_energy_conserving(n:integer,xp(n):real,yp(n):real,zp(n):real,
                   bx(n):real,by(n):real,bz(n):real,
                   xmin:real,ymin:real,zmin:real,
                   dx:real,dy:real,dz:real,
                   nx:integer,ny:integer,nz:integer,
                   nxguard:integer,nyguard:integer,nzguard:integer,
                   nox:integer,noy:integer,noz:integer,
                   bxg:real,byg:real,bzg:real,
                               l4symtry:logical,
                               l_lower_order_in_v:logical)
    """
    ...
def gete2dxz_n_energy_conserving(*args):
    """
    gete2dxz_n_energy_conserving(n:integer,xp(n):real,yp(n):real,zp(n):real,
                   ex(n):real,ey(n):real,ez(n):real,
                   xmin:real,zmin:real,
                   dx:real,dz:real,
                   nx:integer,nz:integer,
                   nxguard:integer,nzguard:integer,
                   nox:integer,noz:integer,
                   exg:real,eyg:real,ezg:real,
                               l4symtry:logical,l_2drz:logical,
                               l_lower_order_in_v:logical)
    """
    ...
def getb2dxz_n_energy_conserving(*args):
    """
    getb2dxz_n_energy_conserving(n:integer,xp(n):real,yp(n):real,zp(n):real,
                   bx(n):real,by(n):real,bz(n):real,
                   xmin:real,zmin:real,
                   dx:real,dz:real,
                   nx:integer,nz:integer,
                   nxguard:integer,nzguard:integer,
                   nox:integer,noz:integer,
                   bxg:real,byg:real,bzg:real,
                               l4symtry:logical,l_2drz:logical,
                               l_lower_order_in_v:logical)
    """
    ...
def gete1dz_n_energy_conserving(*args):
    """
    gete1dz_n_energy_conserving(n:integer,zp(n):real,
                   ex(n):real,ey(n):real,ez(n):real,
                   zmin:real,
                   dz:real,
                   nz:integer,
                   nzguard:integer,
                   noz:integer,
                   exg:real,eyg:real,ezg:real,
                               l_lower_order_in_v:logical)
    """
    ...
def getb1dz_n_energy_conserving(*args):
    """
    getb1dz_n_energy_conserving(n:integer,zp(n):real,
                   bx(n):real,by(n):real,bz(n):real,
                   zmin:real,
                   dz:real,
                   nz:integer,
                   nzguard:integer,
                   noz:integer,
                   bxg:real,byg:real,bzg:real,
                               l_lower_order_in_v:logical)
    """
    ...
def yee2node3d(*args):
    """yee2node3d(f:EM3D_YEEFIELDtype)"""
    ...
def node2yee3d(*args):
    """node2yee3d(f:EM3D_YEEFIELDtype)"""
    ...
def Jyee2node3d(*args):
    """Jyee2node3d(f:EM3D_YEEFIELDtype)"""
    ...
def Jnode2yee3d(*args):
    """Jnode2yee3d(f:EM3D_YEEFIELDtype)"""
    ...
def em3d_exchange_e(*args):
    """em3d_exchange_e(b:EM3D_BLOCKtype)"""
    ...
def em3d_exchange_b(*args):
    """em3d_exchange_b(b:EM3D_BLOCKtype)"""
    ...
def em3d_exchange_f(*args):
    """em3d_exchange_f(b:EM3D_BLOCKtype)"""
    ...
def em3d_exchange_j(*args):
    """em3d_exchange_j(b:EM3D_BLOCKtype)"""
    ...
def em3d_exchange_rho(*args):
    """em3d_exchange_rho(b:EM3D_BLOCKtype)"""
    ...
def add_current_slice_3d(*args):
    """add_current_slice_3d(f:EM3D_YEEFIELDtype,i:integer)"""
    ...
def add_rho_slice_3d(*args):
    """add_rho_slice_3d(f:EM3D_YEEFIELDtype,i:integer)"""
    ...
def set_incond(*args):
    """set_incond(f:EM3D_YEEFIELDtype,n:integer,indx(3,n):integer)"""
    ...
def set_macroscopic_coefs_on_yee(*args):
    """
    set_macroscopic_coefs_on_yee(f:EM3D_YEEFIELDtype,n:integer,indx(3,n):integer,
                                 sigma:real,epsi:real,mu:real)
    """
    ...
def em3d_applybc_rho(*args):
    """
    em3d_applybc_rho(f:EM3D_YEEFIELDtype,xlbnd:integer,xrbnd:integer,
                                         ylbnd:integer,yrbnd:integer,
                                         zlbnd:integer,zrbnd:integer,
                                         type_rz_depose:integer)
    """
    ...
def em3d_applybc_j(*args):
    """
    em3d_applybc_j(f:EM3D_YEEFIELDtype,xlbnd:integer,xrbnd:integer,
                                       ylbnd:integer,yrbnd:integer,
                                       zlbnd:integer,zrbnd:integer,
                                       type_rz_depose:integer)
    """
    ...
def project_jxjyjz(*args):
    """
    project_jxjyjz(jxfine:real,jyfine:real,jzfine:real,
                   jxcoarse:real,jycoarse:real,jzcoarse:real,
                   jxcoarse_mother:real,jycoarse_mother:real,
                   jzcoarse_mother:real,
                   nxf:integer,nyf:integer,nzf:integer,
                   nxc:integer,nyc,nzc:integer,
                   nxguard:integer,nyguard:integer,nzguard:integer,
                   rapx:integer,rapy:integer,rapz:integer,
                   ixc:integer,iyc:integer,izc:integer,l_2dxz:logical,
                   icycle:integer,novercycle:integer)
    """
    ...
def project_rho(*args):
    """
    project_rho(rhofine:real,rhocoarse:real,rhocoarse_mother:real,
                   nxf:integer,nyf:integer,nzf:integer,
                   nxc:integer,nyc,nzc:integer,
                   nxguard:integer,nyguard:integer,nzguard:integer,
                   rapx:integer,rapy:integer,rapz:integer,
                   ixc:integer,iyc:integer,izc:integer,l_2dxz:logical)
    """
    ...
def apply_dmask(*args):
    """
    apply_dmask(rho:real,jx:real,jy:real, jz:real,dmaskx:real,dmasky:real,dmaskz:real,
                bounds(6):integer,nguarddepos(3):integer,ntrans(3):integer,
                nx:integer,ny:integer,nz:integer,nxguard:integer,nyguard:integer,nzguard:integer,
                l_pushf:logical,l_2dxz:logical)
    """
    ...
def addsubstractfields(*args):
    """
    addsubstractfields(child:EM3D_BLOCKtype,child_coarse:EM3D_BLOCKtype,
                       parent:EM3D_BLOCKtype,lc(3):integer,ref(3):integer,l_2dxz:logical)
    """
    ...
def addsubstractfields_nodal(*args):
    """
    addsubstractfields_nodal(child:EM3D_BLOCKtype,child_coarse:EM3D_BLOCKtype,
                       parent:EM3D_BLOCKtype,lc(3):integer,ref(3):integer,l_2dxz:logical)
    """
    ...
def shift_em3dblock_ncells_x(*args):
    """shift_em3dblock_ncells_x(b:EM3D_BLOCKtype,n:integer)"""
    ...
def shift_em3dblock_ncells_y(*args):
    """shift_em3dblock_ncells_y(b:EM3D_BLOCKtype,n:integer)"""
    ...
def shift_em3dblock_ncells_z(*args):
    """shift_em3dblock_ncells_z(b:EM3D_BLOCKtype,n:integer)"""
    ...
def depose_jxjy_esirkepov_linear_serial_2d(*args):
    """
    depose_jxjy_esirkepov_linear_serial_2d(jx:real,jy:real,jz:real,
                               n:integer,x(n):real,y(n):real,
                               xold(n):real,yold(n):real,uz(n):real,
                               gaminv(n):real,w:real,q:real,
                               xmin:real,ymin:real,dt:real,dx:real,dy:real,
                               nx:integer,ny:integer,l_particles_weight:logical)
    """
    ...
def depose_jxjyjz_esirkepov_n_2d(*args):
    """
    depose_jxjyjz_esirkepov_n_2d(jx:real,jy:real,jz:real,
                               n:integer,x(n):real,y(n):real,z(n):real,
                               ux(n):real,uy(n):real,uz(n):real,
                               gaminv(n):real,w:real,q:real,
                               xmin:real,zmin:real,dt:real,dx:real,dz:real,
                               nx:integer,nz:integer,
                               nxguard:integer,nzguard:integer,
                               nox:integer,noz:integer,
                               l_particles_weight:logical,
                               l4symtry:logical,l_2drz:logical,
                               type_rz_depose:integer)
    """
    ...
def depose_jxjyjz_esirkepov_n_2d_circ(*args):
    """
    depose_jxjyjz_esirkepov_n_2d_circ(jx:real,jy:real,jz:real,jx_circ:complex,
                               jy_circ:complex,jz_circ:complex,circ_m:integer,
                               n:integer,x(n):real,y(n):real,z(n):real,
                               ux(n):real,uy(n):real,uz(n):real,
                               gaminv(n):real,w:real,q:real,
                               xmin:real,zmin:real,dt:real,dx:real,dz:real,
                               nx:integer,nz:integer,
                               nxguard:integer,nzguard:integer,
                               nox:integer,noz:integer,
                               l_particles_weight:logical,
                               type_rz_depose:integer)
    """
    ...
def depose_jxjyjz_villasenor_n_2d(*args):
    """
    depose_jxjyjz_villasenor_n_2d(jx:real,jy:real,jz:real,
                               n:integer,x(n):real,y(n):real,
                               ux(n):real,uy(n):real,uz(n):real,
                               gaminv(n):real,w:real,q:real,
                               xmin:real,zmin:real,dt:real,dx:real,dz:real,
                               nx:integer,nz:integer,
                               nxguard:integer,nzguard:integer,
                               nox:integer,noz:integer,
                               l_particles_weight:logical,
                               l4symtry:logical)
    """
    ...
def setebp(*args):
    """setebp(emblock:EM3D_YEEFIELDtype,icycle:integer,novercycle:integer)"""
    ...
def getdive(*args):
    """
    getdive(ex:real,ey:real,ez:real,dive:real,dx:real,dy:real,dz:real,
            nx:integer,ny:integer,nz:integer,nxguard:integer,nyguard:integer,nzguard:integer,
            xmin:real,
            l_2dxz:logical,l_2drz:logical,l_nodalgrid:logical)
    """
    ...

class em3derror(Exception): ...

def EM3D_SPLITYEEFIELDtype() -> _Forthon_EM3D_SPLITYEEFIELDtype:
    """Creates a new instance of fortran derived type EM3D_SPLITYEEFIELDtype"""
    ...
@type_check_only
class _Forthon_EM3D_SPLITYEEFIELDtype(ForthonObject):
    """
    Forthon derived type of instances made by the `EM3D_SPLITYEEFIELDtype()` constructor.
    This class is for type checking only.
    """
    fieldtype: int
    stencil: int
    """0 = Yee; 1 = Yee-enlarged (Karkkainen) on EF,B; 2 = Yee-enlarged (Karkkainen) on E,F"""
    pml_method: int
    l_nodalgrid: int
    """specifies whether FDTD calculation is on nodal (true) or staggerd (false) grid"""
    nx: int
    ny: int
    nz: int
    nxguard: int
    nyguard: int
    nzguard: int
    nxes: int
    nyes: int
    nzes: int
    nxbs: int
    nybs: int
    nzbs: int
    ixmin: int
    """position of first node of grid interior in the x direction (FORTRAN indexing)"""
    iymin: int
    """position of first node of grid interior in the y direction (FORTRAN indexing)"""
    izmin: int
    """position of first node of grid interior in the z direction (FORTRAN indexing)"""
    ixmax: int
    """position of last node of grid interior in the x direction (FORTRAN indexing)"""
    iymax: int
    """position of last node of grid interior in the y direction (FORTRAN indexing)"""
    izmax: int
    """position of last node of grid interior in the z direction (FORTRAN indexing)"""
    ixming: int
    """position of first node of entire grid (interior+guard nodes) in the x direction (FORTRAN indexing)"""
    iyming: int
    """position of first node of entire grid (interior+guard nodes) in the y direction (FORTRAN indexing)"""
    izming: int
    """position of first node of entire grid (interior+guard nodes) in the z direction (FORTRAN indexing)"""
    ixmaxg: int
    """position of last node of entire grid (interior+guard nodes) in the x direction (FORTRAN indexing)"""
    iymaxg: int
    """position of last node of entire grid (interior+guard nodes) in the y direction (FORTRAN indexing)"""
    izmaxg: int
    """position of last node of entire grid (interior+guard nodes) in the z direction (FORTRAN indexing)"""
    jxmin: int
    """position of first node of grid interior in the x direction (Python indexing)"""
    jymin: int
    """position of first node of grid interior in the y direction (Python indexing)"""
    jzmin: int
    """position of first node of grid interior in the z direction (Python indexing)"""
    jxmax: int
    """position of last node of grid interior in the x direction (Python indexing)"""
    jymax: int
    """position of last node of grid interior in the y direction (Python indexing)"""
    jzmax: int
    """position of last node of grid interior in the z direction (Python indexing)"""
    jxming: int
    """position of first node of entire grid (interior+guard nodes) in the x direction (Python indexing)"""
    jyming: int
    """position of first node of entire grid (interior+guard nodes) in the y direction (Python indexing)"""
    jzming: int
    """position of first node of entire grid (interior+guard nodes) in the z direction (Python indexing)"""
    jxmaxg: int
    """position of last node of entire grid (interior+guard nodes) in the x direction (Python indexing)"""
    jymaxg: int
    """position of last node of entire grid (interior+guard nodes) in the y direction (Python indexing)"""
    jzmaxg: int
    """position of last node of entire grid (interior+guard nodes) in the z direction (Python indexing)"""
    nxpo: int
    nypo: int
    nzpo: int
    nconds: int
    nxcond: int
    nycond: int
    nzcond: int
    dx: float
    dy: float
    dz: float
    dxi: float
    dyi: float
    dzi: float
    dt: float
    xmin: float
    xmax: float
    ymin: float
    ymax: float
    zmin: float
    zmax: float
    clight: float
    lsx: int
    nnx: int
    smaxx: float
    sdeltax: float
    lsy: int
    nny: int
    smaxy: float
    sdeltay: float
    lsz: int
    nnz: int
    smaxz: float
    sdeltaz: float
    l_1dz: int
    l_2dxz: int
    l_2drz: int
    norderx: int
    """order of finite-difference approximation in x"""
    nordery: int
    """order of finite-difference approximation in y"""
    norderz: int
    """order of finite-difference approximation in z"""
    alphax: float
    """7./12."""
    betaxy: float
    """1./12."""
    betaxz: float
    """1./12."""
    gammax: float
    """1./48."""
    alphay: float
    """7./12."""
    betayx: float
    """1./12."""
    betayz: float
    """1./12."""
    gammay: float
    """1./48."""
    alphaz: float
    """7./12."""
    betazx: float
    """1./12."""
    betazy: float
    """1./12."""
    gammaz: float
    """1./48."""
    deltaz: float
    """for the lehe solver"""
    @property
    def exx(self) -> NDArray[float64]: ...
    @exx.setter
    def exx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def exy(self) -> NDArray[float64]: ...
    @exy.setter
    def exy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def exz(self) -> NDArray[float64]: ...
    @exz.setter
    def exz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def eyx(self) -> NDArray[float64]: ...
    @eyx.setter
    def eyx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def eyy(self) -> NDArray[float64]: ...
    @eyy.setter
    def eyy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def eyz(self) -> NDArray[float64]: ...
    @eyz.setter
    def eyz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ezx(self) -> NDArray[float64]: ...
    @ezx.setter
    def ezx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ezy(self) -> NDArray[float64]: ...
    @ezy.setter
    def ezy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ezz(self) -> NDArray[float64]: ...
    @ezz.setter
    def ezz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bxx(self) -> NDArray[float64]: ...
    @bxx.setter
    def bxx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bxy(self) -> NDArray[float64]: ...
    @bxy.setter
    def bxy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bxz(self) -> NDArray[float64]: ...
    @bxz.setter
    def bxz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def byx(self) -> NDArray[float64]: ...
    @byx.setter
    def byx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def byy(self) -> NDArray[float64]: ...
    @byy.setter
    def byy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def byz(self) -> NDArray[float64]: ...
    @byz.setter
    def byz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bzx(self) -> NDArray[float64]: ...
    @bzx.setter
    def bzx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bzy(self) -> NDArray[float64]: ...
    @bzy.setter
    def bzy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bzz(self) -> NDArray[float64]: ...
    @bzz.setter
    def bzz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def fx(self) -> NDArray[float64]: ...
    @fx.setter
    def fx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def fy(self) -> NDArray[float64]: ...
    @fy.setter
    def fy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def fz(self) -> NDArray[float64]: ...
    @fz.setter
    def fz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def gx(self) -> NDArray[float64]: ...
    @gx.setter
    def gx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def gy(self) -> NDArray[float64]: ...
    @gy.setter
    def gy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def gz(self) -> NDArray[float64]: ...
    @gz.setter
    def gz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ax(self) -> NDArray[float64]: ...
    @ax.setter
    def ax(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ay(self) -> NDArray[float64]: ...
    @ay.setter
    def ay(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def az(self) -> NDArray[float64]: ...
    @az.setter
    def az(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def phi(self) -> NDArray[float64]: ...
    @phi.setter
    def phi(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def incond(self) -> NDArray[int64]: ...
    @incond.setter
    def incond(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def afx(self) -> NDArray[float64]: ...
    @afx.setter
    def afx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bpfx(self) -> NDArray[float64]: ...
    @bpfx.setter
    def bpfx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bmfx(self) -> NDArray[float64]: ...
    @bmfx.setter
    def bmfx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def sfx(self) -> NDArray[float64]: ...
    @sfx.setter
    def sfx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def agx(self) -> NDArray[float64]: ...
    @agx.setter
    def agx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bpgx(self) -> NDArray[float64]: ...
    @bpgx.setter
    def bpgx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bmgx(self) -> NDArray[float64]: ...
    @bmgx.setter
    def bmgx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def sgx(self) -> NDArray[float64]: ...
    @sgx.setter
    def sgx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def afy(self) -> NDArray[float64]: ...
    @afy.setter
    def afy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bpfy(self) -> NDArray[float64]: ...
    @bpfy.setter
    def bpfy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bmfy(self) -> NDArray[float64]: ...
    @bmfy.setter
    def bmfy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def sfy(self) -> NDArray[float64]: ...
    @sfy.setter
    def sfy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def agy(self) -> NDArray[float64]: ...
    @agy.setter
    def agy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bpgy(self) -> NDArray[float64]: ...
    @bpgy.setter
    def bpgy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bmgy(self) -> NDArray[float64]: ...
    @bmgy.setter
    def bmgy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def sgy(self) -> NDArray[float64]: ...
    @sgy.setter
    def sgy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def afz(self) -> NDArray[float64]: ...
    @afz.setter
    def afz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bpfz(self) -> NDArray[float64]: ...
    @bpfz.setter
    def bpfz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bmfz(self) -> NDArray[float64]: ...
    @bmfz.setter
    def bmfz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def sfz(self) -> NDArray[float64]: ...
    @sfz.setter
    def sfz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def agz(self) -> NDArray[float64]: ...
    @agz.setter
    def agz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bpgz(self) -> NDArray[float64]: ...
    @bpgz.setter
    def bpgz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def bmgz(self) -> NDArray[float64]: ...
    @bmgz.setter
    def bmgz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def sgz(self) -> NDArray[float64]: ...
    @sgz.setter
    def sgz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def xcoefs(self) -> NDArray[float64]: ...
    @xcoefs.setter
    def xcoefs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """coefficients of finite-difference stencil in x"""
        ...
    @property
    def ycoefs(self) -> NDArray[float64]: ...
    @ycoefs.setter
    def ycoefs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """coefficients of finite-difference stencil in x"""
        ...
    @property
    def zcoefs(self) -> NDArray[float64]: ...
    @zcoefs.setter
    def zcoefs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """coefficients of finite-difference stencil in x"""
        ...

def EM3D_YEEFIELDtype() -> _Forthon_EM3D_YEEFIELDtype:
    """Creates a new instance of fortran derived type EM3D_YEEFIELDtype"""
    ...
@type_check_only
class _Forthon_EM3D_YEEFIELDtype(ForthonObject):
    """
    Forthon derived type of instances made by the `EM3D_YEEFIELDtype()` constructor.
    This class is for type checking only.
    """
    fieldtype: int
    stencil: int
    """0 = Yee; 1 = Yee-enlarged (Karkkainen) on EF,B; 2 = Yee-enlarged (Karkkainen) on E,F"""
    spectral: int
    circ_m: int
    """max number of azimuthal modes"""
    l_nodalgrid: int
    """specifies whether FDTD calculation is on nodal (true) or staggerd (false) grid"""
    l_nodecentered: int
    """specifies whether field data have been gathered at nodes (when computing with staggered 'Yee' grid)"""
    l_macroscopic: int
    sigma_method: int
    """Method of integration: 0-Lax Wendroff, 1-Backward Eularian, 2-Semi-analytic"""
    nx: int
    """nb of mesh cells of grid interior in the x direction"""
    ny: int
    """nb of mesh cells of grid interior in the y direction"""
    nz: int
    """nb of mesh cells of grid interior in the z direction"""
    nxs: int
    """nb of mesh cells of grid interior in the x direction for conductivity array"""
    nys: int
    """nb of mesh cells of grid interior in the y direction for conductivity array"""
    nzs: int
    """nb of mesh cells of grid interior in the z direction for conductivity array"""
    nxguard: int
    """nb of guard cells in the x direction"""
    nyguard: int
    """nb of guard cells in the y direction"""
    nzguard: int
    """nb of guard cells in the z direction"""
    nxes: int
    nyes: int
    nzes: int
    nxbs: int
    nybs: int
    nzbs: int
    ixmin: int
    """position of first node of grid interior in the x direction (FORTRAN indexing)"""
    iymin: int
    """position of first node of grid interior in the y direction (FORTRAN indexing)"""
    izmin: int
    """position of first node of grid interior in the z direction (FORTRAN indexing)"""
    ixmax: int
    """position of last node of grid interior in the x direction (FORTRAN indexing)"""
    iymax: int
    """position of last node of grid interior in the y direction (FORTRAN indexing)"""
    izmax: int
    """position of last node of grid interior in the z direction (FORTRAN indexing)"""
    ixming: int
    """position of first node of entire grid (interior+guard nodes) in the x direction (FORTRAN indexing)"""
    iyming: int
    """position of first node of entire grid (interior+guard nodes) in the y direction (FORTRAN indexing)"""
    izming: int
    """position of first node of entire grid (interior+guard nodes) in the z direction (FORTRAN indexing)"""
    ixmaxg: int
    """position of last node of entire grid (interior+guard nodes) in the x direction (FORTRAN indexing)"""
    iymaxg: int
    """position of last node of entire grid (interior+guard nodes) in the y direction (FORTRAN indexing)"""
    izmaxg: int
    """position of last node of entire grid (interior+guard nodes) in the z direction (FORTRAN indexing)"""
    jxmin: int
    """position of first node of grid interior in the x direction (Python indexing)"""
    jymin: int
    """position of first node of grid interior in the y direction (Python indexing)"""
    jzmin: int
    """position of first node of grid interior in the z direction (Python indexing)"""
    jxmax: int
    """position of last node of grid interior in the x direction (Python indexing)"""
    jymax: int
    """position of last node of grid interior in the y direction (Python indexing)"""
    jzmax: int
    """position of last node of grid interior in the z direction (Python indexing)"""
    jxming: int
    """position of first node of entire grid (interior+guard nodes) in the x direction (Python indexing)"""
    jyming: int
    """position of first node of entire grid (interior+guard nodes) in the y direction (Python indexing)"""
    jzming: int
    """position of first node of entire grid (interior+guard nodes) in the z direction (Python indexing)"""
    jxmaxg: int
    """position of last node of entire grid (interior+guard nodes) in the x direction (Python indexing)"""
    jymaxg: int
    """position of last node of entire grid (interior+guard nodes) in the y direction (Python indexing)"""
    jzmaxg: int
    """position of last node of entire grid (interior+guard nodes) in the z direction (Python indexing)"""
    nxp: int
    nyp: int
    nzp: int
    nxdamp: int
    nydamp: int
    nzdamp: int
    nxpnext: int
    nypnext: int
    nzpnext: int
    nxr: int
    nyr: int
    nzr: int
    nxf: int
    nyf: int
    nzf: int
    nxg: int
    nyg: int
    nzg: int
    nxpo: int
    nypo: int
    nzpo: int
    nxmp: int
    nymp: int
    nzmp: int
    nxdrho: int
    nydrho: int
    nzdrho: int
    nxdrhoguard: int
    nydrhoguard: int
    nzdrhoguard: int
    ntimes: int
    nconds: int
    nxcond: int
    nycond: int
    nzcond: int
    xmin: float
    ymin: float
    zmin: float
    xmax: float
    ymax: float
    zmax: float
    dx: float
    dy: float
    dz: float
    dxi: float
    dyi: float
    dzi: float
    clight: float
    mu0: float
    theta_damp: float
    l_1dz: int
    l_2dxz: int
    l_2drz: int
    sigmae: float
    """coefficient for extended solver"""
    sigmab: float
    """coefficient for extended solver"""
    norderx: int
    """order of finite-difference approximation in x"""
    nordery: int
    """order of finite-difference approximation in y"""
    norderz: int
    """order of finite-difference approximation in z"""
    alphax: float
    """7./12."""
    betaxy: float
    """1./12."""
    betaxz: float
    """1./12."""
    gammax: float
    """1./48."""
    alphay: float
    """7./12."""
    betayx: float
    """1./12."""
    betayz: float
    """1./12."""
    gammay: float
    """1./48."""
    alphaz: float
    """7./12."""
    betazx: float
    """1./12."""
    betazy: float
    """1./12."""
    gammaz: float
    """1./48."""
    deltaz: float
    """for the lehe solver"""
    @property
    def Ex(self) -> NDArray[float64]: ...
    @Ex.setter
    def Ex(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Ey(self) -> NDArray[float64]: ...
    @Ey.setter
    def Ey(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Ez(self) -> NDArray[float64]: ...
    @Ez.setter
    def Ez(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Bx(self) -> NDArray[float64]: ...
    @Bx.setter
    def Bx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def By(self) -> NDArray[float64]: ...
    @By.setter
    def By(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Bz(self) -> NDArray[float64]: ...
    @Bz.setter
    def Bz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Sigmax(self) -> NDArray[float64]: ...
    @Sigmax.setter
    def Sigmax(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """conductivity at Ex grid location"""
        ...
    @property
    def Sigmay(self) -> NDArray[float64]: ...
    @Sigmay.setter
    def Sigmay(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """conductivity at Ey grid location"""
        ...
    @property
    def Sigmaz(self) -> NDArray[float64]: ...
    @Sigmaz.setter
    def Sigmaz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """conductivity at Ez grid location"""
        ...
    @property
    def Epsix(self) -> NDArray[float64]: ...
    @Epsix.setter
    def Epsix(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """permittivity at Ex grid location"""
        ...
    @property
    def Epsiy(self) -> NDArray[float64]: ...
    @Epsiy.setter
    def Epsiy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """permittivity at Ey grid location"""
        ...
    @property
    def Epsiz(self) -> NDArray[float64]: ...
    @Epsiz.setter
    def Epsiz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """permittivity at Ez grid location"""
        ...
    @property
    def Mux(self) -> NDArray[float64]: ...
    @Mux.setter
    def Mux(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """permeability at Ex grid location"""
        ...
    @property
    def Muy(self) -> NDArray[float64]: ...
    @Muy.setter
    def Muy(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """permeability at Ey grid location"""
        ...
    @property
    def Muz(self) -> NDArray[float64]: ...
    @Muz.setter
    def Muz(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """permeability at Ez grid location"""
        ...
    @property
    def Exp(self) -> NDArray[float64]: ...
    @Exp.setter
    def Exp(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Eyp(self) -> NDArray[float64]: ...
    @Eyp.setter
    def Eyp(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Ezp(self) -> NDArray[float64]: ...
    @Ezp.setter
    def Ezp(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Bxp(self) -> NDArray[float64]: ...
    @Bxp.setter
    def Bxp(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Byp(self) -> NDArray[float64]: ...
    @Byp.setter
    def Byp(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Bzp(self) -> NDArray[float64]: ...
    @Bzp.setter
    def Bzp(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Expnext(self) -> NDArray[float64]: ...
    @Expnext.setter
    def Expnext(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Eypnext(self) -> NDArray[float64]: ...
    @Eypnext.setter
    def Eypnext(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Ezpnext(self) -> NDArray[float64]: ...
    @Ezpnext.setter
    def Ezpnext(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Bxpnext(self) -> NDArray[float64]: ...
    @Bxpnext.setter
    def Bxpnext(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Bypnext(self) -> NDArray[float64]: ...
    @Bypnext.setter
    def Bypnext(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Bzpnext(self) -> NDArray[float64]: ...
    @Bzpnext.setter
    def Bzpnext(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def F(self) -> NDArray[float64]: ...
    @F.setter
    def F(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def G(self) -> NDArray[float64]: ...
    @G.setter
    def G(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Rho(self) -> NDArray[float64]: ...
    @Rho.setter
    def Rho(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Rhoold(self) -> NDArray[float64]: ...
    @Rhoold.setter
    def Rhoold(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Rhoarray(self) -> NDArray[float64]: ...
    @Rhoarray.setter
    def Rhoarray(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Rhoold_local(self) -> NDArray[float64]: ...
    @Rhoold_local.setter
    def Rhoold_local(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Jx(self) -> NDArray[float64]: ...
    @Jx.setter
    def Jx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Jy(self) -> NDArray[float64]: ...
    @Jy.setter
    def Jy(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Jz(self) -> NDArray[float64]: ...
    @Jz.setter
    def Jz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Jxarray(self) -> NDArray[float64]: ...
    @Jxarray.setter
    def Jxarray(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Jyarray(self) -> NDArray[float64]: ...
    @Jyarray.setter
    def Jyarray(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Jzarray(self) -> NDArray[float64]: ...
    @Jzarray.setter
    def Jzarray(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def incond(self) -> NDArray[int64]: ...
    @incond.setter
    def incond(self, value: _ArrayLikeInt_co) -> None: ... # type: ignore
    @property
    def Ex_circ(self) -> NDArray[complex128]: ...
    @Ex_circ.setter
    def Ex_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def Ey_circ(self) -> NDArray[complex128]: ...
    @Ey_circ.setter
    def Ey_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def Ez_circ(self) -> NDArray[complex128]: ...
    @Ez_circ.setter
    def Ez_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def Bx_circ(self) -> NDArray[complex128]: ...
    @Bx_circ.setter
    def Bx_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def By_circ(self) -> NDArray[complex128]: ...
    @By_circ.setter
    def By_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def Bz_circ(self) -> NDArray[complex128]: ...
    @Bz_circ.setter
    def Bz_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def Exp_circ(self) -> NDArray[complex128]: ...
    @Exp_circ.setter
    def Exp_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def Eyp_circ(self) -> NDArray[complex128]: ...
    @Eyp_circ.setter
    def Eyp_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def Ezp_circ(self) -> NDArray[complex128]: ...
    @Ezp_circ.setter
    def Ezp_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def Bxp_circ(self) -> NDArray[complex128]: ...
    @Bxp_circ.setter
    def Bxp_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def Byp_circ(self) -> NDArray[complex128]: ...
    @Byp_circ.setter
    def Byp_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def Bzp_circ(self) -> NDArray[complex128]: ...
    @Bzp_circ.setter
    def Bzp_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def F_circ(self) -> NDArray[complex128]: ...
    @F_circ.setter
    def F_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def Rho_circ(self) -> NDArray[complex128]: ...
    @Rho_circ.setter
    def Rho_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def Rhoarray_circ(self) -> NDArray[complex128]: ...
    @Rhoarray_circ.setter
    def Rhoarray_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def Jx_circ(self) -> NDArray[complex128]: ...
    @Jx_circ.setter
    def Jx_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def Jy_circ(self) -> NDArray[complex128]: ...
    @Jy_circ.setter
    def Jy_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def Jz_circ(self) -> NDArray[complex128]: ...
    @Jz_circ.setter
    def Jz_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def Jarray_circ(self) -> NDArray[complex128]: ...
    @Jarray_circ.setter
    def Jarray_circ(self, value: _ArrayLikeComplex_co) -> None: ... # type: ignore
    @property
    def Ax(self) -> NDArray[float64]: ...
    @Ax.setter
    def Ax(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Ay(self) -> NDArray[float64]: ...
    @Ay.setter
    def Ay(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Az(self) -> NDArray[float64]: ...
    @Az.setter
    def Az(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Phi(self) -> NDArray[float64]: ...
    @Phi.setter
    def Phi(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Mp(self) -> NDArray[float64]: ...
    @Mp.setter
    def Mp(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Exold(self) -> NDArray[float64]: ...
    @Exold.setter
    def Exold(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Eyold(self) -> NDArray[float64]: ...
    @Eyold.setter
    def Eyold(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Ezold(self) -> NDArray[float64]: ...
    @Ezold.setter
    def Ezold(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Exbar(self) -> NDArray[float64]: ...
    @Exbar.setter
    def Exbar(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Eybar(self) -> NDArray[float64]: ...
    @Eybar.setter
    def Eybar(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Ezbar(self) -> NDArray[float64]: ...
    @Ezbar.setter
    def Ezbar(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Excp(self) -> NDArray[float64]: ...
    @Excp.setter
    def Excp(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Eycp(self) -> NDArray[float64]: ...
    @Eycp.setter
    def Eycp(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def Ezcp(self) -> NDArray[float64]: ...
    @Ezcp.setter
    def Ezcp(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def dmaskx(self) -> NDArray[float64]: ...
    @dmaskx.setter
    def dmaskx(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def dmasky(self) -> NDArray[float64]: ...
    @dmasky.setter
    def dmasky(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def dmaskz(self) -> NDArray[float64]: ...
    @dmaskz.setter
    def dmaskz(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def ex_stencil(self) -> NDArray[float64]: ...
    @ex_stencil.setter
    def ex_stencil(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def by_stencil(self) -> NDArray[float64]: ...
    @by_stencil.setter
    def by_stencil(self, value: _ArrayLikeFloat_co) -> None: ... # type: ignore
    @property
    def xcoefs(self) -> NDArray[float64]: ...
    @xcoefs.setter
    def xcoefs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """coefficients of finite-difference stencil in x"""
        ...
    @property
    def ycoefs(self) -> NDArray[float64]: ...
    @ycoefs.setter
    def ycoefs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """coefficients of finite-difference stencil in x"""
        ...
    @property
    def zcoefs(self) -> NDArray[float64]: ...
    @zcoefs.setter
    def zcoefs(self, value: _ArrayLikeFloat_co) -> None: # type: ignore
        """coefficients of finite-difference stencil in x"""
        ...

def EM3D_FIELDtype() -> _Forthon_EM3D_FIELDtype:
    """Creates a new instance of fortran derived type EM3D_FIELDtype"""
    ...
@type_check_only
class _Forthon_EM3D_FIELDtype(ForthonObject):
    """
    Forthon derived type of instances made by the `EM3D_FIELDtype()` constructor.
    This class is for type checking only.
    """
    fieldtype: int
    yf: _Forthon_EM3D_YEEFIELDtype
    syf: _Forthon_EM3D_SPLITYEEFIELDtype
    proc: int
    xl: _Forthon_EM3D_FIELDtype
    xr: _Forthon_EM3D_FIELDtype
    yl: _Forthon_EM3D_FIELDtype
    yr: _Forthon_EM3D_FIELDtype
    zl: _Forthon_EM3D_FIELDtype
    zr: _Forthon_EM3D_FIELDtype

def EM3D_BLOCKtype() -> _Forthon_EM3D_BLOCKtype:
    """Creates a new instance of fortran derived type EM3D_BLOCKtype"""
    ...
@type_check_only
class _Forthon_EM3D_BLOCKtype(ForthonObject):
    """
    Forthon derived type of instances made by the `EM3D_BLOCKtype()` constructor.
    This class is for type checking only.
    """
    nx: int
    ny: int
    nz: int
    nxguard: int
    nyguard: int
    nzguard: int
    nbndx: int
    nbndy: int
    nbndz: int
    xmin: float
    ymin: float
    zmin: float
    xmax: float
    ymax: float
    zmax: float
    dx: float
    dy: float
    dz: float
    dxi: float
    dyi: float
    dzi: float
    xlbnd: int
    xrbnd: int
    ylbnd: int
    yrbnd: int
    zlbnd: int
    zrbnd: int
    core: _Forthon_EM3D_FIELDtype
    sidexl: _Forthon_EM3D_FIELDtype
    sidexr: _Forthon_EM3D_FIELDtype
    sideyl: _Forthon_EM3D_FIELDtype
    sideyr: _Forthon_EM3D_FIELDtype
    sidezl: _Forthon_EM3D_FIELDtype
    sidezr: _Forthon_EM3D_FIELDtype
    edgexlyl: _Forthon_EM3D_FIELDtype
    edgexryl: _Forthon_EM3D_FIELDtype
    edgexlyr: _Forthon_EM3D_FIELDtype
    edgexryr: _Forthon_EM3D_FIELDtype
    edgexlzl: _Forthon_EM3D_FIELDtype
    edgexlzr: _Forthon_EM3D_FIELDtype
    edgexrzl: _Forthon_EM3D_FIELDtype
    edgexrzr: _Forthon_EM3D_FIELDtype
    edgeylzl: _Forthon_EM3D_FIELDtype
    edgeyrzl: _Forthon_EM3D_FIELDtype
    edgeylzr: _Forthon_EM3D_FIELDtype
    edgeyrzr: _Forthon_EM3D_FIELDtype
    cornerxlylzl: _Forthon_EM3D_FIELDtype
    cornerxrylzl: _Forthon_EM3D_FIELDtype
    cornerxlyrzl: _Forthon_EM3D_FIELDtype
    cornerxryrzl: _Forthon_EM3D_FIELDtype
    cornerxlylzr: _Forthon_EM3D_FIELDtype
    cornerxrylzr: _Forthon_EM3D_FIELDtype
    cornerxlyrzr: _Forthon_EM3D_FIELDtype
    cornerxryrzr: _Forthon_EM3D_FIELDtype

@type_check_only
class _Forthon_em3d(ForthonObject):
    """
    Forthon type of the singleton object `em3d`.
    This class is for type checking only.
    """
    pml_user: int
    pml: int
    pml_sadjusted: int
    apml_exponential: int
    apml_hybrid: int
    apml_ssa: int
    apml_lwa: int
    l_pml_cummer: int
    s_max_init: float
    s_max_x: float
    s_max_y: float
    s_delta: float
    sb_coef: float
    nn: float
    bnd_cond: int
    alphax: float
    """7./12."""
    betaxy: float
    """1./12."""
    betaxz: float
    """1./12."""
    gammax: float
    """1./48."""
    alphay: float
    """7./12."""
    betayx: float
    """1./12."""
    betayz: float
    """1./12."""
    gammay: float
    """1./48."""
    alphaz: float
    """7./12."""
    betazx: float
    """1./12."""
    betazy: float
    """1./12."""
    gammaz: float
    """1./48."""
    deltaz: float
    """for the lehe solver"""
    l_onegrid: int
    l_elaser_out_plane: int
    l_moving_window: int
    l_noinputfield: int
    l_copyfields: int
    l_smoothdensity: int
    ntamp_apr: int
    rap: int
    ndelta_t: int
    nxpatch: int
    nypatch: int
    ixpatch: int
    iypatch: int
    ntamp_scatter: int
    ntamp_gather: int
    transition_zone: float
    """length of zone for linear transition from coarse to fine force (in coarse cell units)"""
    tmin_moving_main_window: float
    otherproc: int
    otherblock: int
