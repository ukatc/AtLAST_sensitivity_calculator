Running the Calculator Within Python
====================================

The Sensitivity Calculator can be used as a standalone package in your
Python code. See the
:doc:`Installation Guide <python_package_installation>` for information on installing the sensitivity
calculator and creating a conda environment with the required python packages.

After the package has been successfully installed, the following workflow describes how to setup and perform
sensitivity or integration time calculations given weather, telescope and instrumentation settings and either a required sensitivity (to calculate
on source integration time) or an integration time (to calculate sensitivity).

Basic usage
-----------
After installing the package and creating the conda environment, follow these commands to import the calculator and required
packages and run simple time and sensitivity calculations for a given set of weather, telescope and instrument
parameters.

First, import the calculator package to interact with the calculator classes and methods:

.. code-block:: python

    from atlast_sc.calculator import Calculator


Since the sensitivity calculator depends on parameters being specified with units, you will also find
it useful to import ``astropy.units`` as this package is required for defining the user inputs:

.. code-block:: python

    import astropy.units as u


Next, initialise the calculator object. The Calculator class is the main interface to the sensitivity calculator, 
and provides a single point of access to all of the calculator's functionality. Initialising
a calculator object at the beginning of your python session ensures that your changes to setup parameters are
used consistently throughout.

.. code-block:: python

    calculator = Calculator()


The Sensitivity Calculator is pre-configured with default values for all
user input parameters. See :doc:`here <../calculator_info/calculation_inputs>` for
information on the calculation input parameters and their default values. You can also initialize the calculator with your own
input values. This is described in the section :ref:`input data`.

To see what values have already
been set, you can use:

.. code-block:: python

    calculator.user_input.show()



All input parameters can be updated manually, using the parameter names listed from ``calculator.user_input.show()``.
For example, to set the bandwidth after initialising the calculator:

.. code-block:: python

    calculator.user_input.bandwidth = 150*u.MHz

For narrow bandwidths, such as a channel width in a spectral line observation, specifying the width in km/s is often more useful. The calculator accepts bandwidths in velocity units and performs its calculations in frequency space.

All input parameters are validated by the calculator. You will see
an error if the values you provide are invalid (e.g., are out of a specified
range or have invalid units), and the calculator will warn you if (or when) the input
parameters force it into a configuration that mandates a different instrument.

With all of the input parameters set to meet your required calculation, including integration time, call the
:meth:`calculate_sensitivity <atlast_sc.calculator.Calculator.calculate_sensitivity>`
method to obtain the sensitivity as a flux density (in uJy, mJy or Jy):

.. code-block:: python

    calculated_sensitivity = calculator.calculate_sensitivity()

This can also be output as a brightness temperature (in mK or K):

.. code-block:: python

    calculated_sensitivity = calculator.calculate_sensitivity(brightness_temperature=True)

Alternatively, to obtain the integration time required having specified a sensitivity, call
:meth:`calculate_t_integration <atlast_sc.calculator.Calculator.calculate_t_integration>`:

.. code-block:: python

    calculated_t_int = calculator.calculate_t_integration()


If the calculated integration time or sensitivity is outside the permitted range
of values, the calculator will report a warning and the calculated value
will not be stored in the Calculator object.


Checking the parameters stored by the calculator
------------------------------------------------

The calculator stores the user input parameters, telescope and environment setup parameters, and
any derived or calculated parameters. You can output the current
parameters to the console as follows.

.. code-block:: bash

    # Check the user input parameters
    >>> calculator.user_input.show()
    bandwidth: 100.0 MHz
    elevation: 45.0 deg
    n_pol: 2.0
    obs_freq: 406.0 GHz
    sensitivity: 3.0 mJy
    t_int: 100.0 s
    weather: 25.0

    # Check the telescope and environment parameters
    >>> calculator.telescope_and_environment.show()
    T_amb: 270.0 K
    T_cmb: 2.726 K
    dish_radius: 25.0 m
    eta_block: 0.94
    eta_eff: 0.95
    eta_ill: 0.8
    eta_pol: 0.995
    eta_spill: 0.95
    surface_rms: 25.0 micron

    # Check the derived parameters
    >>> calculator.derived_parameters.show()
    T_atm: 243.8202986577273 K
    T_sky: 48.57281962348794 K
    T_sys: 205.82149141522652 K
    eta_a: 0.5931321480347472
    eta_s: 0.99
    sefd: 4.88003172682879e-24 J / m2
    transmittance: 0.8008347287626261

The current parameters may differ from those used in the most recent calculation. The calculator recalculates derived parameters each time the user inputs change, even though it does not automatically update previous calculations.

The user input and derived parameters can be output to a file as described in the :ref:`writing parameters to a file<section_writing_data>` section.

Resetting the calculator
------------------------

You can reset the user input parameters stored in the calculator to their initial values using the :meth:`reset <atlast_sc.calculator.Calculator.reset>` method:

