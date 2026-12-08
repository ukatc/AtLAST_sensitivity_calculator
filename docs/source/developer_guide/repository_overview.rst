Repository overview
===================

| **AtLAST_sensivity_calculator**
| ├── .github
| ├── am_code 
| ├── atlast_sc
| │   ├── ...
| ├── atlast_sc_tests
| │   ├── ...
| ├── dev_utils
| ├── docs
| │   ├── ...
| ├── fastapi_tests
| ├── web_client
| │   ├── ...
| ├── HISTORY.rst
| ├── LICENSE
| ├── makefile
| ├── README.md
| └── environment.yml
| 

GitHub actions
--------------
The ``.github`` directory contains a ``workflows`` directory where GitHub actions
configuration files are stored.

At present, linting, ``atlast_sc`` package testing, and testing of the FastAPI web
application are run as automated tasks using GitHub actions. Future work should
automate building and deploying the Python package and web application.

am_code
-------
| ├── **am_code**
| │   ├── configs
| │   └── output
| 

The ``am_code`` directory contains AM atmospheric modelling files and code that was 
used to generate a grid of atmospheric parameters used by the calculator. This 
directory could be removed from the repository.

atlast_sc package
-----------------
| ├── **atlast_sc**
| │   ├── core
| │   ├── instruments
| │       ├── classes
| │       ├── data
| │   ├── parameters
| │   ├── static/lookups
| │   └── calculator.py
| 

The ``atlast_sc`` directory contains all of the code and files that make up the
calculator Python package.

core
###########
Contains the core classes that are used throughout the calculator package. This includes 
classes that store configuration information, utility and validation classes
to aid in calculator functionality.

instruments
###########
Contains instrument data files and their respective Python classes, as well as the
configuration file to set each instrument up.

parameters
##########
Classes for each of the calculation parameter category.

static/lookups
##############
Tabular information files for parameters sky temperature (`T_atm`) and transmittance
(`tau_atm`).

atlast_sc tests
---------------
| ├── **atlast_sc_tests**
| │   ├── functional_tests
| │   └── unit_tests
| 

Unit and functional tests for the ``atlast_sc`` package are contained in the
``atlast_sc_tests`` directory.

Developer utilities
-------------------
The ``dev_utils`` directory should be used for any files or scripts that may be
useful to developers.

It currently contains an input data ``yaml`` file and a Python script that uses
the ``atlast_sc`` package. Note that this script is intended for doing quick checks
or demonstrations of the calculator. If should not be used for testing
the application. Test scripts for the ``atlast_as`` package are located in
the ``atlast_sc_tests`` directory.

Documentation
-------------
| ├── **docs**
| │   ├── source
| 

| ├── **source**
| │  ├── calculator_info
| │  ├── code_docs
| │  ├── developer_guide
| │  ├── user_guide
| 

The ``docs`` directory contains all the files and scripts used to generate (this)
documentation. The documentation is generated using Sphinx.

Web client
----------
| ├── **web_client**
| │   ├── scripts
| │   ├── static
| │   ├── templates
| 

The ``web_client`` directory contains all the web application files and scripts.

Web client tests
----------------
Unit tests for the FastAPI application are located in the ``fastapi_tests`` directory.

Changes from calculator v.1
----------------------------
The changes were delivered across ``2.0.0-beta`` (29 May 2026) and ``2.0.0``
(25 November 2026):

- **Modular architecture and instrument-specific calculations**
  
  The previous version used a single, streamlined calculation flow.
  The code was reorganised into a core, instruments, and parameters packages.
  
  User inputs, telescope and environment settings, and derived values are separated 
  into parameter classes. Instrument behaviour and data have moved into instrument-specific 
  Python modules and YAML files, making it easier to extend the calculator. 
  Each instrument module calculates its own system temperature, so the selected
  instrument supplies the instrument-specific value to be used by the calculator.
  
  The 2.0.0-beta version added modules for CHAI, FINER, MUSCAT, SEPIA, and TIFUUN; 
  version 2.0.0 added ALMA and ALMA WSU.

  The calculator can select an applicable instrument from the observing frequency
  and bandwidth, lets CLI users request an instrument and list instrument ranges,
  and checks that a requested instrument supports the inputs. 
  
  The default observing frequency changed from 100 GHz to 406 GHz. 
  
  See :ref:`Class Structure <class structure>`,
  :ref:`Instrument Selection <instrument selection>`, and
  :doc:`Add a New Instrument <adding_new_instrument>`.

- **CLI, units, and validation** 
  
  CLI users can supply custom telescope and environment parameters and specify
  an instrument preference order for overlapping instrument ranges. 
  
  Sensitivity can be displayed as either flux density or brightness temperature. 
  Bandwidth can be supplied as a velocity, and conversion helpers support conversions between
  frequency and velocity as well as between flux density and temperature. The backend
  recognises these special units during validation and converts all bandwidth values to Hz
  when comparing instrument ranges. 
  
  Validation was added for instrument choices and
  preference lists, with clearer errors for invalid or inapplicable choices.

- **Web client and REST API** 

  The interface was reorganised into a user input area and an instrument area. 
  
  Users can select an instrument, inspect its available ranges, and follow links 
  to instrument documentation. 
  
  The UI also displays the application version, supports sensitivity output in flux 
  density or brightness temperature, and checks the selected instrument against the 
  observing frequency and bandwidth. 
  
  The API gained requests for unit conversion, applicable-instrument
  checks, and instrument ranges; calculation requests also carry the selected
  instrument to the backend. 
  
  Additional web client updates include improved responsive layouts, a fix for 
  polarisation changes not enabling the Calculate button, and updated EU flag and 
  funding acknowledgement assets.

- **Testing, documentation, and packaging** 
  
  Tests and utilities were updated for the modular structure; coverage was added for 
  the new functionality and the FastAPI test suite was populated. 
  
  The test environment moved from Ubuntu 22.04 and Python 3.10 to Ubuntu 24.04 and 
  Python 3.13. 
  
  Documentation was expanded for the new package structure, instrument pages, special 
  units, instrument preference order, and conversion helpers. 
  
  Installation instructions were updated for the new dependency versions, and Docker 
  instructions were removed.

  The beta added a quickstart guide and initial instrument walkthrough notebooks.
  Version 2.0.0 added walkthrough notebooks for the newly added instruments and
  further updates to the user and developer guides.