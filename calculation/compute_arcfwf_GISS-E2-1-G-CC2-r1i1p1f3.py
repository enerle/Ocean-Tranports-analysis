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

mod='GISS-E2-1-G-CC2'
rmem='r1i1p1f3'

for exp in ['esm-piControl','esm-up2p0','esm-up2p0-gwl2p0','esm-up2p0-gwl4p0','esm-up2p0-gwl2p0-50y-dn2p0','esm-up2p0-gwl4p0-50y-dn2p0']:
    if exp=='esm-piControl':
        yrs=['185001-186912','187001-187912','188001-188912','189001-189912','190001-190912','191001-191912','192001-192912','193001-193912','194001-194912','195001-195912','196001-196912','197001-197912','198001-198912','199001-199912','200001-200912','201001-201912','202001-202912','203001-203912','204001-204912','205001-205912','206001-206912','207001-207912','208001-208912','209001-209912','210001-210912','211001-211912','212001-212912','213001-213912','214001-214912','216001-216912','217001-217912','218001-218912','219001-219912','220001-220912','221001-221912','222001-222912','223001-223912','224001-224912','225001-225912','226001-226912','227001-227912','228001-228912','229001-229912']
    elif exp=='esm-up2p0':
        yrs=['185001-185912','186001-186912','187001-187912','188001-188912','189001-189912','190001-190912','191001-191912','192001-192912','193001-193912','194001-194912','195001-195912','196001-196912','197001-197912','198001-198912','199001-199912','200001-200912','201001-201912','202001-202912','203001-203912','204001-204912','205001-205912','206001-206912','207001-207912','208001-208912','209001-209912','210001-210912','211001-211912','212001-212912','213001-213912','214001-214912','215001-215912','216001-216912','217001-217412']
    elif exp=='esm-up2p0-gwl2p0':
        yrs=['195401-195912','196001-196912','197001-197912','198001-198912','199001-199912','200001-200912','201001-201912','202001-202912','203001-203912','204001-204912','205001-205912','206001-206912','207001-207912','208001-208912','209001-209912','210001-210912','211001-211912','212001-212912','213001-213912','214001-214912','215001-215912','216001-216912','217001-217912','218001-218912','219001-219912','220001-220912','221001-221912','222001-222912','223001-223912','224001-224912','225001-225312']
    elif exp=='esm-up2p0-gwl4p0':
        yrs=['212701-213612','213701-214612','214701-215612','215701-216612','216701-217612','217701-218612','218701-219612','219701-219912','220001-220912','221001-221912','222001-222912','223001-223912','224001-224912','225001-225912','226001-226912','227001-227912','228001-228912','229001-229912','230001-230912','231001-231912','232001-232912','233001-233912','234001-234912','235001-235912','236001-236912','237001-237912','238001-238912','239001-239912','240001-240912','241001-241912','242001-242612']
    elif exp=='esm-up2p0-gwl2p0-50y-dn2p0':
        yrs=['200401-201312','201401-202312','202401-203312','203401-204312','204401-205312','205401-206312','206401-207312','207401-208312','208401-209312','209401-210312','210401-211312','211401-212312','212401-212812']
    elif exp=='esm-up2p0-gwl4p0-50y-dn2p0':
        yrs=['217701-218612','218701-219612','219701-220612','220701-221612','221701-222612','222701-223612','223701-224612','224701-225612','225701-226612','226701-227612','227701-228612','228701-229612','229701-230612','230701-231612','231701-232612','232701-233612','233701-234612','234701-235612','235701-236612','236701-237612','237701-238612','238701-239612','239701-240612','240701-241112']

    for yy in yrs:
        yy1=str(yy[0:4])
        yy2=str(yy[7:11])
        tt1=yy1+'-01'
        tt2=yy2+'-12'
        yyyy=str(yy)

        model=mod+'_'+exp

        path='Data/'+mod+'/'+rmem+'/'+exp+'/'
        """
        ft=path_data+'thetao/'+mod+'/'+rmem+'/gn/thetao_OPmonLev_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + ft)
        fs=path_data+'so/'+mod+'/'+rmem+'/gn/so_OPmonLev_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fs)
        fu=path_data+'uo/'+mod+'/'+rmem+'/gn/uo_OPmonLev_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fu)
        fv=path_data+'vo/'+mod+'/'+rmem+'/gn/vo_OPmonLev_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fv)
        fz=path_data+'thkcello/thkcello_GISS-E2-1-G-CC2.nc'
        print('ls ' + fz)
        """
        fza=path_data+'thkcello/thkcella_GISS-E2-1-G-CC2.nc'
        print('ls ' + fza)
        fsiu=path_data+'siu/'+mod+'/'+rmem+'/gn/siu_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsiu)
        fsiv=path_data+'siv/'+mod+'/'+rmem+'/gn/siv_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsiv)
        fsic=path_data+'siconc/'+mod+'/'+rmem+'/gn/siconc_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsic)
        fsit=path_data+'sithick/'+mod+'/'+rmem+'/gn/sithick_SImon_'+model+'_'+rmem+'_gn_'+yyyy+'.nc'
        print('ls ' + fsit)
        """
        d = xa.open_dataset(fsic)
        print(d.siconc.sel(time=slice(tt1, tt2)).shape)
        d = xa.open_dataset(fsiv)
        print(d.siv.sel(time=slice(tt1, tt2)).shape)
        d = xa.open_dataset(fsiu)
        print(d.siu.sel(time=slice(tt1, tt2)).shape)
        d = xa.open_dataset(fsit)
        print(d.sithick.sel(time=slice(tt1, tt2)).shape)
        """
        """ 
        for strait in ['Fram','Davis']:
            transv = master.transports('volume',strait,model,tt1,tt2,fu,fv,ft,fz,path_save=path,path_indices=path,path_mesh=path)
            transs = master.transports('salt',strait,model,tt1,tt2,fu,fv,ft,fz,file_s=fs,path_save=path,path_indices=path,path_mesh=path)
            #transi = master.transports('ice',strait,model,tt1,tt2,fsiu,fsiv,file_t=fsit,file_z=fza,file_sic=fsic,file_sit=fsit,path_save=path,path_indices=path,path_mesh=path)
        """

        ##many test:
        #straits = [("GINN", {"coords": (79.9, -20.7, 80, 20)}) #slightly better but sign is wrong(?)
        #straits = [("GINN2", {"coords": (81, -20.7, 80, 20)}),("GINN3", {"coords": (78.2, -21, 80, 20)})]
        #straits = [("GINN4", {"coords": (81, -20.7, 79, 20)})]
        #straits = [("GINN5", {"coords": (81, -20.7, 77.9, 19.5)})]
        #straits = [("GINN6", {"coords": (81, -24, 77.9, 19.5)})]   #final section!
        
        #final:
        straits = [("GINN", {"coords": (81, -24, 77.9, 19.5)}),("Davis",  {})]

        for strait, options in straits:
            #transv = master.transports('volume',strait,model,tt1,tt2,fu,fv,ft,fz,path_save=path,path_indices=path,path_mesh=path,**options)
            #transs = master.transports('salt',strait,model,tt1,tt2,fu,fv,ft,fz,file_s=fs,path_save=path,path_indices=path,path_mesh=path,**options)
            transi = master.transports('ice',strait,model,tt1,tt2,fsiu,fsiv,file_t=fsit,file_z=fza,file_sic=fsic,file_sit=fsit,path_save=path,path_indices=path,path_mesh=path,**options)



