import warnings
warnings.filterwarnings('ignore')
import xesmf as xe
import matplotlib.pyplot as plt
import xarray as xa
import numpy as np
from StraitFlux import masterscript_line as master
from StraitFlux import masterscript_cross as master2

path_data='/nobackup/accmls1/proj/rossby/users/sm_renna/OptimESM/Data/TIPMIP/'

mod='NorESM2-LM'
rmem='r1i1p1f1'

for exp in ['esm-piControl','esm-up2p0','esm-up2p0-swl2p0','esm-up2p0-swl4p0','esm-up2p0-swl2p0-50y-dn2p0','esm-up2p0-swl4p0-50y-dn2p0']:
    if exp=='esm-piControl':
        yrs=['185101-186012','186101-187012','187101-188012','188101-189012','189101-190012','190101-191012','191101-192012','192101-193012','193101-194012','194101-195012','195101-196012','196101-197012','197101-198012','198101-199012','199101-200012','200101-201012','201101-202012','202101-203012','203101-204012','204101-205012','205101-206012','206101-207012','207101-208012','208101-209012','209101-210012']
    elif exp=='esm-up2p0':
        yrs=['185001-185912','186001-186912','187001-187912','188001-188912','189001-189912','190001-190912','191001-191912','192001-192912','193001-193912','194001-194912','195001-195912','196001-196912','197001-197912','198001-198912','199001-199912','200001-200912','201001-201912','202001-202912','203001-203912','204001-204912','205001-205912','206001-206912','207001-207412']
    elif exp=='esm-up2p0-swl2p0':
        yrs=['195101-195912','196001-196912','197001-197912','198001-198912','199001-199912','200001-200912','201001-201912','202001-202912','203001-203912','204001-204912','205001-205912','206001-206912','207001-207912','208001-208912','209001-209912','210001-210912','211001-211912','212001-212912','213001-213912','214001-214912','215001-215912','216001-216912','217001-217912','218001-218912','219001-219912','220001-220912','221001-221912','222001-222912','223001-223912','224001-224912','225001-225012']
    elif exp=='esm-up2p0-swl4p0':
        yrs=['205701-205912','206001-206912','207001-207912','208001-208912','209001-209912','210001-210912','211001-211912','212001-212912','213001-213912','214001-214912','215001-215912','216001-216912','217001-217912','218001-218912','219001-219912','220001-220912','221001-221912','222001-222912','223001-223912','224001-224912','225001-225912','226001-226912','227001-227912','228001-228912','229001-229912','230001-230912','231001-231912','232001-232912','233001-233112','233201-233912','234001-234912','235001-235612']
    elif exp=='esm-up2p0-swl2p0-50y-dn2p0':
        yrs=['200101-200912','201001-201912','202001-202912','203001-203912','204001-204912','205001-205912','206001-206912','207001-207912','208001-208912','209001-209912','210001-210012','210101-210912','211001-211912','212001-212512']
    elif exp=='esm-up2p0-swl4p0-50y-dn2p0':
        yrs=['210701-210912','211001-211912','212001-212912','213001-213912','214001-214912','215001-215912','216001-216912','217001-217912','218001-218912','219001-219912','220001-220912','221001-221912','222001-222912','223001-223912','224001-224912','225001-225912','226001-226912','227001-227912','228001-228912','229001-229912','230001-230612','230701-230912','231001-231912','232001-232912','233001-233112','233201-233912','234001-234912','235001-235612']

    for yy in yrs:
        yy1=str(yy[0:4])
        yy2=str(yy[7:11])
        tt1=yy1+'-01'
        tt2=yy2+'-12'
        yyyy=str(yy)

        model=mod+'_'+exp

        path='Data/'+mod+'/'+rmem+'/'+exp+'/'

        ft=path_data+'thetao/'+mod+'/'+rmem+'/gr/thetao_Omon_'+model+'_'+rmem+'_gr_'+yyyy+'.nc'
        print('ls ' + ft)
        fs=path_data+'so/'+mod+'/'+rmem+'/gr/so_Omon_'+model+'_'+rmem+'_gr_'+yyyy+'.nc'
        print('ls ' + fs)
        fu=path_data+'uo/'+mod+'/'+rmem+'/gr/uo_Omon_'+model+'_'+rmem+'_gr_'+yyyy+'.nc'
        print('ls ' + fu)
        fv=path_data+'vo/'+mod+'/'+rmem+'/gr/vo_Omon_'+model+'_'+rmem+'_gr_'+yyyy+'.nc'
        print('ls ' + fv)
        fz=path_data+'thkcello/thkcello_Ofx_NorESM2-MM_r1i1p1f1_gr.nc'
        print('ls ' + fz)
        fsiu=path_data+'siu/'+mod+'/'+rmem+'/gr/siu_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsiu)
        fsiv=path_data+'siv/'+mod+'/'+rmem+'/gr/siv_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsiv)
        fsic=path_data+'siconc/'+mod+'/'+rmem+'/gr/siconc_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsic)
        fsit=path_data+'sithick/'+mod+'/'+rmem+'/gr/sithick_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsit)
        
        for strait in ['Fram','Davis']:
            transv = master.transports('volume',strait,model,tt1,tt2,fu,fv,ft,fz,path_save=path,path_indices=path,path_mesh=path)
            transs = master.transports('salt',strait,model,tt1,tt2,fu,fv,ft,fz,file_s=fs,path_save=path,path_indices=path,path_mesh=path)
            transi = master.transports('ice',strait,model,tt1,tt2,fsiu,fsiv,ft,fz,file_sic=fsic,file_sit=fsit,path_save=path,path_indices=path,path_mesh=path)


