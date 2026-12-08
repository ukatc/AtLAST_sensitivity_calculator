What's new in version 2
=======================

The AtLAST Sensitivity Calculator was first developed as part of the AtLAST Design Study (funded by the European Union's Horizon Europe research and innovation programme under grant agreement No. 951815). As part of the AtLAST2 Design Consolidation Project (funded by the European Union's Horizon Europe research and innovation programme under grant agreement No. 101188037), a new version of the code has been developed. The key objective of this new version is to provide a calculator that takes into account the variety of instruments that are being developed for current (sub-)mm telescopes so that science users can better constrain their science cases and instrument builders can better understand how their instruments will interact with the telescope and how best to improve their instruments to better satisfy the needs of the science community.

Representation of real instruments
++++++++++++++++++++++++++++++++++
Version 1 of the calculator assumed a generic coherent receiver with a receiver temperature linearly dependent on frequency. The sensitivity / integration time is dependent on the System Equivalent Flux Density (SEFD), which is given by (see the :doc:`sensitivity <../calculator_info/sensitivity>` page for more information):

.. math::
    SEFD = \frac{2kT_\mathrm{sys}}{\eta_\mathrm{A}A_\mathrm{g}}

where

* :math:`k` is the Boltzmann constant
* :math:`\eta_\mathrm{A}` is the dish efficiency
* :math:`A_\mathrm{g}` is the geometric dish area
* :math:`T_\mathrm{sys}` is the system temperature

The system temperature is then calculated as:

.. math::
    T_\mathrm{sys} = \frac{1}{\eta_\mathrm{eff} \mathfrak{t}} \times [T_\mathrm{rx} + (\eta_\mathrm{eff} T_\mathrm{sky}) + (1-\eta_\mathrm{eff}) O(\nu, T_\mathrm{amb})]

where

* :math:`\eta_{eff}` is the forward efficiency
* :math:`\mathfrak{t}` is the atmospheric transmittance, defined as :math:`\mathfrak{t} = \textrm{exp}^{(-\tau_{atm})}`
* :math:`T_{rx}` is the receiver temperature
* :math:`T_{sky}` is the sky temperature
* :math:`T_{amb}` is the ambient temperature

In this new version, we have worked with builders of (sub-)mm instruments to understand how to represent their instruments that have been or are being built for other telescopes in the code so that they can be used as examples of the different types of instrument that will be built for AtLAST. These instruments include high resolution heterodyne spectrometers, continuum cameras using Kinetic Inductance Detector (KID) technology and an Integrated Field Unit using KID technology. Initially, this included the following five instruments:

* CHAI
* FINER
* MUSCAT
* SEPIA
* TIFUUN

For the heterodyne instruments, we can represent their sensitivity the same way we did for the generic coherent receiver, but this time using measured receiver temperatures, which were provided by the instrument builders as either a constant per band or a parameterised equation for the dependence on frequency. KIDs have different noise properties. Noise in a KID-based system is better described by its noise equivalent power (NEP) than by a receiver temperature because the system's sensitivity depends on the sky and ambient temperatures. An equivalent system temperature for KID instruments can be defined as follows:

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

This system temperature can be used directly to calculate the system equivalent flux density (SEFD), as for heterodyne instruments. The same equation can then be used to calculate integration times and sensitivities for all the instrument types proposed for the observatory.

The generic receiver used in version 1 can still be accessed by selecting the instrument labelled 'Default'. However, note that this will not provide exactly the same results as before as improvements have been made to the treatment of temperatures in the code, as detailed :ref:`below <section_temperature_changes>`.

This introduction of instrument modules to handle the system temperature calculation led us to re-arrange the calculator so that the user input, telescope and environment parameters, in addition to receiver parameters, are passed to the instrument module for the chosen instrument, which calculates the system temperature and then returns this to the core calculator for the SEFD and final sensitivity equation. For more details on the instruments and their system temperature calculations see :doc:`the instrument overview <../calculator_info/instrument_overview>`. For information on how to make use of these in the command line interface see :ref:`the instrument selection <section_instrument_selection>` section. `Jupyter notebooks <https://github.com/ukatc/AtLAST_sensitivity_calculator/tree/main/Jupyter_Notebooks/Instrument_Walkthroughs>`__ are also provided to demonstrate their usage and to show users the underlying calculations for each instrument.

For the command line interface, the calculator has been designed to dynamically select an instrument based on the user input, specifically the observing frequency and bandwidth. For each instrument, the instrument builders have defined a range of observing frequencies and bandwidths over which it is appropriate. An instrument order preference sets which instrument gets chosen when more than one is selectable for the current user input parameters. This process means that if there is an instrument fit for the science case, it will be automatically chosen by the software. If not, the default noise limits will be used.

