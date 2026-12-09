Calculator
^^^^^^^^^^

`Calculator - ParameterSetup`

.. uml::

    @startuml calculator

    top to bottom direction

    scale 0.7

    class "Calculator" as calculator.Calculator {
      user_input : UserInputParameters
      telescope_and_environment : TelescopeAndEnvironmentParameters
      derived_parameters : DerivedParameters
      calculated_sensitivity : Quantity
      calculated_t_int : Quantity
      chosen_instrument : str
      instrument_order_preference : list
      loaded_instruments : dict
      Calculator(user_input : dict, telescope_and_environment : dict, finetune : bool)
      calculate_sensitivity(t_int, update_calculator, brightness_temperature) : Quantity
      calculate_t_integration(sensitivity, update_calculator) : Quantity
      list_instruments()
      reset()
      convert_frequency_to_velocity(bandwidth, obs_freq) : Quantity
      convert_velocity_to_frequency(bandwidth, obs_freq) : Quantity
      convert_temperature_to_flux_density(sensitivity, dish_radius) : Quantity
      convert_flux_density_to_temperature(sensitivity, dish_radius) : Quantity
      _requested_inst_is_applicable(obs_freq, bandwidth, instrument_obs_freqs, instrument_bandw_vals) : bool
    }
    class "ParameterSetup" as core.ParameterSetup {
      calculation_inputs : CalculationInput
      calculation_results : CalculationResult
      loaded_instruments : dict
      chosen_instrument : Instrument
      derived_parameters_model : DerivedParams
      finetune : bool
      ParameterSetup(user_input : dict, telescope_and_environment : dict, finetune : bool)
      get_chosen_instrument_class()
      find_applicable_instruments(obs_freq, bandwidth, instrument_obs_freqs, instrument_bandw_vals)
      _calculate_derived_parameters()
      reset()
    }
    calculator.Calculator *-- core.ParameterSetup
    @enduml