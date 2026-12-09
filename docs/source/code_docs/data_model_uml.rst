Data model
^^^^^^^^^^

.. uml::

    @startuml data_model

    left to right direction

    class "Data" as data.Data {
      integration_time : DataType
      calculated_t_int : DataType
      sensitivity : DataType
      calculated_sensitivity : DataType
      bandwidth : DataType
      obs_frequency : DataType
      n_pol : DataType
      weather : DataType
      elevation : DataType
      g : DataType
      surface_rms : DataType
      dish_radius : DataType
      t_amb : DataType
      t_cmb : DataType
      eta_eff : DataType
      eta_ill : DataType
      eta_spill : DataType
      eta_block : DataType
      eta_pol : DataType
      param_data_type_dicts : dict
    }
    class "DataType" as data.DataType {
      default_value : float | None
      default_unit : str | None
      lower_value : float | None
      lower_value_is_floor : bool
      upper_value : float | None
      upper_value_is_ceil : bool
      allowed_values : list | None
      units : list<str> | None
      data_conversion : dict | None
    }
    class "Validator" as data.Validator {
      {static} validate_field(key, value)
      {static} validate_units(unit, parameter, data_type)
      {static} validate_in_range(value, parameter, data_type)
      {static} validate_allowed_values(value, parameter, data_type)
    }
    class "ValueWithUnits" as models.ValueWithUnits {
      value : float | Quantity
      unit : str | None
      validate_fields()
    }
    class "ValueWithoutUnits" as models.ValueWithoutUnits {
      value : float
    }
    class "UserInput" as models.UserInput {
      t_int : ValueWithUnits
      sensitivity : ValueWithUnits
      bandwidth : ValueWithUnits
      obs_freq : ValueWithUnits
      n_pol : ValueWithoutUnits
      weather : ValueWithoutUnits
      elevation : ValueWithUnits
      validate_t_int_or_sens_initialised()
    }
    class "TelescopeAndEnvironment" as models.TelescopeAndEnvironment {
      surface_rms : ValueWithUnits
      dish_radius : ValueWithUnits
      T_amb : ValueWithUnits
      T_cmb : ValueWithUnits
      eta_eff : ValueWithoutUnits
      eta_ill : ValueWithoutUnits
      eta_spill : ValueWithoutUnits
      eta_block : ValueWithoutUnits
      eta_pol : ValueWithoutUnits
    }
    class "CalculationInput" as models.CalculationInput {
      user_input : UserInput
      telescope_and_environment : TelescopeAndEnvironment
      validate_fields()
      validate_value(parameter, value)
    }
    class "DerivedParams" as models.DerivedParams {
      transmittance : float
      T_atm : Quantity
      T_sky : Quantity
      T_sys : Quantity
      eta_a : float
      eta_s : float
      sefd : Quantity
    }
    class "CalculationResult" as models.CalculationResult {
      calculated_sensitivity : ValueWithUnits
      calculated_t_int : ValueWithUnits
    }

    data.Data +-- data.DataType
    data.Validator ..> data.Data : reads constraints from
    data.Validator ..> data.DataType : validates against
    models.CalculationInput *-- models.UserInput
    models.CalculationInput *-- models.TelescopeAndEnvironment
    models.UserInput *-- models.ValueWithUnits
    models.UserInput *-- models.ValueWithoutUnits
    models.TelescopeAndEnvironment *-- models.ValueWithUnits
    models.TelescopeAndEnvironment *-- models.ValueWithoutUnits
    models.CalculationResult *-- models.ValueWithUnits
    models.CalculationInput ..> data.Validator : validates values
    models.UserInput ..> data.Data
    models.TelescopeAndEnvironment ..> data.Data
    models.CalculationResult ..> data.Data

    @enduml
