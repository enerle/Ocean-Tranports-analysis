import warnings
warnings.filterwarnings('ignore')
import xesmf as xe
import matplotlib.pyplot as plt
import xarray as xa
import numpy as np
from StraitFlux import masterscript_line as master
from StraitFlux import masterscript_cross as master2

path_data='/nobackup/accmls1/proj/rossby/users/sm_renna/OptimESM/Data/TIPMIP/'

mod='GFDL-ESM2M'
rmem='r1i1p1f1'

for exp in ['esm-piControl','esm-up2p0','esm-up2p0-gwl2p0','esm-up2p0-gwl4p0','esm-up2p0-gwl2p0-50y-dn2p0','esm-up2p0-gwl4p0-50y-dn2p0']:
    if exp=='esm-piControl':
        yrs=['186101-191012','191101-196012','196101-201012','201101-206012','206101-211012','211101-216012','216101-221012','221101-226012','226101-231012','231101-236012','236101-241012','241101-246012','246101-251012','251101-252112']
    elif exp=='esm-up2p0':
        yrs=['186101-191012','191101-196012','196101-201012','201101-206012','206101-207812']
    elif exp=='esm-up2p0-gwl2p0':
        yrs=['195801-200712','200801-205712','205801-210712','210801-215712','215801-220712','220801-222712']
    elif exp=='esm-up2p0-gwl4p0':
        yrs=['206401-211312','211401-216312','216401-221312','221401-226312','226401-231312','231401-236312','236401-241312','241401-246312','246401-251312','251401-252112']
    elif exp=='esm-up2p0-gwl2p0-50y-dn2p0':
        yrs=['200801-205712','205801-210712','210801-212712']
    elif exp=='esm-up2p0-gwl4p0-50y-dn2p0':
        yrs=['211401-216312','216401-221312','221401-226312','226401-231312','231401-236312','236401-237012']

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
        fz=path_data+'thkcello/thkcello_Omon_GFDL-ESM2M_gn.nc'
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

