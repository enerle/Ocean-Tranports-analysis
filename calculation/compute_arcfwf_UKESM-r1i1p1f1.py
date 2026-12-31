import warnings
warnings.filterwarnings('ignore')
import xesmf as xe
import matplotlib.pyplot as plt
import xarray as xa
import numpy as np
from StraitFlux import masterscript_line as master
from StraitFlux import masterscript_cross as master2

path_data='/nobackup/accmls1/proj/rossby/users/sm_renna/OptimESM/Data/TIPMIP/'

#first: conda activate sflux2

mod='UKESM1-2-LL'
rmem='r1i1p1f1'

#for exp in ['esm-piControl','esm-up2p0','esm-up2p0-gwl2p0','esm-up2p0-gwl4p0','esm-up2p0-gwl2p0-50y-dn2p0','esm-up2p0-gwl4p0-50y-dn2p0']:
for exp in ['esm-up2p0-gwl2p0']:
    if exp=='esm-piControl':
        yrs=['210001-214912','215001-219912','220001-224912','225001-229912','230001-234912','235001-239912','240001-244912','245001-249912','250001-250012']
    elif exp=='esm-up2p0':
        yrs=['185001-189912','190001-194912','195001-199912','200001-204912','205001-209912','210001-213912']
    elif exp=='esm-up2p0-gwl2p0':
        #yrs=['194401-194912','195001-199912','200001-204912'] #done
        yrs=['234401-234912','235001-239912','240001-244412']
        #missing all SImon data: '205001-209912','210001-214912','215001-219912','220001-224912','225001-229912','230001-234312']
    elif exp=='esm-up2p0-gwl4p0':
        yrs=['204401-204912','205001-209912','210001-214912','215001-219912','220001-224912','225001-229912','230001-234312','234401-234912','235001-239912','240001-244912','245001-249912','250001-254412']
    elif exp=='esm-up2p0-gwl2p0-50y-dn2p0':
        yrs=['199401-199912','200001-204912','205001-206412','206501-209912','210001-212712']
    elif exp=='esm-up2p0-gwl4p0-50y-dn2p0':
        yrs=['209501-209912','210001-214912','215001-219912','220001-221512','221601-224912','225001-228412','228501-229912','230001-234212']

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
        fz=path_data+'thkcello/thkcello_Omon_UKESM1-1-LL_gn.nc'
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
            #transv = master.transports('volume',strait,model,tt1,tt2,fu,fv,ft,fz,path_save=path,path_indices=path,path_mesh=path)
            #transs = master.transports('salt',strait,model,tt1,tt2,fu,fv,ft,fz,file_s=fs,path_save=path,path_indices=path,path_mesh=path)
            transi = master.transports('ice',strait,model,tt1,tt2,fsiu,fsiv,ft,fz,file_sic=fsic,file_sit=fsit,path_save=path,path_indices=path,path_mesh=path)

