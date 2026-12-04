from atlast_sc.core.utils import Decorators

############################################################
# Getters and a couple of setters for telescope parameters #
############################################################

class TelescopeAndEnvironmentParameters:

    def __init__(self, param_setup):
        self._param_setup = param_setup
    
    @property
    def surface_rms(self):
        """
        Get the surface smoothness of the instrument
        """
        return self._param_setup.calculation_inputs.telescope_and_environment.surface_rms.value

    @surface_rms.setter
    @Decorators.validate_and_update_params
    def surface_rms(self, value):
        """
        Set the surface smoothness of the instrument
        """
        self._param_setup.calculation_inputs.telescope_and_environment.surface_rms.value = value
        self._param_setup.calculation_inputs.telescope_and_environment.surface_rms.unit = value.unit
    
    @property
    def dish_radius(self):
        """
        Get the radius of the primary mirror
        """
        return self._param_setup.calculation_inputs.telescope_and_environment.dish_radius.value
    
    @dish_radius.setter
    @Decorators.validate_and_update_params
    def dish_radius(self, value):
        """
        Set the radius of the primary mirror
        """
        self._param_setup.calculation_inputs.telescope_and_environment.dish_radius.value = value
        self._param_setup.calculation_inputs.telescope_and_environment.dish_radius.unit = value.unit
    
    @property
    def eta_eff(self):
        """
        Get the forward efficiency
        """
        return self._param_setup.calculation_inputs.telescope_and_environment.eta_eff.value
    
    @eta_eff.setter
    @Decorators.validate_and_update_params
    def eta_eff(self, value):
        """
        Set the forward efficiency
        """
        self._param_setup.calculation_inputs.telescope_and_environment.eta_eff.value = value
    
    @property
    def eta_ill(self):
        """
        Get the illumination efficiency
        """
        return self._param_setup.calculation_inputs.telescope_and_environment.eta_ill.value
    
    @eta_ill.setter
    @Decorators.validate_and_update_params
    def eta_ill(self, value):
        """
        Get the illumination efficiency
        """
        self._param_setup.calculation_inputs.telescope_and_environment.eta_ill.value = value
    
    @property
    def eta_spill(self):
        """
        Get the spillover efficiency
        """
        return self._param_setup.calculation_inputs.telescope_and_environment.eta_spill.value
    
    @eta_spill.setter
    @Decorators.validate_and_update_params
    def eta_spill(self, value):
        """
        Set the spillover efficiency
        """
        self._param_setup.calculation_inputs.telescope_and_environment.eta_spill.value = value
    
    @property
    def eta_block(self):
        """
        Get the lowered efficiency due to blocking
        """
        return self._param_setup.calculation_inputs.telescope_and_environment.eta_block.value

    @eta_block.setter
    @Decorators.validate_and_update_params
    def eta_block(self, value):
        """
        Set the spillover efficiency
        """
        self._param_setup.calculation_inputs.telescope_and_environment.eta_block.value = value
    
    @property
    def eta_pol(self):
        """
        Get the polarisation efficiency
        """
        return self._param_setup.calculation_inputs.telescope_and_environment.eta_pol.value
    
    @eta_pol.setter
    @Decorators.validate_and_update_params
    def eta_pol(self, value):
        """
        Set the polarisation efficiency
        """
        self._param_setup.calculation_inputs.telescope_and_environment.eta_pol.value = value
    
    ##############################################################
    # Getters and setters for environment parameters #
    ##############################################################

    @property
    def T_cmb(self):
        """
        Get the temperature of the CMB
        """
        return self._param_setup.calculation_inputs.telescope_and_environment.T_cmb.value

    @property
    def T_amb(self):
        """
        Get the average ambient temperature
        """
        return self._param_setup.calculation_inputs.telescope_and_environment.T_amb.value
    
    @T_amb.setter
    @Decorators.validate_and_update_params
    def T_amb(self, value):
        """
        Set the average ambient temperature
        """
        self._param_setup.calculation_inputs.telescope_and_environment.T_amb.value = value
        self._param_setup.calculation_inputs.telescope_and_environment.T_amb.unit = value.unit
    
        
    def show(self):
        for name in dir(self.__class__):
            attr = getattr(self.__class__, name)
            if isinstance(attr, property):
                value = getattr(self, name)
                print(f"{name}: {value}")
