import warnings
warnings.filterwarnings('ignore')
import xesmf as xe
import matplotlib.pyplot as plt
import xarray as xa
import numpy as np
from StraitFlux import masterscript_line as master
from StraitFlux import masterscript_cross as master2

path_data='/nobackup/accmls1/proj/rossby/users/sm_renna/OptimESM/Data/TIPMIP/'

mod='EC-Earth3-ESM-1'
rmem='r1i1p1f1'

for exp in ['esm-piControl','esm-up2p0','esm-up2p0-gwl2p0','esm-up2p0-gwl4p0','esm-up2p0-gwl2p0-50y-dn2p0','esm-up2p0-gwl4p0-50y-dn2p0']:
    if exp=='esm-piControl':
        yrs = [f"{y}01-{y}12" for y in range(1850, 2451)]
    elif exp=='esm-up2p0':
        yrs = [f"{y}01-{y}12" for y in range(1850, 2199)]
    elif exp=='esm-up2p0-gwl2p0':
        yrs = [f"{y}01-{y}12" for y in range(1951, 2450)]
    elif exp=='esm-up2p0-gwl4p0':
        yrs = [f"{y}01-{y}12" for y in range(2051, 2550)]
    elif exp=='esm-up2p0-gwl2p0-50y-dn2p0':
        yrs = [f"{y}01-{y}12" for y in range(2001, 2120)]
    elif exp=='esm-up2p0-gwl4p0-50y-dn2p0':
        yrs = [f"{y}01-{y}12" for y in range(2101, 2320)]

    for yy in yrs:
        yy1=str(yy[0:4])
        yy2=str(yy[7:11])
        tt1=yy1+'-01'
        tt2=yy2+'-12'
        yyyy=str(yy)

        model=mod+'_'+exp

        path='Data/'+mod+'/'+rmem+'/'+exp+'/'

        ft=path_data+'thetao/'+mod+'/'+rmem+'/gn/thetao_OPmonLev_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + ft)
        fs=path_data+'so/'+mod+'/'+rmem+'/gn/so_OPmonLev_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fs)
        fu=path_data+'uo/'+mod+'/'+rmem+'/gn/uo_OPmonLev_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fu)
        fv=path_data+'vo/'+mod+'/'+rmem+'/gn/vo_OPmonLev_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fv)
        fz=path_data+'thkcello/thkcello_Omon_EC-Earth3-Veg_gn.nc'
        print('ls ' + fz)
        #fsiu=path_data+'siu/'+mod+'/'+rmem+'/gn/siu_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        #print('ls ' + fsiu)
        #fsiv=path_data+'siv/'+mod+'/'+rmem+'/gn/siv_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        #print('ls ' + fsiv)
        #fsic=path_data+'siconc/'+mod+'/'+rmem+'/gn/siconc_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        #print('ls ' + fsic)
        #fsit=path_data+'sithick/'+mod+'/'+rmem+'/gn/sithick_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        #print('ls ' + fsit)
        
        for strait in ['Fram','Davis']:
            transv = master.transports('volume',strait,model,tt1,tt2,fu,fv,ft,fz,path_save=path,path_indices=path,path_mesh=path)
            #transs = master.transports('salt',strait,model,tt1,tt2,fu,fv,ft,fz,file_s=fs,path_save=path,path_indices=path,path_mesh=path)
            #transi = master.transports('ice',strait,model,tt1,tt2,fsiu,fsiv,ft,fz,file_sic=fsic,file_sit=fsit,path_save=path,path_indices=path,path_mesh=path)

