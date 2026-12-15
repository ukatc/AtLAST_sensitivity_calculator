import os
import functools
import json
from itertools import chain
from pathlib import Path
from yaml import load, Loader, safe_load
from numpy import log, pi
from astropy.units import Unit, Quantity
import astropy.units as u
from astropy.constants import c
from types import SimpleNamespace

from atlast_sc.core.exceptions import InstrumentPreferenceListNotAllowed, \
                                            CalculatedValueInvalidWarning

class Decorators:
    """
    Decorator functions
    """

    @staticmethod
    def validate_value(func):
        """
        Decorator to support setter methods on calculations input parameters.
        Validates the value for the
        target parameter.
        """
        @functools.wraps(func)
        def do_validation(param_class, value, **kwargs):

            """
            Validates the type, value and units of the value for the target
            parameter.

            :param calculator: The Calculator object
            :type calculator: Calculator
            :param value: The new value
            :type value: int, float or Quantity
            """

            # Ensure integer values are converted to floats (all parameter values
            # are expected to be floats)
            if isinstance(value, int):
                value = float(value)
            
            # Do special unit conversion if needed
            value = Decorators._special_unit_conversion(func.__name__, param_class, value)

            # Validate the new value
            DataHelper.validate(param_class, func.__name__, value)

            # Update the parameter
            func(param_class, value, **kwargs)

        return do_validation

    @staticmethod
    def validate_calculated_value(func):
        """
        Decorator to support setter methods on calculation result parameters.
        Validates the value for the target parameter.
        """
        @functools.wraps(func)
        def do_validation(param_class, value, **kwargs):

            """
            Validates the type, value and units of the value for the target
            parameter.

            :param calculator: The Calculator object
            :type calculator: Calculator
            :param value: The new value
            :type value: int, float or Quantity
            """

            # Ensure integer values are converted to floats (all parameter values
            # are expected to be floats)
            if isinstance(value, int):
                value = float(value)
            
            # Do special unit conversion if needed
            value = Decorators._special_unit_conversion_for_results(func.__name__, param_class, value)

            # Validate the new value
            DataHelper.validate(param_class, func.__name__, value)

            # Update the parameter
            func(param_class, value, **kwargs)

        return do_validation

    @staticmethod
    def validate_instrument(func):
        """
        Decorator to support setter method of instrument choice. Validates
        that the input is a string and that the value is available in 
        previously loaded instrument names. 
        """
        @functools.wraps(func)
        def inst_validation(calculator, value, **kwargs):

            """
            Validates that the instrument choice is provided in the 
            correct format and that the provided value corresponds
            to the existing instruments. 

            :param calculator: The Calculator object
            :type calculator: Calculator
            :param value: instrument name
            :type value: string
            """
            if not isinstance(value, str):
                raise AttributeError(
                        'Instrument name is not provided in the correct format. '\
                        'Check if you have provided the name of the '\
                        'instrument in a String format.')
            normalised_loaded_instruments = [
                name.lower() for name in calculator.loaded_instruments.keys()
            ]
            if value.lower() not in normalised_loaded_instruments:
                raise KeyError(
                        'Instrument name provided \'' + value + '\' is not available. '\
                        'Check if you have provided the instrument '\
                        'correctly.')
            return func(calculator, value, **kwargs)        
        return inst_validation


    @staticmethod
    def validate_and_update_params(func):
        """
        Decorator to support setter methods on calculations input parameters
        that input to the derived parameters. Validates the value for the
        target parameter and recalculates derived parameters where necessary.

        :param func: function that updates the calculation input parameter
        :type func: property setter function
        """

        @functools.wraps(func)
        def do_update(param_class, value, **kwargs):
            """
            Validates the type, value and units of the value for the target
            parameter. If the new value is different from the old, derived
            parameters are recalculated.

            :param calculator: The Calculator object
            :type calculator: Calculator
            :param value: The new value
            :type value: int, float or Quantity
            """
            # Ensure integer values are converted to floats (all parameter values
            # are expected to be floats)
            if isinstance(value, int):
                value = float(value)

            # Do special unit conversion if needed
            value = Decorators._special_unit_conversion(func.__name__, param_class, value)
            # Validate the new value
            DataHelper.validate(param_class, func.__name__, value)

            # Determine if the old and new values differ
            attribute = getattr(param_class, func.__name__)
            dirty = (attribute != value)
            # Update the parameter
            func(param_class, value, **kwargs)
            # Recalculate derived parameters and change instrument, if necessary
            if dirty:
                old_instrument = param_class._param_setup.chosen_instrument
                old_inst_name = old_instrument.name
                param_class._param_setup.chosen_instrument = \
                    param_class._param_setup.get_chosen_instrument_class()
                new_inst_name = param_class._param_setup.chosen_instrument.name
                try:
                    param_class._param_setup._calculate_derived_parameters()
                except CalculatedValueInvalidWarning:
                    func(param_class, attribute, **kwargs)
                    param_class._param_setup.chosen_instrument = old_instrument
                    raise
                if old_inst_name != new_inst_name:
                    print("Instrument has been changed from " + old_inst_name + " to " + \
                      new_inst_name + ".")

        return do_update

    @staticmethod
    def validate_inst_preference_list(func):
        """
        Decorator to support setter method on user inputted instrument order
        preference list. Validates each of the instrument name with the
        available instrument names in the calculator. 
        
        :param func: function that updates the instrument order preference
        :type func: property setter function
        """
        @functools.wraps(func)
        def do_validation(calculator, preference_list, **kwargs):
            """
            Validates each of the instrument name provided by the user in the 
            instrument preference list against instrument names loaded within
            the calculator.

            :param calculator: The Calculator object
            :type calculator: Calculator
            :param preference_list: Instrument preference order 
            :type preference_list: list of str
            """
            available_insts = calculator._param_setup.loaded_instruments
            preference_list = [inst.lower() for inst in preference_list]
            available_insts = [inst.lower() for inst in available_insts]

            DataHelper.validate_instruments(preference_list, available_insts)

            return func(calculator, preference_list, **kwargs)

        return do_validation           


    def _special_unit_conversion(param_name, param_class, value):
        """
        Converts a parameter value that contains a special unit to the default
        unit of the said parameter.

        :param param_name: name of parameter
        :type param_name: String
        :param param_class: user input parameter class object
        :type param_class: UserInputParameters
        :param value: parameter value
        :type value: Quantity
        :return: converted value
        :rtype: Quantity
        """
        if param_name in DataHelper.special_params_and_units.keys():
            if hasattr(value, "unit") and \
                    str(value.unit) in DataHelper.special_params_and_units[param_name]:
                # Conversion needed
                match param_name:
                    case 'bandwidth': # Bandwidth is provided as a velocity
                        value, unit = DataHelper.convert_velocity_to_frequency(
                                                        param_class.obs_freq, value)
                        value = u.Quantity(float(value), unit)

                    case 'sensitivity': # Sensitivity is provided as a temperature
                        dish_radius = \
                            param_class._param_setup.telescope_and_environment.dish_radius.value
                        value, unit = DataHelper.convert_temperature_to_flux_density(
                                                param_class.obs_freq, dish_radius, value)
                        value = u.Quantity(float(value), unit)

        return value

    
    def _modify_user_input_with_converted_values(user_input, telescope_and_environment):
        """
        Converts special unit parameters to an equivalent
        value in their respective units and replaces the old value
        with the converted value in the user input model.
        """

        obs_freq = user_input.obs_freq.value
        bandwidth = user_input.bandwidth.value
        sensitivity = user_input.sensitivity.value
        dish_radius = telescope_and_environment.dish_radius.value

        special_units = [x for x in chain(*DataHelper.special_params_and_units.values()) if x]

        # Convert velocity to frequency
        if bandwidth.unit in special_units:
            bandw_val, bandw_unit = DataHelper.convert_velocity_to_frequency(obs_freq, bandwidth)
            user_input.bandwidth.value = Quantity(bandw_val, bandw_unit)
            user_input.bandwidth.unit = bandw_unit
        if sensitivity.unit in special_units:
            flux_dens_val, flux_dens_unit = DataHelper.convert_temperature_to_flux_density(
                                                            obs_freq, dish_radius, sensitivity)
            user_input.sensitivity.value = Quantity(flux_dens_val, flux_dens_unit)
            user_input.sensitivity.unit = flux_dens_unit
        return user_input

    def _special_unit_conversion_for_results(param_name, param_class, value):
        """
        Converts a calculation result value that contains a special unit to 
        the default unit of the said parameter.

        :param param_name: name of parameter
        :type param_name: String
        :param param_class: user input parameter class object
        :type param_class: UserInputParameters
        :param value: parameter value
        :type value: Quantity
        :return: converted value
        :rtype: Quantity
        """
        if param_name in DataHelper.special_params_and_units.keys():
            if hasattr(value, "unit") and \
                    str(value.unit) in DataHelper.special_params_and_units[param_name]:
                # Conversion needed
                match param_name:

                    # NOTE: calculated integration time could be added too

                    case 'calculated_sensitivity': # Calculated sensitivity is provided as a temperature
                        dish_radius = \
                            param_class.telescope_and_environment.dish_radius
                        value, unit = DataHelper.convert_temperature_to_flux_density(
                                                param_class.user_input.obs_freq, dish_radius, value)
                        value = u.Quantity(float(value), unit)

        return value
