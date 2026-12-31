# Ocean transports calculations using python package Straitflux

## Summary

We computed volume transports across sections using the straitflux python package for analyzing CMIP type model outputs (https://github.com/susannawinkelbauer/StraitFlux).
Total freshwater transprot is calculated by separating and summing liquid (salt) and solid (ice)


All straitflux calls for the fwtrans analysis are provided in the attached repository.


## TIPMIP Tier1 Simulations (Jones et al. 2026)

**Simulations**

    piControl
    esm-up2p0
    esm-up2p0-gwl2p0
    esm-up2p0-gwl4p0
    esm-up2p0-gwl2p0-50y-dn2p0
    esm-up2p0-gwl4p0-50y-dn2p0

**Analysed models**

    ACCESS-ESM1-5
    CESM2
    CNRM-ESM2-1
    GDFL-ESM2M
    GISS-E2-1-G-CC2 
    IPSL-CM6-ESMCO2  
    NorESM2-L 
    EC-ECEearth2-ESM-1   
    UKESM 
    MIROC-ES2L


## Procedure (example)

To compute volume flux through a given section for a given year:

    ../bin/cdftransport -u Hist_1m_18510101_18511231_opa_grid_U_3D.nc -v Hist_1m_18510101_18511231_opa_grid_V_3D.nc -noheat <section.dat

The requirements
 
    thkcello: 3d tmask, umask and vmask  
    section.dat: contains a list of section coordinates [imin, imax, jmin, jmax] for the computation of the volume transports

For help, check

    https://github.com/susannawinkelbauer/StraitFlux

## Miscellaneous

To get all months, you must loop cdftransport over all timesteps in a file

    ##cdftransport -time i

Compute vtrp_dep as the sum of ptrp_dep and ntrp_dep

    ##cdo   aexpr,'vtrp_dep=ptrp_dep+mtrp_dep'    tmp/1851_ATL_LAB_West_transports.nc   tmp/1851_ATL_LAB_West_transports_fixed.nc









