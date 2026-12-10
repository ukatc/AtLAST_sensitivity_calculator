Adding a New Instrument
=======================
The calculator is designed in a modular way that allows for the addition of new instruments. Each instrument has a defined range (or ranges) of observing frequencies and bandwidths. Each instrument software module needs to return a system temperature to the core sensitivity calculator code. This should be calculated based on user inputs (observing frequency, bandwidth and the number of polarisations being averaged over), telescope and environment parameters (forward efficiency, ambient temperature, sky temperature and transmittance) and parameters defined specifically for the instrument.

When an instrument needs to be added to the calculator, a couple of files need to be created 
or modified to be able to integrate the new instrument module to the existing calculator process: 

- a YAML file containing relevant parameters
- a Python module that performs the system temperature calculation
- modifications to the configuration file to point to the new files

These changes will need to be made in the respective sub-directories and files within the
*atlast_sc/instruments* directory. Details of these steps are provided in the 
following sub-sections. Once the required files are created or modified, the new instrument
should be visible on the CLI as well as the local version of the web UI and will be used in 
calculations when the user input parameters correspond to the instrument's operational ranges.
It should be noted that once the required files are in place, the developer should make sure to 
update the documentation and test suite to include the new instrument and its details, and to provide an example
of how to use it in calculations, as detailed below.

For external contributors, if you would like to add an instrument to the AtLAST Sensitivity Calculator, test out your implementation, test suite and documentation on a fork first and submit as a pull request.

For the following sections, we will take "Example" as the name of the new instrument to be added, 
and we will use this name in the examples provided.


Creating the instrument YAML file
---------------------------------
Firstly, a YAML file with the name of the instrument should be created in the 
sub-directory called :ref:`data <atlast-sc-data-module>`. It should include the name of the instrument, the observing frequency and bandwidth ranges over which the instrument is applicable and all of the constants required by the instrument module that are not already found in packages like Astropy constants. These should be included here and read in by the module so that these constants are easy to change for testing variations of the instrument. The YAML file should be written in the 
following format: 

.. code-block:: yaml

    # name and allowed_ranges are required for all instruments
    name: "Example"
    allowed_ranges:
        observing_frequency:
            ranges: [(500.0-600.0),(700.0-800.0)]
            unit: GHz
        bandwidth: 
            ranges: [(10.9e4-1.8e8)]
            unit: Hz
    # Include all constant parameters required by your instrument module here
    custom_parameter_with_unit:
        values: 1.0
        unit: unit of custom parameter
    custom_parameter_without_unit:
        values: 4.7
    custom_parameter_with_two_values: 
        values: [30.0,40.0]
        unit: unit of custom parameter

There are a few key points to note about the format of the YAML file:

- Multiple frequency ranges can be defined, e.g. to define multiple bands.
- Although continuum cameras typically have a fixed observing frequency and bandwidth, it is necessary to define a range around these values for the AtLAST calculator.
- For spectrometers we recommend setting the bandwidth range from the highest spectral resolution to the maximum integrated bandwidth.
- All ranges for a given parameter must be expressed in the same unit. (i.e. unit cannot be GHz 
  for the first observing frequency range, Hz for the second, etc.)
- Any recognised `astropy units <https://docs.astropy.org/en/stable/units/index.html>`__ can be used for the unit entry. 
- If a parameter does not have a unit, the unit entry can be omitted.

The order of entries in the YAML file is not important, however the format
of the entries should be as shown above. For more details on the
format and content of the YAML file, the Default instrument YAML file could be taken as a template 
and the other instrument YAML files could be taken as examples of how these files could be customised.

Creating the instrument Python module
-------------------------------------
Secondly, a Python module should be created in the *classes* sub-directory with the
new instrument name. Following the example above, the name of the module file should 
be "Example.py" to be consistent with that of the YAML file and the name of the instrument 
class within it. The module should include a class with the name of the instrument 
that inherits from the base ``Instrument`` class. The module should also include any 
instrument specific parameters and methods that are required for the new instrument.
Following code block is a simple example on what the module could look like.

.. code-block:: python 

    """
    Example instrument parameters
    """        
    class Example(Instrument):
        def __init__(self, data):
            super().__init__(data)
            self._custom_parameter = data.custom_parameter
            self.another_custom_parameter = data.custom_parameter_with_unit

        ##################################
        # Instrument specific parameters #
        ##################################

        @property
        def custom_parameter(self):
            return self._custom_parameter

        @custom_parameter.setter
        def custom_parameter(self, value):
            self._custom_parameter = value

        ################################################
        # Additional instrument specific methods below #
        ################################################

        def calculate_system_temperature(self, obs_freq, bandwidth, eta_eff, 
                                     T_amb, T_sky, transmittance, n_pol):
            # Custom calculation for system temperature, 
            # otherwise default calculation can be used.
            system_temp = 1 * u.K # Example value

            self.T_sys = system_temp
            return system_temp

        def custom_calculation_method(self):
            """
            Performs a custom calculation for the Example instrument. 
            This is just an example method and an example comment.
            """
            calculation_result = self.custom_parameter * 2
            return calculation_result
        