class FileHelper:
    """
    Class that provides support for reading input parameters from a file
    and writing outputs to a file.
    Supported file formats are `yaml`, `txt`, and `json`.
    """

    _SUPPORTED_FILE_EXTENSIONS = ['yaml', 'yml', 'txt', 'json']
    _UNSUPPORTED_FILE_TYPE_ERROR_MSG = \
        'Unsupported file type "{file_type}". ' \
        'Must be one of: {supported_extensions}'

    @staticmethod
    def read_instrument_yaml_file(file_name):
        """
        Reads the file with name `file_name` located in directory `path`
        and returns a namespace. The file type is expected as `yaml`.

        :param file_name: The name of the file, excluding the file extension.
        :type file_name: str
        :return: namespace object of yaml blocks.
        :rtype: types
        """
        _STATIC_DATA_PATH = str(Path(__file__).resolve().parents[0])
        _INSTRUMENTS_DATA_PATH = _STATIC_DATA_PATH + '/../instruments/data/'
        instrument_file = _INSTRUMENTS_DATA_PATH + file_name + ".yaml"

        with open(instrument_file, "r") as file:
            data = safe_load(file)

        # Create a namespace object with the attributes
        data = SimpleNamespace(**data)

        return data

    @staticmethod
    def read_from_file(path, file_name):
        """
        Reads the file with name `file_name` located in directory `path`
        and returns a dictionary. The file type (e.g., `yaml`) is
        and returns a dictionary. The file type (e.g., `yaml`) is
        determined from the file extension in`file_name`.

        :param path: The directory where the file is located.
        :type path: str
        :param file_name: The name of the file, including the file extension.
        :type file_name: str
        :return: Dictionary of input parameters.
        :rtype: dict[str, float]
        """
        file_reader = FileHelper._get_reader(file_name)
        file_path = os.path.join(path, file_name)

        with open(file_path, "r") as file:
            inputs = file_reader(file)
        # Try to convert values to floats
        for key, param in inputs.items():
            try:
                param['value'] = float(param['value'])
            except ValueError:
                # Raise a TypeError with a pretty message
                raise TypeError(f'Value "{param["value"]}" is invalid '
                                f'for parameter "{key}". '
                                f'Parameter values must be numeric.')
        return inputs

    @staticmethod
    def write_to_file(calculator, path, file_name, file_type):
        """
        Writes the values stored in `calculator` to a file with name
        `file_name` and extension `file_type` to location `path`.

        :param calculator: A Calculator object.
        :type calculator: atlast_sc.calculator.Calculator
        :param path: The location where the file is saved.
        :type path: str
        :param file_name: The name of the file to write. Note this should not
                            include the file extension.
        :type file_name: str
        :param file_type: The file type (e.g., `yaml`).
        :type file_type: str
        """

        file_type = file_type.lower()
        file_writer = FileHelper._get_writer(file_type)

        file_path = f'{os.path.join(path, file_name)}.{file_type}'
        # Create and concatenate dictionaries from the user input model and
        # the derived parameters model
        params = {param: val['value']
                  for param, val in calculator._param_setup.user_input.model_dump().items()} | \
            calculator._param_setup.derived_parameters_model.model_dump()

        with open(file_path, "w") as f:
            file_writer(f, params)

    @staticmethod
    def _get_reader(file_name):
        """
        Factory method that returns the file reader for the
        file type indicated by the extension in `file_name`.

        :param file_name: The name of file to read.
        :type file_name: str
        :return: A file reader function
        :rtype: function
        """
        # Extract the extension from the file name
        # and remove the leading '.'
        extension = os.path.splitext(file_name)[1].lstrip('.').lower()

        match extension:
            case 'yaml' | 'yml':
                return FileHelper._dict_from_yaml
            case 'json':
                return FileHelper._dict_from_json
            case 'txt':
                return FileHelper._dict_from_txt
            case _:
                raise ValueError(FileHelper._UNSUPPORTED_FILE_TYPE_ERROR_MSG
                                 .format(file_type=extension,
                                         supported_extensions=FileHelper
                                         ._SUPPORTED_FILE_EXTENSIONS))

    @staticmethod
    def _dict_from_yaml(file):
        """
        Read data from a yaml file.

        :param file: the yaml file
        :type file: buffered text stream (TextIOWrapper)
        :return: a dictionary of parameters
        :rtype: dict
        """
        inputs = load(file, Loader=Loader)
        return inputs

    @staticmethod
    def _dict_from_json(file):
        """
        Read data from a json file.

        :param file: the json file
        :type file: buffered text stream (TextIOWrapper)
        :return: a dictionary of parameters
        :rtype: dict
        """

        def _remove_none_values(d):
            """
            Remove 'None' values from a dictionary `d`.
            This is used when reading input data from a json file
            in which unit-less values are provided. Not strictly
            necessary, but does make the resulting dictionary
            consistent with those produced when reading from a yaml
            or txt file.
            """
            return {key: val for key, val in d.items() if val is not None}

        inputs = json.load(file, object_hook=_remove_none_values)

        return inputs

    @staticmethod
    def _dict_from_txt(file):
        """
        Read data from a txt file.

        :param file: the txt file
        :type file: buffered text stream (TextIOWrapper)
        :return: a dictionary of parameters
        :rtype: dict
        """

        def _parse_line(line_to_parse):
            try:
                # parse the parameter name, which appears before '='
                ind = line_to_parse.index('=')
                param_name = line_to_parse[:ind].strip()

                # parse the value, which appears between '=' and
                # the space before the unit, if there is one
                # (there may or not be a space between '=' and the value)
                sub_str = line_to_parse[ind + 1:].strip()
                ind = sub_str.find(' ')
                if ind != -1:
                    value = sub_str[:ind].strip()
                    # parse the unit, if there is one
                    unit = sub_str[ind:].strip()
                else:
                    value = sub_str.strip()
                    unit = None

            except ValueError as e:
                raise e

            return param_name, value, unit

        inputs = {}
        for line in file.read().splitlines():
            parsed_values = _parse_line(line)
            inputs[parsed_values[0]] = {
                'value': parsed_values[1]
            }
            if parsed_values[2]:
                inputs[parsed_values[0]]['unit'] = parsed_values[2]

        return inputs

    @staticmethod
    def _get_writer(file_type):
        """
        Factory method that returns the file writer for the
        specified `file_type`.

        :param file_type: The type of file to write (e.g., `yaml`).
        :type file_type: str
        :return: A file writer function
        :rtype: function
        """

        # Sanity check - make sure the file type is lowercase
        file_type = file_type.lower()

        match file_type:
            case 'yaml' | 'yml':
                return FileHelper._to_yaml
            case 'txt':
                return FileHelper._to_txt
            case 'json':
                return FileHelper._to_json
            case _:
                raise ValueError(FileHelper._UNSUPPORTED_FILE_TYPE_ERROR_MSG
                                 .format(file_type=file_type,
                                         supported_extensions=FileHelper
                                         ._SUPPORTED_FILE_EXTENSIONS))

    @staticmethod
    def _to_txt(file, params):
        """
        Writes a dictionary to a txt file.

        :param file: The txt file
        :type file: buffered text stream (TextIOWrapper)
        :param params: A dictionary of parameters to write.
        :type params: dict
        """
        for key, value in params.items():
            file.write(f"{key} = {value} \n")

    @staticmethod
    def _to_yaml(file, params):
        """
        Writes a dictionary to a yaml file.

        :param file: The yaml file
        :type file: buffered text stream (TextIOWrapper)
        :param params: A dictionary of parameters to write.
        :type params: dict
        """
        for key, value in params.items():
            if hasattr(value, "unit"):
                unit = value.unit
                value = value.value
                file.write(f"{key: <16}: {{value: {value: >10}, "
                           f"unit: {unit}}} \n")
            else:
                file.write(f"{key: <16}: "
                           f"{{value: {value: >10}}} \n")

    @staticmethod
    def _to_json(file, params):
        """
        Writes a dictionary to a json file.

        :param file: The json file
        :type file: buffered text stream (TextIOWrapper)
        :param params: A dictionary of parameters to write.
        :type params: dict
        """
        outputs = {}
        for key, value in params.items():
            if hasattr(value, "unit"):
                unit = str(value.unit)
                value = value.value
                outputs[key] = {'value': value, 'unit': unit}
            else:
                outputs[key] = {'value': value}

        json.dump(outputs, file, indent=2)


