from astropy.io import fits

with fits.open("data/spec-55859-F5902_sp01-029.fits.gz") as hdul:
     header=hdul[0].header
     print("CLASS:", header.get("CLASS"), header.get("SUBCLASS"))
     print("Z:", header.get("Z"), "RV:", header.get("RV"))
     print("TEFF:", header.get("TEFF"), "LOGG:", header.get("LOGG"), "FEH:", header.get("FEH"))
     print("Columns:", hdul[1].columns.names)