The ``__init__`` method of the instrument class has a constructor parameter called ``data`` 
which contains the parameters set in the instrument YAML file. The user should not change 
the name of this parameter as it is required for the initialisation of the instrument class. 
The user should set the parameters from the YAML file as properties or variables in the
instrument class as shown in the example above for the parameter called ``custom_parameter``
and ``another_custom_parameter``.

Setting the ``custom_parameter`` as a property with a setter method allows easy 
access and update of this parameter. If there are any specific validation 
requirements for the parameter, the developer can also include validation within the
setter method. Using properties with setter methods are also useful if a method within
the instrument module needs to update the parameter value for any reason.

The parameters set in the instrument YAML file can be accessed in the instrument module 
via the ``data`` argument in the initialisation method. There is no reason that the developer
needs to set each instrument parameter as a Python property. However, as mentioned in the 
previous paragraph, doing so allows more complexity to be added to the parameter if required.
The parameters in the YAML file can be used in any way within the instrument module. 

Each instrument Python module must include a method with the name ``calculate_system_temperature`` 
that performs the calculation of system temperature for the instrument. The input parameters for 
this method should be the same as those shown in the example above, as these are the parameters 
that the calculator will be providing to the method when it is called within the calculation process. 
The developer can modify the calculation within the method as required for the new instrument, 
but the method should still be called ``calculate_system_temperature`` and it should still take 
the same input parameters as shown above. If there is no specific calculation required for the
instrument, the method can simply include the default calculation as shown below and in the 
*Default* instrument module. 

.. code-block:: python

    def calculate_system_temperature(self, obs_freq, bandwidth, eta_eff, 
                                     T_amb, T_sky, transmittance, n_pol):
        """
        Returns system temperature, following calculation in [doc]

        :return: system temperature in Kelvin
        :rtype: astropy.units.Quantity
        """
        self.T_rx = self.calculate_receiver_temp(obs_freq)
        system_temp = 1 / (eta_eff * transmittance) * \
            (self.T_rx
            + (eta_eff * T_sky)
            + ((1 - eta_eff) * noise_temperature(T_amb, obs_freq))
            )
        self.T_sys = system_temp
        return system_temp

Note that there is a line to assign the variable ``T_sys`` to the calculated system temperature. 
This is important as the calculator will use this variable for the sensitivity calculation. 
As mentioned earlier, if the new instrument requires a different calculation for system temperature, 
the developer can modify the method accordingly, but the calculated value should still be assigned the to ``T_sys``.
The ``T_sys`` variable should be an *astropy* quantity with units of Kelvin (or its equivalent in other units).

For KID instruments, we have found that the system temperature can be defined based on the Noise Equivalent Power as (where the efficiencies may need to be adapted depending on the instrument):

.. math::
    T_\mathrm{sys} = \frac{\mathrm{NEP}}{k\,\eta_\mathrm{chip}\,\eta_\mathrm{co}\,\eta_\mathrm{eff}\,t_\mathrm{r}\,\sqrt{2n_\mathrm{pol}\,\Delta\nu} } \label{etsysmkid}

where

* :math:`\eta_\mathrm{eff}` is the forward efficiency
* :math:`\eta_\mathrm{chip}` is the pixel efficiency
* :math:`\eta_\mathrm{co}` is the cold optics optical efficiency due to the Lyot stop illumination
* :math:`\mathfrak{t}` is the atmospheric transmittance, defined as :math:`\mathfrak{t} = \textrm{exp}^{(-\tau_{atm})}`
* :math:`n_\mathrm{pol}` is the number of polarisations being averaged over
* :math:`\Delta\nu` is the bandwidth
* The factor of 2 in front of :math:`n_\mathrm{pol}` is due to NEP being defined for 0.5s integrations whereas SEFD is defined for 1s integrations.

For instance, in the TIFUUN module, the system temperature is then defined as:

