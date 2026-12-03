Instrument Overview
===================

At the current stage of development, we are a long way from knowing any precise details of the instrument suite available on AtLAST. Nevertheless, we expect to see a variety of spectrometers, IFUs and continuum cameras.

To go beyond these basic principles and approximate the future AtLAST instrument suite, we have worked with teams designing instruments for single-dish sub-mm and mm telescopes to understand their details and noise properties. This is in no way to suggest that these particular instruments will be available on AtLAST, but by representing these instrument types in our calculator, we aim to provide examples of what could be achieved by using the most cutting-edge instruments on a telescope with a 50m primary mirror.

Observing frequency and channel bandwidth ranges
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Each instrument has a specified range of observing frequencies, :math:`\nu`, and bandwidths, :math:`\Delta\nu`, (note by bandwidth here we mean either the continuum bandwidth or the desired single-channel spectral resolution) as shown in the table and plot below. The calculator will select the appropriate instrument based on the user input frequency and bandwidth, with the default coherent receiver being selected for any regions of parameter space not covered by the following instruments. For cases where two or more instruments overlap in parameter space, an arbitrary instrument will be selected. This can then be changed by the user as described in the :ref:`user guide <section_instrument_selection>`.

+------------------------------------------------+-----------+---------------------------------+-----------------------------------------------+---------------------------------------------------------------------------------------------------+
| Name                                           | Telescope | Observing Frequency (GHz)       | Bandwidth                                     | Project Page                                                                                      |
|                                                |           +----------------+----------------+-----------------------+-----------------------+                                                                                                   |
|                                                |           | Min            | Max            | Min                   | Max                   |                                                                                                   |
+================================================+===========+================+================+=======================+=======================+===================================================================================================+
| Wide band spectrometers                                                                                                                                                                                                                          |
+------------------------------------------------+-----------+----------------+----------------+-----------------------+-----------------------+---------------------------------------------------------------------------------------------------+
| :doc:`TIFUUN <instruments/tifuun_tsys>`        | ASTE      | 90             | 360            | 180 MHz               | 10 GHz                | `TIFUUN <https://zenodo.org/records/12202439>`__                                                  |
+------------------------------------------------+-----------+----------------+----------------+-----------------------+-----------------------+---------------------------------------------------------------------------------------------------+
| High resolution spectrometers                                                                                                                                                                                                                    |
+------------------------------------------------+-----------+----------------+----------------+-----------------------+-----------------------+---------------------------------------------------------------------------------------------------+
| :doc:`SRTQband <instruments/SRTQband_tsys>`    | SRT       | 33             | 50             | 28.8 kHz              | 1.5 GHz               | `SRT QBand <https://sites.google.com/a/inaf.it/pon-srt/home/o-r-2>`__                             |
+------------------------------------------------+-----------+----------------+----------------+-----------------------+-----------------------+---------------------------------------------------------------------------------------------------+
| :doc:`SEPIA <instruments/sepia_tsys>`          | APEX      | 272            | 376            | 62.5 kHz              | 64 GHz                | `SEPIA <https://www.apex-telescope.org/ns/observing/the-telescope/instruments/sepia/sepia345/>`__ |
+------------------------------------------------+-----------+----------------+----------------+-----------------------+-----------------------+---------------------------------------------------------------------------------------------------+
| :doc:`FINER <instruments/finer_tsys>`          | LMT       | 120            | 210            | 88 kHz                | 10.24 GHz             | `FINER <https://finerreceiver.github.io/>`__                                                      |
+------------------------------------------------+-----------+----------------+----------------+-----------------------+-----------------------+---------------------------------------------------------------------------------------------------+
| :doc:`FINER <instruments/finer_tsys>`          | LMT       | 210            | 360            | 88 kHz                | 10.24 GHz             | `FINER <https://finerreceiver.github.io/>`__                                                      |
+------------------------------------------------+-----------+----------------+----------------+-----------------------+-----------------------+---------------------------------------------------------------------------------------------------+
| :doc:`CHAI <instruments/chai_tsys>`            | CCAT      | 460            | 500            | 61 kHz                | 4 GHz                 | `CHAI <https://www.ccatobservatory.org/chai/>`__                                                  |
+------------------------------------------------+-----------+----------------+----------------+-----------------------+-----------------------+---------------------------------------------------------------------------------------------------+
| :doc:`CHAI <instruments/chai_tsys>`            | CCAT      | 780            | 820            | 61 kHz                | 4 GHz                 | `CHAI <https://www.ccatobservatory.org/chai/>`__                                                  |
+------------------------------------------------+-----------+----------------+----------------+-----------------------+-----------------------+---------------------------------------------------------------------------------------------------+
| Continuum cameras                                                                                                                                                                                                                                |
+------------------------------------------------+-----------+----------------+----------------+-----------------------+-----------------------+---------------------------------------------------------------------------------------------------+
| :doc:`MISTRAL <instruments/mistral_tsys>`      | SRT       | 77             | 103            | 1 GHz                 | 40 GHz                | —                                                                                                 |
+------------------------------------------------+-----------+----------------+----------------+-----------------------+-----------------------+---------------------------------------------------------------------------------------------------+
| :doc:`MUSCAT <instruments/muscat_tsys>`        | LMT       | 255            | 300            | 10 GHz                | 80 GHz                | `MUSCAT <https://muscat-docs.astro.cf.ac.uk/>`__                                                  |
+------------------------------------------------+-----------+----------------+----------------+-----------------------+-----------------------+---------------------------------------------------------------------------------------------------+
| ALMA Receivers                                                                                                                                                                                                                                   |
+------------------------------------------------+-----------+----------------+----------------+-----------------------+-----------------------+---------------------------------------------------------------------------------------------------+
| :doc:`ALMA / ALMA WSU <instruments/alma_tsys>` | ALMA      | 35             | 950            | 13.5 kHz              | 32 GHz                | `ALMA Science Portal <https://almascience.eso.org/>`__                                            |
+------------------------------------------------+-----------+----------------+----------------+-----------------------+-----------------------+---------------------------------------------------------------------------------------------------+

Information for the ALMA and ALMA WSU receivers is shown in a separate table on their :doc:`page <instruments/alma_tsys>`.

.. image:: imgs/bandvsfreq_extended.png
    :alt: Bandwidth vs. frequency parameter space of the supported instruments
    :align: center
    :width: 500px

System temperatures
^^^^^^^^^^^^^^^^^^^
Each instrument has a module to calculate its system temperature :math:`T_\mathrm{sys}` that fits into the following equation for the System Equivalent Flux Density that is required for the final :doc:`sensitivity calculation <sensitivity>`:

.. math::
    SEFD = \frac{2kT_\mathrm{sys}}{\eta_\mathrm{A}A_\mathrm{g}}

where

* :math:`k` is the Boltzmann constant
* :math:`\eta_\mathrm{A}` is the dish efficiency
* :math:`A_\mathrm{g}` is the geometric dish area

The system temperature is calculated based on the user input parameters as well as parameters for the telescope, environment and the instrument itself. More information on the instruments and a detailed explanation of the equations used to calculate their system temperatures can be found in the following pages.

.. toctree::
    :glob:

    instruments/*_tsys
