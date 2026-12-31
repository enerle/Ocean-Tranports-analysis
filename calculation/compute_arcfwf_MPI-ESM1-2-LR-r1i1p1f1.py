import warnings
warnings.filterwarnings('ignore')
import xesmf as xe
import matplotlib.pyplot as plt
import xarray as xa
import numpy as np
from StraitFlux import masterscript_line as master
from StraitFlux import masterscript_cross as master2

path_data='/nobackup/accmls1/proj/optimesm/sm_renna/Data/TIPMIP/dkrz/'

mod='MPI-ESM1-2-LR'
rmem='r1i1p1f1'

#for exp in ['esm-piControl','esm-up2p0','esm-up2p0-gwl2p0','esm-up2p0-gwl4p0','esm-up2p0-gwl2p0-50y-dn2p0','esm-up2p0-gwl4p0-50y-dn2p0']:
for exp in ['esm-up2p0-gwl2p0','esm-up2p0-gwl4p0','esm-up2p0-gwl2p0-50y-dn2p0','esm-up2p0-gwl4p0-50y-dn2p0']:
    if exp=='esm-piControl':
        yrs = [f"{y}01-{y+19}12" for y in range(1850, 2149, 20)]
    elif exp=='esm-up2p0':
        yrs = [f"{y}01-{y+19}12" for y in range(1850, 2099, 20)]
    elif exp=='esm-up2p0-gwl2p0':
        yrs = [f"{y}01-{y+19}12" for y in range(1950, 2229, 20)]
    elif exp=='esm-up2p0-gwl4p0':
        yrs = [f"{y}01-{y+19}12" for y in range(2066, 2265, 20)]
    elif exp=='esm-up2p0-gwl2p0-50y-dn2p0':
        yrs = [f"{y}01-{y+19}12" for y in range(2000, 2259, 20)]
    elif exp=='esm-up2p0-gwl4p0-50y-dn2p0':
        yrs = [f"{y}01-{y+19}12" for y in range(2116, 2175, 20)]

    for yy in yrs:
        yy1=str(yy[0:4])
        yy2=str(yy[7:11])
        tt1=yy1+'-01'
        tt2=yy2+'-12'
        yyyy=str(yy)

        model=mod+'_'+exp

        path='Data/'+mod+'/'+rmem+'/'+exp+'/'

        ft=path_data+'/'+mod+'/'+'thetao'+'/thetao_Omon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + ft)
        fs=path_data+'/'+mod+'/'+'so'+'/so_Omon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fs)
        fu=path_data+'/'+mod+'/'+'uo'+'/uo_Omon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fu)
        fv=path_data+'/'+mod+'/'+'vo'+'/vo_Omon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fv)
        fz=path_data+'/thkcello/thkcello_MPI-ESM1-2-LR.nc'
        print('ls ' + fz)
        fsiu=path_data+'/'+mod+'/'+'siu'+'/siu_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsiu)
        fsiv=path_data+'/'+mod+'/'+'siv'+'/siv_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsiv)
        fsic=path_data+'/'+mod+'/'+'siconc'+'/siconc_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsic)
        fsit=path_data+'/'+mod+'/'+'sithick'+'/sithick_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsit)

        for strait in ['Fram','Davis']:
            #transv = master.transports('volume',strait,model,tt1,tt2,fu,fv,ft,fz,path_save=path,path_indices=path,path_mesh=path,Arakawa='Arakawa-C')
            #transs = master.transports('salt',strait,model,tt1,tt2,fu,fv,ft,fz,file_s=fs,path_save=path,path_indices=path,path_mesh=path,Arakawa='Arakawa-C')
            transi = master.transports('ice',strait,model,tt1,tt2,fsiu,fsiv,ft,fz,file_sic=fsic,file_sit=fsit,path_save=path,path_indices=path,path_mesh=path,Arakawa='Arakawa-C')




