from itertools import chain
import astropy.units as u
from atlast_sc.core.utils import DataHelper


# Global state to store special units
special_units = [x for x in chain(*DataHelper.special_params_and_units.values()) if x]
