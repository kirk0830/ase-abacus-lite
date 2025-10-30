'''
Implementation of a more light-weight version of the ASE-Abacus interface

https://abacus.ustc.edu.cn/main.htm
https://github.com/deepmodeling/abacus-develop

This impl. strictly follows the documentation at:
https://ase-lib.org/development/calculators.html
https://ase-lib.org/development/proposals/calculators.html#aep1

This impl. is not planned to be merged into the ASE main branch in the
near future, users are suggested to use this interface by either:
1. pip install from the Github repo:
```bash
pip install git+https://github.com/kirk0830/ase-abacus-lite.git
```
2. or clone this file into the original ASE package and use it as a
submodule.
'''
import re
import glob
import subprocess
from pathlib import Path
from typing import List, Dict, Tuple, Optional

import numpy as np
from ase.atoms import Atoms
from ase.calculators.calculator import Calculator, FileIOCalculator

class AbacusLite(Calculator, FileIOCalculator):
    """ASE calculator for ABACUS (lite version)

    ABACUS (Atomic-orbital Based Ab-initio Computation at UStc) is an 
    open-source package based on density functional theory (DFT). The 
    package utilizes both plane wave and numerical atomic basis sets with 
    the usage of pseudopotentials to describe the interactions between 
    nuclear ions and valence electrons. ABACUS supports LDA, GGA, meta-GGA, 
    and hybrid functionals. Apart from single-point calculations, the 
    package allows geometry optimizations and ab-initio molecular dynamics 
    with various ensembles. The package also provides a variety of advanced 
    functionalities for simulating materials, including the DFT+U, 
    VdW corrections, and implicit solvation model, etc. In addition, 
    ABACUS strives to provide a general infrastructure to facilitate the 
    developments and applications of novel machine-learning-assisted DFT 
    methods (DeePKS, DP-GEN, DeepH, DeePTB etc.) in molecular and material 
    simulations.

    - Online Documentation

    For detailed documentation, please refer to our documentation website.
    https://abacus.deepmodeling.com/en/latest/

    See our Github Pages for more tutorials and developer guides.
    https://github.com/deepmodeling/abacus-develop


    - ASE-ABACUS

    A full version of ASE-ABACUS implementation can be found at:
    https://gitlab.com/1041176461/ase-abacus
    """
    
    implemented_properties = ['energy', 'forces', 'stress']