However, if the user wishes to choose a different instrument to the one that is dynamically selected, they also have that option. For a specific calculation, they can use :meth:`chosen_instrument <atlast_sc.calculator.Calculator.chosen_instrument>` to select a specific instrument (although errors will be given if the instrument is not available for the current observing frequency or bandwidth). They can also change the :meth:`instrument_order_preference <atlast_sc.calculator.Calculator.instrument_order_preference>` if they wish to ensure a given instrument is always chosen for the parameter space where it is valid.

The code has been designed to make it possible to add further instruments. This involves creating a module that calculates the system temperature, a text file that contains the relevant constants and operational observing frequencies and bandwidths, adding the new instrument to the configuration module, creating a documentation page and creating a Jupyter notebook to demonstrate the instrument. The workflow to achieve this is described in :doc:`adding a new instrument <../developer_guide/adding_new_instrument>`. This workflow has been tested by the teams behind the :doc:`MISTRAL continuum camera <../calculator_info/instruments/mistral_tsys>` and the :doc:`SRT Q Band heterodyne receiver <../calculator_info/instruments/SRTQband_tsys>`. We have also added the :doc:`ALMA and ALMA WSU receivers <../calculator_info/instruments/alma_tsys>` using this process.



Code refactor
+++++++++++++

.. image:: imgs/block-diagram.png
    :alt: Representation of how the instrument module interacts with the core code
    :align: center
    :width: 500px

As described above, each instrument type requires its own system temperature calculation. This necessitated
a restructuring of the code. The previous version of the calculator had a single system temperature module. This has now been split into core
calculator modules, instrument modules and parameter modules. This separation also allows the extension of
the functionality of the calculator to include new instruments and their unique parameters or 
functions without having to modify the core calculator code. Decoupling and separating the 
process of the calculator into different modules provides a clear structure that facilitates future updates.

The separation of the code into different modules has allowed us to improve the 
handling of parameter families. In version 1, all of the parameters were stored in a single
class. This was convenient for a single calculation flow, but as the code began to support different
types of calculations and their associated input sets, it became harder to distinguish user inputs,
telescope and environment parameters, and internally derived parameters in the old framework.
In this new version,
we have separated these into various classes, which makes it easier to understand the provenance of
each parameter and how it is used in the calculations. This separation also allows a
simple method to be specified for each of these classes, where the user can easily 
see the current values of all of the parameters in that class. 

As each instrument type needed its own system temperature calculation, we also needed
to store the parameters that are used in these calculations somewhere that makes logical
sense with respect to the core calculator. This has been achieved by creating a separate 
class for each instrument, which contains the parameters that are relevant to that instrument. 
This setup makes it trivial to add new instruments to the process in the future without 
having to modify the core calculator or the process by which the sensitivity is calculated.

Additionally, the calculated integration time or sensitivity was previously stored in the
same parameter as their relative user input. For example, if the user wanted to calculate
integration time, the resulting value would be stored in the same parameter as 
when the user enters an integration time if they wanted to calculate sensitivity. In the 
new version, the calculated integration time and calculated sensitivity are stored in separate
parameters from the user input equivalents to avoid confusion and overwriting of values. 
This also allows a different specification for the units of the user input 
and calculated values, for example, the user can provide a sensitivity in mJy for one 
equation and the calculated sensitivity value for another can be output in K.


Backwards Incompatibility
+++++++++++++++++++++++++

Users should note that some of these changes have resulted in some backwards incompatibility. Anyone who has code that used the previous version of the calculator will need to update any commands related to setting or viewing parameters. 

The parameters are now stored in the classes ``user_input``, ``telescope_and_environment`` and ``derived_parameters`` rather than directly in the calculator class. For instance, in version 1, a user input parameter could be changed by calling:

.. code-block:: python

    calculator.bandwidth = 50*u.GHz

whereas in version 2 this now needs to be:

.. code-block:: python

    calculator.user_input.bandwidth = 50*u.GHz   

Similarly, the class needs to be included when checking the current value of each parameter, e.g.:

.. code-block:: python

    print(calculator.telescope_and_environment.eta_eff)
    print(calculator.derived_parameters.T_sky)

The full list of parameters in each class is shown in :doc:`Inputs to the Calculation <../calculator_info/calculation_inputs>`.

The way in which the current parameters can be displayed has also changed. Previously it was necessary to use ``print()``:

.. code-block:: python

    print(calculator.user_input)
    print(calculator.instrument_setup)
    print(calculator.derived_parameters)

Now there is a .show() method for each of these classes:

.. code-block:: python

    calculator.user_input.show()
    calculator.telescope_and_environment.show()
    calculator.derived_parameters.show()