.. code-block:: python

    def calculate_system_temperature(self, obs_freq, bandwidth, eta_eff, 
                                     T_amb, T_sky, transmittance, n_pol):
        """
        Returns system temperature, following calculation in [doc]

        :return: system temperature in Kelvin
        :rtype: astropy.units.Quantity
        """
        # calculate power spectral density
        psdkid = constants.k_B * (self.eta_chip * (1 - self.eta_co) * noise_temperature(self.T_co, obs_freq) +
                self.eta_chip * self.eta_co * (1 - eta_eff) * noise_temperature(T_amb, obs_freq) +
                self.eta_chip * self.eta_co * eta_eff * T_sky
                )

        # calculate power absorbed by instrument
        pkid = (psdkid * n_pol * bandwidth) # assuming small bandwidth

        # calculate noise equivalent power
        nep = (sqrt(2 * pkid * constants.h * obs_freq +
                    2 * pkid**2 / (n_pol * bandwidth) +
                    4 * self.delta_g * pkid / self.eta_pb))

        system_temp = (nep / (constants.k_B * eta_eff * transmittance * \
               self.eta_chip * self.eta_co * \
               sqrt(2 * n_pol * bandwidth))).to(u.K)
        
        self.T_sys = system_temp
        return system_temp

For more detail on how to construct the module, the Default instrument Python module
could be taken as the base example. Below are different types of instrument categories
where the individual Python modules could be taken as an example on how a new instrument 
module in the same category could be customised:

    - Heterodynes *(FINER, SEPIA, CHAI, ALMA WSU, ALMA, SRT Q band)*
    - Continuum/LEKID *(MUSCAT, MISTRAL)*
    - IFU/MKID *(TIFUUN)*

Modifying the configuration file to add the new instrument
-----------------------------------------------------------
Thirdly, three lines should be modified in :ref:`config.py <atlast-sc-instruments-module>` where they are 
indicated within the configuration file with *# TODO* comments:

- a new dictionary should be created
- the instrument should be added to the available_instruments list
- the instrument should be added to instrument_order_preference list

In the initialisation method, a dictionary containing pointers to the new instrument's Python module 
and YAML file name should be added in similar format to the existing instruments. 

.. code:: python

    default_instrument = {'class': 'Default.py', 'data': 'Default.yaml'}
    # TODO: Add your custom instrument here.

After creating the dictionary variable for the new instrument, it should be added 
to the ``available_instruments`` list.

.. code:: python
    
    available_instruments = [
        default_instrument,
        # TODO: Add your custom instrument here.
    ]

There is then a section in the configuration file where the default order of the instruments 
for the calculations is set. The new instrument should be added to this list in the place that is
preferred by the user. A newly created ``Calculator`` instance uses this list as its default instrument
preference order. 

.. code:: python

    self._instrument_order_preference = ["inst1", "inst2", "inst3", 
                              "inst4", your custom instrument name]

Note that when the calculator is reset, the ``instrument_order_preference`` does not get reset
to the default order, but remains as it was set by the user. For more see the :ref:`user guide <section_instrument_priority_order>`

.. code:: python
    
    from atlast_sc.calculator import Calculator

    calculator = Calculator()
    calculator.instrument_order_preference = [your custom instrument name, "inst1", "inst2", "inst3",
                                "inst4"]


Add the new instrument to the documentation
-------------------------------------------
Once the new instrument is added to the calculator, the documentation should be updated to include
a page for the new instrument in the ``/docs/source/calculator_info/instruments/`` directory. This should include a description 
of the instrument, references to literature on the instrument and provide a detailed explanation of 
the equations used to calculate the system temperature for the new instrument. The documentation should 
contain its operational ranges and any specific parameters it has for calculations. This will help users understand the capabilities
of the new instrument and how it can be used in their calculations.

Add a Jupyter notebook example for the new instrument
------------------------------------------------------
To additionally help users understand the capabilities of the new instrument, verify the calculator results, and how it can be used
in their calculations, developers can include a Jupyter notebook in the 
``Jupyter_Notebooks/Instrument_Walkthroughs`` directory. Our recommendation is to include information
on 

* how to set-up the calculator for this instrument

* quick demonstration of its typical usage

* in-depth exploration of the sensitivity calculation for this instrument including the noise contributions from the instrument, the telescope and the environment.

Please see the other walkthroughs in that directory for examples.

Summary
-------
To recap, adding a new instrument requires the following files:

* a YAML file with the instrument name, allowed ranges and any constants required by the system temperature calculation
    ``/atlast_sc/instruments/data/Example.yaml``
* a python module with the functions necessary to calculate the system temperature
    ``/atlast_sc/instruments/classes/Example.py``
* a modified config.py file that includes the new instrument
    ``/atlast_sc/instruments/config.py``

We also recommend creating:

* a documentation file to describe the new instrument and explain the system temperature calculation for it
    ``/docs/source/calculator_info/instruments/example_tsys.rst``
* a Jupyter notebook that provides a demonstration of the new instrument
    ``/Jupyter_Notebooks/Instrument_Walkthroughs/Example_instrument_walkthrough.ipynb``