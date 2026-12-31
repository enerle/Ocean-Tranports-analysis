import warnings
warnings.filterwarnings('ignore')
import xesmf as xe
import matplotlib.pyplot as plt
import xarray as xa
import numpy as np
from StraitFlux import masterscript_line as master
from StraitFlux import masterscript_cross as master2

path_data='/nobackup/accmls1/proj/rossby/users/sm_renna/OptimESM/Data/TIPMIP/'

mod='CESM2'
rmem='r1i1p1f1'

for exp in ['esm-piControl','esm-up2p0','esm-up2p0-gwl2p0','esm-up2p0-gwl4p0','esm-up2p0-gwl2p0-50y-dn2p0','esm-up2p0-gwl4p0-50y-dn2p0']:
    if exp=='esm-piControl':
        yrs = [f"{y:04d}01-{y+9:04d}12" for y in range(1, 710, 10)]
    elif exp=='esm-up2p0':
        yrs = [f"{y:04d}01-{y+9:04d}12" for y in range(1, 250, 10)]
    elif exp=='esm-up2p0-gwl2p0':
        yrs = [f"{y:04d}01-{y+9:04d}12" for y in range(116, 415, 10)]
    elif exp=='esm-up2p0-gwl4p0':
        yrs = [f"{y:04d}01-{y+9:04d}12" for y in range(231, 530, 10)]
    elif exp=='esm-up2p0-gwl2p0-50y-dn2p0':
        yrs = [f"{y:04d}01-{y+9:04d}12" for y in range(166, 325, 10)]
    elif exp=='esm-up2p0-gwl4p0-50y-dn2p0':
        yrs = [f"{y:04d}01-{y+9:04d}12" for y in range(281, 620, 10)]

    for yy in yrs:
        yy1=str(yy[0:4])
        yy2=str(yy[7:11])
        tt1=yy1+'-01'
        tt2=yy2+'-12'
        yyyy=str(yy)

        model=mod+'_'+exp

        path='Data/'+mod+'/'+rmem+'/'+exp+'/'

        ft=path_data+'thetao/'+mod+'/'+rmem+'/gn/thetao_Omon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + ft)
        fs=path_data+'so/'+mod+'/'+rmem+'/gn/so_Omon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fs)
        fu=path_data+'uo/'+mod+'/'+rmem+'/gn/uo_Omon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fu)
        fv=path_data+'vo/'+mod+'/'+rmem+'/gn/vo_Omon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fv)
        fz=path_data+'thkcello/thkcello_fx_CESM2_r0i0p0.nc'
        print('ls ' + fz)
        fsiu=path_data+'siu/'+mod+'/'+rmem+'/gn/siu_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsiu)
        fsiv=path_data+'siv/'+mod+'/'+rmem+'/gn/siv_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsiv)
        fsic=path_data+'siconc/'+mod+'/'+rmem+'/gn/siconc_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsic)
        fsit=path_data+'sithick/'+mod+'/'+rmem+'/gn/sithick_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsit)

        straits = [("Fram1", {"coords": (78.82, -20.7, 78.82, -1)}),("Fram2",  {"coords": (78.82, -1, 78.82, 12)})]

        for strait, options in straits:
            #vtransbysplit = master.transports_split('volume',strait,model,tt1,tt2,fu,fv,ft,fz,split_by="depth",split_value=1000,file_s=fs,path_save=path,path_indices=path,path_mesh=path,**options)
        #for strait in ['Fram','Davis']:
            transv = master.transports('volume',strait,model,tt1,tt2,fu,fv,ft,fz,path_save=path,path_indices=path,path_mesh=path,**options)
            transs = master.transports('salt',strait,model,tt1,tt2,fu,fv,ft,fz,file_s=fs,path_save=path,path_indices=path,path_mesh=path,**options)
            transi = master.transports('ice',strait,model,tt1,tt2,fsiu,fsiv,ft,fz,file_sic=fsic,file_sit=fsit,path_save=path,path_indices=path,path_mesh=path,**options)
