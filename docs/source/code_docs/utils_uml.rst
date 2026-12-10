Utilities
^^^^^^^^^

.. uml::

    @startuml utils

    top to bottom direction
    skinparam classAttributeIconSize 0

    class "FileHelper" as utils.FileHelper {
      {static} read_instrument_yaml_file(file_name) : SimpleNamespace
      {static} read_from_file(path, file_name) : dict
      {static} write_to_file(calculator, path, file_name, file_type)
      {static} _get_reader(file_name) : function
      {static} _get_writer(file_type) : function
      {static} _dict_from_yaml(file) : dict
      {static} _dict_from_json(file) : dict
      {static} _dict_from_txt(file) : dict
      {static} _to_yaml(file, params)
      {static} _to_json(file, params)
      {static} _to_txt(file, params)
    }

    class "DataHelper" as utils.DataHelper {
      special_params_and_units : dict
      {static} validate(param_class, param_name, value)
      {static} data_conversion_factors(default_unit, allowed_units) : dict
      {static} _convert(value, from_unit, to_unit) : float
      {static} convert_velocity_to_frequency(obs_freq, vel_value)
      {static} convert_frequency_to_velocity(obs_freq, bandw_value)
      {static} convert_temperature_to_flux_density(obs_freq, dish_radius, sensitivity)
      {static} convert_flux_density_to_temperature(obs_freq, dish_radius, sensitivity)
      {static} validate_instruments(preference_list, available_insts)
    }

    class "Decorators" as utils.Decorators {
      {static} validate_value(func) : func
      {static} validate_calculated_value(func) : func
      {static} validate_instrument(func) : func
      {static} validate_and_update_params(func) : func
      {static} validate_inst_preference_list(func) : func
      _special_unit_conversion(param_name, param_class, value)
      _special_unit_conversion_for_results(param_name, param_class, value)
    }

    class "Calculator" as calculator.Calculator
    class "UserInputParameters" as parameters.UserInputParameters
    class "TelescopeAndEnvironmentParameters" as parameters.TelescopeAndEnvironmentParameters
    class "InstrumentConfig" as instruments.InstrumentConfig
    class "Data" as data.Data

    data.Data ..> utils.DataHelper
    instruments.InstrumentConfig ..> utils.FileHelper
    utils.FileHelper ..> calculator.Calculator
    calculator.Calculator ..> utils.DataHelper
    calculator.Calculator ..> utils.Decorators
    parameters.UserInputParameters ..> utils.Decorators
    parameters.TelescopeAndEnvironmentParameters ..> utils.Decorators
    instruments.InstrumentConfig ..> utils.Decorators
    utils.Decorators ..> utils.DataHelper

    @enduml