Unit conversions
++++++++++++++++
In version 1 of the calculator, each of our user inputs only accepted one type of unit (frequency (Hz) for observing frequency and bandwidth, flux density (Jy) for sensitivity, time (s) for integration time and degrees for elevation, with number of polarisations and weather being unitless). For the narrow channels common in spectral line observations, it is often useful to specify channel width as a velocity and sensitivity as a brightness temperature. The calculator now accepts bandwidth in m/s or km/s and sensitivity in mK or K using Astropy units, for example:

.. code-block:: python

    calculator.user_input.bandwidth = 0.1 * (u.km / u.s)
    calculator.user_input.sensitivity = 0.003 * u.K

If the user is providing an integration time and wants to output the sensitivity in terms of a brightness temperature, this can be done using:

.. code-block:: python

    calculator.calculate_sensitivity(brightness_temperature=True)

In the code, bandwidth and sensitivity are still stored as frequency (Hz) and flux density (Jy), respectively. However, we do also provide helpful utilities to allow the user to do their own conversions:

.. code-block:: python

    print(calculator.convert_flux_density_to_brightness_temperature(50 * u.mJy))
    print(calculator.convert_brightness_temperature_to_flux_density(300 * u.mK))

    print(calculator.convert_frequency_to_velocity(65 * u.Hz))
    print(calculator.convert_velocity_to_frequency(40 * u.m / u.s))

For more details see the section on :ref:`unit conversions <section_unit_conversions>`.

Web client updates
++++++++++++++++++
The web client can be run locally and is also available on the `AtLAST website <https://senscalc.atlast.uio.no/>`__. The above implementations for the new instruments and the unit conversions have been propagated into the web client, which now includes an instrument selection box. As well as allowing the user to select the instrument they desire, it provides information on the instruments available for the current observing frequency and bandwidth and the applicable parameter ranges for the currently selected instrument, as well as a link to this documentation for more information. Error messages are provided if the user selects an instrument that does not fit with the currently selected frequency and bandwidth. Extra information has also been added to describe each of the input parameters. Below we show versions 1 and 2 of the web client for a comparison.

.. image:: imgs/web-v1.png
    :alt: Version 1 of the web client
    :align: center
    :width: 700px

.. image:: ../user_guide/imgs/web-v2.png
    :alt: Version 2 of the web client
    :align: center
    :width: 700px

API Updates
+++++++++++
This version includes several API changes that reflect the revised code structure. The web client
now separates instrument-related operations from sensitivity calculations, allowing the interface
to retrieve the instruments that are compatible with a given observing configuration and to obtain
the supported parameter ranges for each instrument. Additional requests are used to convert values
between compatible units, ensuring that instrument selection and unit handling can respond to
changes made in the input fields.

.. _section_temperature_changes:

Changes to the treatment of temperatures
++++++++++++++++++++++++++++++++++++++++
During the process of working with the instrument builders to understand their instruments, we discovered that there were a few inconsistencies with the original equations for the system temperature, which required the following changes:

* The contribution from the cosmic microwave background (CMB) was being counted twice as it was included in the output from the *am* code and also again in our equation for the sky temperature. We changed this so that it is only included in the sky temperature equation and not in the *am* code output. This change has the greatest effect at the lowest frequencies, where it can reach 15%.
* The CMB temperature was not being multiplied by the transmittance. This factor has now been added.
* All of the temperatures that contribute to the noise should be Rayleigh-Jeans brightness temperatures, as described in, e.g., section 13.2.1 of Interferometry and Synthesis in Radio Astronomy. The previous version has been using thermodynamic brightness temperatures instead, so we have changed the *am* code output to ensure that our atmospheric temperature is a Rayleigh-Jeans brightness temperature and adapted our CMB temperature and ambient temperature using equation 10 from ALMA memo 602. Note that the receiver temperature remains unchanged as it was already defined as a Rayleigh-Jeans brightness temperature.

The following plot shows the ratio between the final system temperature after taking into account these changes compared to the original system temperature from version 1 of the code. From this we can see that, for most frequencies, the new results are within 10% of the previous values. This means that estimates made with the previous version are still good estimates given that many other aspects of the telescope will not be known to this level of accuracy until the telescope is built. 

.. image:: imgs/ratio_tsys.png
    :alt: Ratio of new system temperature to old system temperature
    :align: center
    :width: 300px

Dependency updates
++++++++++++++++++
Version 1 of the calculator was written in 2023 for Python 3.10. This version of Python is no longer supported. To ensure compatibility with currently supported versions of Python, we have updated a number of our dependencies:

* python 3.10 => 3.13
* astropy 5.1 => 7.2
* numpy 1.23 => 2.1
* scipy 1.9 => 1.14
* pydantic 1.10 => 2.12

For developers, a number of other dependencies were updated for compatibility reasons. See the `environment.yml` file for details.
