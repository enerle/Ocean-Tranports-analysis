import warnings
warnings.filterwarnings('ignore')
import xesmf as xe
import matplotlib.pyplot as plt
import xarray as xa
import numpy as np
from StraitFlux import masterscript_line as master
from StraitFlux import masterscript_cross as master2

path_data='/nobackup/accmls1/proj/rossby/users/sm_renna/OptimESM/Data/TIPMIP/'

mod='IPSL-CM6-ESMCO2'
rmem='r1i2p3f1'

for exp in ['esm-piControl']:
    if exp=='esm-piControl':
        yrs=['180001-184909','185001-194912','195001-204912','205001-214912','215001-224912','225001-234912']
    elif exp=='esm-up2p0':
        yrs=['185001-194912','195001-204912','205001-214912','215001-224912','225001-234912','235001-243912']
    elif exp=='esm-up2p0-gwl2p0':
        yrs=['195901-205812','205901-215812','215901-225812']
    elif exp=='esm-up2p0-gwl4p0':
        yrs=['208201-218112','218201-228112','228201-238112'] #missing last file thetao...requires to be find
    elif exp=='esm-up2p0-gwl2p0-50y-dn2p0':
        yrs=['200901-210812','210901-214812']
    elif exp=='esm-up2p0-gwl4p0-50y-dn2p0':
        yrs=['213201-223112','223201-233112','233201-238112']

    for yy in yrs:
        yy1=str(yy[0:4])
        yy2=str(yy[7:11])
        tt1=yy1+'-01'
        tt2=yy2+'-12'
        yyyy=str(yy)

        model=mod+'_'+exp

        path='Data/IPSL-CM6-ESMCO2/'+rmem+'/'+exp+'/'

        ft=path_data+'thetao/'+mod+'/'+rmem+'/gn/thetao_Omon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + ft)
        fs=path_data+'so/'+mod+'/'+rmem+'/gn/so_Omon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fs)
        fu=path_data+'uo/'+mod+'/'+rmem+'/gn/uo_Omon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fu)
        fv=path_data+'vo/'+mod+'/'+rmem+'/gn/vo_Omon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fv)
        fz=path_data+'thkcello/thkcello_Odec_IPSL-CM6A-LR_r1i2p3f1_gn.nc'
        print('ls ' + fz)
        fsiu=path_data+'siu/'+mod+'/'+rmem+'/gn/siu_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsiu)
        fsiv=path_data+'siv/'+mod+'/'+rmem+'/gn/siv_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsiv)
        fsic=path_data+'siconc/'+mod+'/'+rmem+'/gn/siconc_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsic)
        fsit=path_data+'sithick/'+mod+'/'+rmem+'/gn/sithick_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsit)
        
        for strait in ['Fram','Davis']:
            transv = master.transports('volume',strait,model,tt1,tt2,fu,fv,ft,fz,path_save=path,path_indices=path,path_mesh=path)
            transs = master.transports('salt',strait,model,tt1,tt2,fu,fv,ft,fz,file_s=fs,path_save=path,path_indices=path,path_mesh=path)
            transi = master.transports('ice',strait,model,tt1,tt2,fsiu,fsiv,ft,fz,file_sic=fsic,file_sit=fsit,path_save=path,path_indices=path,path_mesh=path)