class DataHelper:

    special_params_and_units = {
        'bandwidth': ['km / s', 'm / s'],
        'sensitivity': ['mK', 'K'],
        'calculated_sensitivity': ['mK', 'K']
        }

    @staticmethod
    def validate(param_class, param_name, value):
        attribute = getattr(param_class, param_name)

        # Ensure integer values are converted to floats (all parameter values
        # are expected to be floats)
        if isinstance(value, int):
            value = float(value)

        # Make sure the new value is of the correct type
        if not isinstance(value, type(attribute)):
            raise ValueError(f'Value {value} for parameter {param_name} '
                             f'is of invalid type. '
                             f'Expected {type(attribute)}. '
                             f'Received {type(value)}.')

        # Validate the new value
        try:
            param_class._param_setup.calculation_inputs. \
                validate_value(param_name, value)
        except ValueError as e:
            raise e

    @staticmethod
    def data_conversion_factors(default_unit, allowed_units):
        """
        Creates a dictionary of units and conversion factors where each
        conversion factor provides the conversion from an allowed
        unit to the default unit for a parameter.

        :param default_unit: The default unit for the parameter
        :type default_unit: str
        :param allowed_units: A list of allowed units for the parameter
        :type allowed_units: list[str]
        :return: A dictionary of units and conversion factors
        :rtype: dict
        """
        conversion_factors = \
            {unit: DataHelper._convert(1, unit, default_unit)
             for unit in allowed_units}
        
        return conversion_factors

    @staticmethod
    def _convert(value, from_unit, to_unit):
        """
        Converts the specified value from the source to the target unit.

        :param value: The value to be converted
        :type value: float or int
        :param from_unit: The unit to convert from
        :type from_unit: str
        :param to_unit: The unit to convert to
        :type to_unit: str
        :return: A converted value
        :rtype: float
        """
        source_unit = Unit(from_unit)
        target_unit = Unit(to_unit)

        source_quantity = value * source_unit
        converted_quantity = source_quantity.to(target_unit)

        return converted_quantity.value

    @staticmethod
    def convert_velocity_to_frequency(obs_freq, vel_value):
        """
        Converts the specified velocity to frequency.

        :param obs_freq: Observing frequency
        :type obs_freq: Quantity
        :param vel_value: Velocity value to be converted
        :type vel_value: Quantity
        :return: tuple frequency value and unit
        :rtpe: tuple(float, astropy Unit)
        """
        # Create the equivalence to use in conversion
        vband_fband = [(u.m/u.s, u.Hz, lambda x: \
                        x * obs_freq.to(u.Hz).value / c.value, \
                        lambda x: x * c.value / obs_freq.to(u.Hz).value)]
        freq = vel_value.to(u.Hz, equivalencies=vband_fband)
        return float(freq.value), freq.unit

    @staticmethod
    def convert_frequency_to_velocity(obs_freq, bandw_value):
        """
        Converts the specified frequency to velocity.

        :param obs_freq: Observing frequency
        :type obs_freq: Quantity
        :param bandw_value: Bandwidth value to be converted
        :type bandw_value: Quantity
        :return: tuple velocity value and unit
        :rtpe: tuple(float, astropy Unit)
        """
        # Create the equivalence to use in conversion
        vband_fband = [(u.m/u.s, u.Hz, lambda x: \
                    x * obs_freq.to(u.Hz).value / c.value, \
                    lambda x: x * c.value / obs_freq.to(u.Hz).value)]

        vel = bandw_value.to(u.km/u.s, equivalencies=vband_fband)
        return float(vel.value), vel.unit

    @staticmethod
    def convert_temperature_to_flux_density(obs_freq, dish_radius, sensitivity):
        """
        Converts the specified temperature to flux density.

        :param obs_freq: Observing frequency
        :type obs_freq: Quantity
        :param dish_radius: Radius of the primary mirror
        :type dish_radius: Quantity
        :param sensitivity: Sensitivity in temperature value
        :type sensitivity: Quantity
        :return: Equivalent flux density value
        :rtype: Quantity
        """
        lamu = c / obs_freq
        diamu = 2 * dish_radius
        # Assume Rayleigh criterion for beam size
        beamu = (1.22 * lamu / diamu).decompose() * u.radian
        # Convert to beam area
        omu = pi * (beamu.to(u.arcsec)) ** 2 / (4 * log(2))
        # Create the equivalence to use in conversion
        eq = u.brightness_temperature(obs_freq, beam_area=omu)

        # Convert brightness temperature to flux density
        flux = sensitivity.to(u.Jy, equivalencies=eq)
        return float(flux.value), flux.unit
    
    @staticmethod
    def convert_flux_density_to_temperature(obs_freq, dish_radius, sensitivity):
        """
        Converts the given flux density to temperature. 

        :param obs_freq: Observing frequency
        :type obs_freq: Quantity
        :param dish_radius: Radius of the primary mirror
        :type dish_radius: Quantity
        :param sensitivity: Sensitivity in flux density value
        :type sensitivity: Quantity
        :return: Equivalent temperature value
        :rtype: Quantity
        """
        lamu = c / obs_freq
        diamu = 2 * dish_radius
        # Assume Rayleigh criterion for beam size
        beamu = (1.22 * lamu / diamu).decompose() * u.radian
        # Convert to beam area
        omu = pi * (beamu.to(u.arcsec)) ** 2 / (4 * log(2))
        # Create the equivalence to use in conversion
        eq = u.brightness_temperature(obs_freq, beam_area=omu)

        # Convert brightness temperature to flux density
        flux = sensitivity.to(u.K, equivalencies=eq)
        return float(flux.value), flux.unit

    @staticmethod
    def validate_instruments(preference_list, available_insts):
        """
        Validates the user inputted preference list against available
        instruments that are loaded into the calculator.

        :param preference_list: instrument preference order
        :type preference_list: list of str
        :param available_insts: available instrument names
        :type available_insts: list of str
        """
        invalid_instruments = []
        for inst in preference_list:
            if inst not in available_insts:
                invalid_instruments.append(inst)

        if len(invalid_instruments) > 0:
            raise InstrumentPreferenceListNotAllowed(invalid_instruments,
                preference_list, available_insts)