##computation of trans mass and salt have to be done later..problem with data
""" 
ls /nobackup/accmls1/proj/rossby/users/sm_renna/OptimESM/Data/TIPMIP/dkrz/MPI-ESM1-2-LR/uo/uo_Omon_MPI-ESM1-2-LR_esm-piControl_r1i1p1f1_gn_187001-188912.nc
ls /nobackup/accmls1/proj/rossby/users/sm_renna/OptimESM/Data/TIPMIP/dkrz/MPI-ESM1-2-LR/vo/vo_Omon_MPI-ESM1-2-LR_esm-piControl_r1i1p1f1_gn_187001-188912.nc
ls /nobackup/accmls1/proj/rossby/users/sm_renna/OptimESM/Data/TIPMIP/dkrz/thkcello/thkcello_MPI-ESM1-2-LR.nc
ls /nobackup/accmls1/proj/rossby/users/sm_renna/OptimESM/Data/TIPMIP/dkrz/MPI-ESM1-2-LR/siu/siu_SImon_MPI-ESM1-2-LR_esm-piControl_r1i1p1f1_gn_187001-188912.nc
ls /nobackup/accmls1/proj/rossby/users/sm_renna/OptimESM/Data/TIPMIP/dkrz/MPI-ESM1-2-LR/siv/siv_SImon_MPI-ESM1-2-LR_esm-piControl_r1i1p1f1_gn_187001-188912.nc
ls /nobackup/accmls1/proj/rossby/users/sm_renna/OptimESM/Data/TIPMIP/dkrz/MPI-ESM1-2-LR/siconc/siconc_SImon_MPI-ESM1-2-LR_esm-piControl_r1i1p1f1_gn_187001-188912.nc
ls /nobackup/accmls1/proj/rossby/users/sm_renna/OptimESM/Data/TIPMIP/dkrz/MPI-ESM1-2-LR/sithick/sithick_SImon_MPI-ESM1-2-LR_esm-piControl_r1i1p1f1_gn_187001-188912.nc
read and load files for mesh calculation
[########################################] | 100% Completed | 100.96 ms
[########################################] | 100% Completed | 201.03 ms
read t, u and v fields
load t, u and v fields
[########################################] | 100% Completed | 26.14 s
[########################################] | 100% Completed | 33.65 s
[########################################] | 100% Completed | 12.00 s
[########################################] | 100% Completed | 101.72 ms
calc dz at cell faces
100%|█████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 23/23 [00:00<00:00, 16915.48it/s]
100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 10/10 [00:00<00:00, 9122.02it/s]
 ...calculating transport
calc u
Traceback (most recent call last):
  File "/nobackup/accmls1/proj/rossby/users/sm_renna/OptimESM/StraitFlux/compute_arcfwf_MPI-ESM1-2-LR-r1i1p1f1.py", line 60, in <module>
    transv = master.transports('volume',strait,model,tt1,tt2,fu,fv,ft,fz,path_save=path,path_indices=path,path_mesh=path,Arakawa='Arakawa-C')
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/sm_renna/.conda/envs/sflux/lib/python3.11/site-packages/StraitFlux/masterscript_line.py", line 303, in transports
    udata=udata*mu2.dyu.values*dzu3.values
          ~~~~~~~~~~~~~~~~~~~~^~~~~~~~~~~~
  File "/home/sm_renna/.conda/envs/sflux/lib/python3.11/site-packages/xarray/core/_typed_ops.py", line 552, in __mul__
    return self._binary_op(other, operator.mul)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/sm_renna/.conda/envs/sflux/lib/python3.11/site-packages/xarray/core/dataarray.py", line 4918, in _binary_op
    f(self.variable, other_variable_or_arraylike)
  File "/home/sm_renna/.conda/envs/sflux/lib/python3.11/site-packages/xarray/core/_typed_ops.py", line 935, in __mul__
    return self._binary_op(other, operator.mul)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/sm_renna/.conda/envs/sflux/lib/python3.11/site-packages/xarray/core/variable.py", line 2464, in _binary_op
    f(self_data, other_data) if not reflexive else f(other_data, self_data)
    ^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: operands could not be broadcast together with shapes (240,40,24,11) (0,40,24,11) 
(sflux) [sm_renna@freja1 StraitFlux]$ 
"""