.. code-block:: python

        # initialize the calculator with its default values
        calculator = Calculator.calculator

        # change the value of one of the parameters
        calculator.user_input.bandwidth = 150*u.MHz

        # reset the calculator
        calculator.reset()

        # check the bandwidth value stored in the calculator
        print('bandwidth', calculator.user_input.bandwidth)
        # expected output
        # bandwidth 100.0 MHz

.. _input data:

Initialising the Calculator with a dictionary
---------------------------------------------

The :class:`Calculator <atlast_sc.calculator.Calculator>` object accepts a dictionary as input.
First, create a dictionary with the input data you wish to use:

.. code-block:: python

    input_data = {
        't_int': {'value': 120, 'unit': 's'},
        'sensitivity': {'value': 0.01, 'unit': 'mJy'},
        'bandwidth': {'value': 7.5, 'unit': 'GHz'},
        'obs_freq': {'value': 200, 'unit': 'GHz'},
        'n_pol': {'value': 2},
        'weather': {'value': 25},
        'elevation': {'value': 25, 'unit': 'deg'}
    }

Next, create a new Calculator object, passing the ``input_data`` dictionary.

.. code-block:: python

    calculator = Calculator(input_data)

All values must be numeric (integer or float), and units (when required) must be presented as `astropy units <https://docs.astropy.org/en/stable/units/index.html>`__.
The Calculator will generate an error if any of the input parameter names are incorrect, values are given outside the ranges specified in the :doc:`user input section <../calculator_info/calculation_inputs>` or incorrect units are given. If any of the
parameters have not been manually set via the input data dictionary, the calculator will use the
appropriate default values and units.

The dictionary can be generated from an input file as described in :ref:`Reading data from an input file<section_reading_data>`.

.. _section_instrument_selection:

Instrument selection
--------------------

The AtLAST sensitivity calculator supports a range of instruments as described in the
:doc:`instrument overview <../calculator_info/instrument_overview>`. The calculator will
automatically pick an appropriate instrument based on the observing frequency and bandwidth.
The user will be notified whenever the instrument changes. For example:

.. code-block:: python

    >>> calculator.user_input.obs_freq = 270*u.GHz
    Instrument has been changed from Sepia to Finer.

The currently selected instrument can be checked using:

.. code-block:: python

    >>> calculator.chosen_instrument

The instrument can also be changed using the following (case insensitive) command:

.. code-block:: python

    >>> calculator.chosen_instrument = 'finer'



Choosing an instrument that is not appropriate for the current observing frequency and
bandwidth will result in an error, and a request for the user to either chose a different instrument
or update the observing frequency and/or bandwidth.

The observing frequency and bandwidth ranges for the instruments can be checked with:

.. code-block:: python

    >>> calculator.list_instruments()


.. _section_instrument_priority_order:

Instrument priority order
-------------------------

As a user, you can specify a particular order for the instruments to be considered when making 
calculations. Should you choose to specify an order, you can do it through the calculator object:

.. code-block:: python

    >>> calculator.instrument_order_preference = ['Finer', 'Chai', 'Default', 'Sepia', 'Tifuun', 
    >>> 'Muscat', 'Alma_wsu', 'Alma']

If you choose not to specify an order, the calculator will use the default order (``["Tifuun", "Muscat", "Mistral", "Finer", "Sepia", "Chai", "SRTQband", "Default", "Alma_wsu", "Alma"]``) 
when making calculations.

Not that there is no reset method for the instrument order preference.  To revert back to the default order, 
you can either create a new ``Calculator`` instance or simply change the instrument order preference of 
the ``Calculator`` object by setting a new value to the ``instrument_order_preference`` property.

.. _section_unit_conversions:

Conversion helper functions
---------------------------

Conversion between flux density and brightness temperature
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

If you wish to convert between flux density and brightness temperature, you can use the following helper
functions:

.. code-block:: python

    >>> temp = calculator.convert_flux_density_to_temperature(45 * u.uJy)
    >>> print(temp)
    9.66307063e-05 K

    >>> flux_density = calculator.convert_brightness_temperature_to_flux_density(300 * u.mK) 
    >>> print(flux_density)
    0.13970714405414847 Jy

Both methods can take a dish radius value as an optional parameter, otherwise the current value of `calculator.telescope_and_environment.dish_radius` is used:

.. code-block:: python

    >>> temp = calculator.convert_flux_density_to_brightness_temperature(2.5*u.mJy, 30 * u.m)


Conversion between velocity and frequency
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

If you wish to convert between velocity and frequency, you can use the following helper
functions:

.. code-block:: python

    >>> freq = calculator.convert_velocity_to_frequency(400 * u.m / u.s)
    >>> print(freq)
    56038.76799329 Hz

    >>> velocity = calculator.convert_frequency_to_velocity(600 * u.kHz)
    >>> print(velocity)
    4.2827494 km / s

Both methods can take an observing frequency value as an optional parameter, otherwise the current value of `calculator.user_input.obs_freq` is used:

.. code-block:: python

    >>> freq = calculator.convert_velocity_to_frequency(40 * u.km / u.s, 230 * u.GHz)
