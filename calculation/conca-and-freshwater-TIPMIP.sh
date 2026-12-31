
#!/bin/sh

module load CDO/2.3.0-eccodes-aec-cmor-hpc1-intel-2023a-eb
module load netCDF-HDF5-utils/4.9.2-1.12.2-hpc1-intel-2023a-eb

for modnam in ACCESS-ESM1-5 EC-Earth3-ESM-1 NorESM2-LM MIROC-ES2L UKESM1-2-LL GFDL-ESM2M GISS-E2-1-G-CC2 CESM2 IPSL-CM6-ESMCO2 CNRM-ESM2-1 MPI-ESM1-2-LR  MPI-ESM1-2-LR 
do
    case "$modnam" in
	ACCESS-ESM1-5)
	    mem="r1i1p1f1"
	    runs="esm-piControl:271-770 esm-up2p0-gwl2p0:194-623 esm-up2p0-gwl4p0:650-741 esm-up2p0:101-300 esm-up2p0-gwl2p0-50y-dn2p0:244-393 esm-up2p0-gwl4p0-50y-dn2p0:332-581" ;;
        EC-Earth3-ESM-1)
            mem="r1i1p1f1"
	    runs="esm-piControl:1850-2451 esm-up2p0-gwl2p0:1951-2450 esm-up2p0-gwl4p0:2051-2550 esm-up2p0:1850-2451 esm-up2p0-gwl2p0-50y-dn2p0:2001-2120 esm-up2p0-gwl4p0-50y-dn2p0:2101-2320" ;;
        NorESM2-LM)
            mem="r1i1p1f1"
	    runs="esm-piControl:1851-2100 esm-up2p0-swl2p0:1951-2250 esm-up2p0-swl4p0:2057-2356 esm-up2p0:1850-2074 esm-up2p0-swl2p0-50y-dn2p0:2001-2152 esm-up2p0-swl4p0-50y-dn2p0:2107-2356" ;;
        MIROC-ES2L)
            mem="r1i1p1f1"
	    runs="esm-piControl:1976-2475 esm-up2p0-gwl2p0:2100-2399 esm-up2p0-gwl4p0:2215-2514 esm-up2p0:2001-2250 esm-up2p0-gwl2p0-50y-dn2p0:2150-2279 esm-up2p0-gwl4p0-50y-dn2p0:2265-2479" ;;
        UKESM1-2-LL)
            mem="r1i1p1f1"
	    runs="esm-piControl:2100-2500 esm-up2p0-gwl2p0:1944-2444 esm-up2p0-gwl4p0:2044-2544 esm-up2p0:1850-2139 esm-up2p0-gwl2p0-50y-dn2p0:1994-2127 esm-up2p0-gwl4p0-50y-dn2p0:2095-2342" ;;
        GFDL-ESM2M)
            mem="r1i1p1f1"
	    runs="esm-piControl:1861-2521 esm-up2p0-gwl2p0:1958-2227 esm-up2p0-gwl4p0:2064-2521 esm-up2p0:1861-2078 esm-up2p0-gwl2p0-50y-dn2p0:2008-2127 esm-up2p0-gwl4p0-50y-dn2p0:2114-2370" ;;
        GISS-E2-1-G-CC2)
            mem="r1i1p1f3"
	    runs="esm-piControl:1850-2299 esm-up2p0-gwl2p0:1954-2253 esm-up2p0-gwl4p0:2127-2426 esm-up2p0:1850-2172 esm-up2p0-gwl2p0-50y-dn2p0:2004-2128 esm-up2p0-gwl4p0-50y-dn2p0:2177-2411" ;;
        CESM2)
            mem="r1i1p1f1"
	    runs="esm-piControl:1-710 esm-up2p0-gwl2p0:116-415 esm-up2p0-gwl4p0:231-530 esm-up2p0:1-710 esm-up2p0-gwl2p0-50y-dn2p0:166-325 esm-up2p0-gwl4p0-50y-dn2p0:281-620" ;;
        IPSL-CM6-ESMCO2)
            mem="r1i2p3f1"
	    runs="esm-piControl:1800-2349 esm-up2p0-gwl2p0:1959-2258 esm-up2p0-gwl4p0:2082-2380 esm-up2p0:1850-2439 esm-up2p0-gwl2p0-50y-dn2p0:2009-2148 esm-up2p0-gwl4p0-50y-dn2p0:2132-2381" ;;
        CNRM-ESM2-1)
            mem="r1i1p2f2"
            runs="esm-piControl:1918-2249 02Kpd-20:1949-2248 02Kpd-40:2044-2343" ;;
	    #runs="esm-piControl:1918-2249 02Kpd-20:1949-2248 02Kpd-40:2044-2343 02Kpd:1850-2149 esm-up2p0-gwl2p0-50y-dn2p0:1998-2112" ;;
        MPI-ESM1-2-LR)
            mem="r1i1p1f1"; IDmon="Omon"; grid="r256x220"
            runs="esm-piControl:1850-2149 esm-up2p0-gwl2p0:1950-2229 esm-up2p0-gwl4p0:2066-2265 esm-up2p0:1850-2099 esm-up2p0-gwl2p0-50y-dn2p0:2000-2259 esm-up2p0-gwl4p0-50y-dn2p0:2116-2175" ;;
    esac

    for strait in  "Fram" "Davis"
    do
        for runyrs in $runs
        do
            run="${runyrs%%:*}"
            yrs="${runyrs##*:}"

            datadir="/nobackup/accmls1/proj/rossby/users/sm_renna/OptimESM/StraitFlux/Data/${modnam}/${mem}"

            cdo -L -yearmean -mergetime ${datadir}/${run}/${strait}_volume_${modnam}_${run}_*.nc ${datadir}/final/${strait}_volume_${modnam}_${run}_${mem}_${yrs}.nc
            cdo -L -yearmean -mergetime ${datadir}/${run}/${strait}_salt_${modnam}_${run}_*.nc ${datadir}/final/${strait}_salt_${modnam}_${run}_${mem}_${yrs}.nc
            cdo -L -yearmean -mergetime ${datadir}/${run}/${strait}_ice_${modnam}_${run}_*.nc ${datadir}/final/${strait}_ice_${modnam}_${run}_${mem}_${yrs}.nc

            cdo -L -s expr,"trans=volume" \
		    -chname,${modnam}_${run},volume ${datadir}/final/${strait}_volume_${modnam}_${run}_${mem}_${yrs}.nc \
		    ${datadir}/final/volume-trans_${strait}_${modnam}_${run}_${mem}_${yrs}.nc
	
            SREF=34.8;  SI=4.; RHO=1027; RHOi=940.0
	    cdo -L -s expr,"freshwater_trans=volume-(salt/(${SREF}*${RHO}))" \
		    -merge -chname,${modnam}_${run},salt ${datadir}/final/${strait}_salt_${modnam}_${run}_${mem}_${yrs}.nc \
		    -chname,${modnam}_${run},volume ${datadir}/final/${strait}_volume_${modnam}_${run}_${mem}_${yrs}.nc \
		    ${datadir}/final/freshwater-trans-from-salt_${strait}_${modnam}_${run}_${mem}_${yrs}.nc
			       
	    cdo -L -s expr,"freshwater_trans=ice*((${SREF}-${SI})/${SREF})*(${RHOi}/${RHO})" \
	    	    -chname,${modnam}_${run},ice ${datadir}/final/${strait}_ice_${modnam}_${run}_${mem}_${yrs}.nc \
	    	    ${datadir}/final/freshwater-trans-from-ice_${strait}_${modnam}_${run}_${mem}_${yrs}.nc
        done
    done
done
exit


