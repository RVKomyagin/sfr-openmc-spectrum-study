# SFR OpenMC Spectrum Study (Infinite Lattice) — OpenMC + Python

Reproducible workflow for neutron spectrum analysis in an infinite lattice of fuel pins
representative of a sodium fast reactor (SFR).

This project demonstrates:
- flux spectrum characterization and plotting
- sensitivity to isotopic composition and cladding material (parametric runs)
- sodium void worth estimation (via coolant density/void case comparison)
- βeff estimation workflow (method documented)

> Note: this repository uses sanitized inputs intended to demonstrate methods and workflow.
> It does not include proprietary or employer-restricted information.

## Quick start (WSL Ubuntu + conda)

### 1) Create environment
```bash
conda env create -f environment.yml
conda activate sfr-openmc
