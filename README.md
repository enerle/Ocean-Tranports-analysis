# Ocean transports calculations

## Summary

Volume transport across the Fram and Davis Straits were calculated with Straitflux python library (https://github.com/susannawinkelbauer/StraitFlux/). The exact command-line calls, including section definitions, and post-processing scripts used to derive freshwater transports from salt and volume transports, are provided in a publicly available in this repository. This information is sufficient to reproduce the analysis presented in this study.

**Analysed models**
        
        ACCESS-ESM1-5  EC-Earth3-ESM-1  IPSL-CM6-ESMCO2  NorESM2-LM   
        CESM2          GFDL-ESM2M       MIROC-ES2L       UKESM1-2-LL  
        CNRM-ESM2-1    GISS-E2-1-G-CC2  MPI-ESM1-2-LR
    
## Analysed TIPMIP Tier1 Simulations (following Jones et al. 2026)

**Simulations**

    piControl:  pre-industrial control
    esm-up2p0:  rampup
    esm-up2p0-gwl2p0: zero emission sim. at global warming level at 2oC
    esm-up2p0-gwl4p0
    esm-up2p0-gwl2p0-50y-dn2p0: rampdown
    esm-up2p0-gwl4p0-50y-dn2p0


## Procedure (example)

To compute salt and ice transports through a given section (ie. Fram Strait):

    transs = master.transports('salt','Fram',model,tt1,tt2,uo,vo,thetao,thkcello,file_s=so,path_save=path,path_indices=path,path_mesh=path)
    transi = master.transports('ice','Fram',model,tt1,tt2,siu,siv,thetao,thkcello,file_sic=siconc,file_sit=sictick,path_save=path,path_indices=path,path_mesh=path)


The requirements of Straitflux command line:
 
    Zonal and meriodnal velocities (uo,vo)
    Salinity (so) for salt transport calculation
    Tempertature (thetao) for grid cell infomation used by Straitflux
    Sea ice velocities (siu,siv)
    Sea ice thickness (sictick)
    Sea ice concentration (siconc)
    grid cell information (thkcello or alternatively the 3d tmask, umask and vmask for each model)
    Section definitions for Fram and Davis Straits (provided by Straitflux or manually included)

For help, check

    https://github.com/susannawinkelbauer/StraitFlux

## Miscellaneous

Data location: 
        
        /nobackup/accmls1/proj/optimesm/sm_renna/Data/TIPMIP/dkrz 
        
Codes:

        /nobackup/accmls1/proj/rossby/users/sm_renna/OptimESM/StraitFlux










