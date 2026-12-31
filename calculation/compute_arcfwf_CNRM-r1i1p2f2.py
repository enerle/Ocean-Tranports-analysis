import warnings
warnings.filterwarnings('ignore')
import xesmf as xe
import matplotlib.pyplot as plt
import xarray as xa
import numpy as np
from StraitFlux import masterscript_line as master
from StraitFlux import masterscript_cross as master2

path_data='/nobackup/accmls1/proj/rossby/users/sm_renna/OptimESM/Data/TIPMIP/'

mod='CNRM-ESM2-1'
rmem='r1i1p2f2'

for exp in ['02Kpd-20','02Kpd-40']: 
    if exp=='esm-piControl':
        yrs=['191801-224912']
    elif exp=='02Kpd':
        yrs=['185001-187412','187501-189912','190001-190912','191001-191912','192001-192012','192201-194612','194701-197112','197201-199612','199701-202112','202201-204612','204701-207112','207201-209612','209701-212112','212201-214912']
    elif exp=='02Kpd-20':
        yrs=['194901-197312','197401-199812','199901-202312','202401-204812','204901-207312','207401-209812','209901-212312','212401-212512','212701-215112','215201-217612','217701-220112','220201-221112','221201-221612','221801-224212','224301-224812']
    elif exp=='02Kpd-40':
        yrs=['204401-206812','206901-209312','209401-211812','211901-214312','214401-216812','216901-219312','219401-221812','221901-224312','224401-226812','226901-227812','227901-228812','228901-229012','229101-229212','229401-231812','231901-234312']
    elif exp=='esm-up2p0-gwl2p0-50y-dn2p0':
        yrs=['199801-209712','209801-211212']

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
        fz=path_data+'thkcello/thkcello_Omon_CNRM-ESM2-1_gn.nc'
        print('ls ' + fz)
        """
        fsiu=path_data+'siu/'+mod+'/'+rmem+'/gn/siu_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsiu)
        fsiv=path_data+'siv/'+mod+'/'+rmem+'/gn/siv_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsiv)
        fsic=path_data+'siconc/'+mod+'/'+rmem+'/gn/siconc_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsic)
        fsit=path_data+'sithick/'+mod+'/'+rmem+'/gn/sithick_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsit)
        """
        for strait in ['Fram','Davis']:
            transv = master.transports('volume',strait,model,tt1,tt2,fu,fv,ft,fz,path_save=path,path_indices=path,path_mesh=path)
            transs = master.transports('salt',strait,model,tt1,tt2,fu,fv,ft,fz,file_s=fs,path_save=path,path_indices=path,path_mesh=path)
            #transi = master.transports('ice', strait, model, tt1, tt2, fsiu, fsiv, file_t=fsit, file_z=fz, file_sic=fsic, file_sit=fsit, path_save=path, path_indices=path, path_mesh=path)
