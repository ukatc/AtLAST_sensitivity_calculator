`ParameterSetup - Other classes`

.. uml::

    @startuml calculator

    left to right direction

    class "AtmosphereParams" as derived_groups.AtmosphereParams {
      AtmosphereParams()
      calculate_atmospheric_temperature(obs_freq : Quantity, weather: float) : Quantity
      calculate_tau_atm(obs_freq : Quantity, weather : float, elevation : Quantity) : float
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
    class "Efficiencies" as derived_groups.Efficiencies {
      eta_a : float
      eta_s : float
      Efficiencies(obs_freq : Quantity, surface_rms : Quantity,
      eta_ill : float, eta_spill : float, eta_block : float, eta_pol : float)
    }
    class "Temperatures" as derived_groups.Temperatures {
      T_rx : Quantity
      T_sys : Quantity
      Temperatures(obs_freq : Quantity, T_cmb : Quantity, T_amb : Quantity,
      g : float, eta_eff : float, T_atm : Quantity, tau_atm: float)
    }
    core.ParameterSetup *-- models.CalculationInput
    core.ParameterSetup *-- models.CalculationResult
    core.ParameterSetup *-- models.DerivedParams
    models.CalculationInput *-- models.UserInput
    models.CalculationInput *-- models.TelescopeAndEnvironment
    core.ParameterSetup ..> derived_groups.AtmosphereParams
    core.ParameterSetup ..> derived_groups.Efficiencies
    core.ParameterSetup ..> derived_groups.Temperatures
    @enduml