# Ocean transports calculations

## Summary

Volume transport across the Fram and Davis Straits were calculated with Straitflux python library (https://github.com/susannawinkelbauer/StraitFlux/). The exact command-line calls, including section definitions, and post-processing scripts used to derive freshwater transports from salt and volume transports, are provided in a publicly available in this repository. This information is sufficient to reproduce the analysis presented in this study.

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
    
## Analysed TIPMIP Tier1 Simulations (following Jones et al. 2026)

**Simulations**

    piControl:  pre-industrial control
    esm-up2p0:  rampup
    esm-up2p0-gwl2p0: zero emission sim. at global warming level at 2oC
    esm-up2p0-gwl4p0
    esm-up2p0-gwl2p0-50y-dn2p0: rampdown
    esm-up2p0-gwl4p0-50y-dn2p0


## Procedure (example)

To compute volume flux through a given section for a given year:

    ...

The requirements
 
    thkcello or alternatively the 3d tmask, umask and vmask for each model
    section definition: Fram and Davis Straits

For help, check

    https://github.com/susannawinkelbauer/StraitFlux

## Miscellaneous

To get all months, you must loop cdftransport over all timesteps in a file

    ...

Compute vtrp_dep as the sum of ptrp_dep and ntrp_dep

    ...









