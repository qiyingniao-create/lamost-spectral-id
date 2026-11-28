from astropy.io import fits
import matplotlib.pyplot as plt

with fits.open("data/spec-55859-F5902_sp01-029.fits.gz") as hdul:
    data = hdul[1].data
    wavelength = data["WAVELENGTH"][0]
    flux = data["FLUX"][0]
    ivar = data["IVAR"][0]

valid = ivar > 0

plt.figure(figsize=(10, 4))
plt.plot(wavelength[valid], flux[valid], linewidth=0.8)
plt.xlabel("Wavelength (Angstrom)")
plt.ylabel("Flux")
plt.title("LAMOST DR12 Spectrum (G0 Star)")
plt.tight_layout()
plt.show()