Application overview
====================
The sensitivity calculator consists of the calculator itself (a Python package) and a web application view of the calculator.
An overview of each component is provided below.

The overall calculation process begins by creating a ``Calculator`` object with default inputs.
Users can change these inputs before running a calculation. Any unchanged parameters retain their
default values. In the web user interface (UI), the calculator uses the current input values when
the user clicks the "Calculate" button. Here, the first calculation is done with the default values and any specified user input parameters will be considered within the calculations once the user clicks the “Calculate” button.  If the calculator is used via the Python command line interface (CLI), any of the user input parameters can be changed before calculating the sensitivity/integration time.

Given the input parameters, the application will choose instrument specific equations for calculating
sensitivity/integration time. The user can override instrument choice manually as described in the user guide
(see :ref:`Instrument Selection <instrument selection>`).

.. .. TODO::

..     **ILGIN TO FOLLOW-UP**

..     Based on the comments about removing the free-floating Python files (ASC-127), I assume this section will need
..     a lot of revision?

..     Could this also be moved to become part of the :doc:`Repository Overview <repository_overview>`, since the first
..     section of the repository overview is the ``atlast_sc`` section?

The calculator
--------------

The ``atlast_sc`` Python package contains the code that performs the sensitivity and
integration time calculations. It additionally configures
default and allowed values and units for the parameters used by the calculator,
and performs validation on data provided to the calculator. It
also provides utility tools for reading input data from a file and writing output
to file.

The following documentation describes the contents of the python package,
information on using the Python package is provided :doc:`through this link to the user guide <../user_guide/using_the_calculator>`.

Modules
^^^^^^^
Below is an overview description of each of the packages and modules included in the
``atlast_sc`` package. More detailed information on parameters and relationships is provided in the
:doc:`Public API <../code_docs/public_api>` and :doc:`UML diagrams <../code_docs/uml>`
sections.

calculator
++++++++++
This module contains the main ``Calculator`` class that provides the interface
for performing sensitivity and integration time calculations. A ``Calculator``
object may be instantiated with user input parameters, telescope and environment
parameters, and finetune constructor. Alternatively, it can be instantiated with
the respective default constructors.

It provides methods exclusively for calculating sensitivity and integration time.
It retrieves parameter sets, including user inputs, telescope and environmental
conditions, and derived parameters through the parameter setup object. This design
simplifies the process for users by providing a unified interface to access information 
from each parameter class. This module also allows the user to modify instrument preference
order and select a specific instrument to use in the calculations. 

core
++++
This package contains the core classes that are used throughout the calculator. The core 
classes include the ``ParameterSetup``, ``Data``, ``Validator``, ``Instrument``, various 
model, exception, and utility classes. It serves as the foundation location for the
calculator functionality, providing the necessary structure for performing calculations 
and managing parameters. 

parameter_setup
+++++++++++++++
This class resides in the ``core`` package and serves as a centralised container for storing and
accessing the values of each parameter in the following parameter classes:
- user input parameters
- telescope and environment parameters
- derived parameters

When a parameter is updated in its respective class, the new value of the parameter 
can be retrieved through this class. It provides access to all models used in 
calculations and methods for operations related to identifying applicable instruments. 
This class also stores a copy of the parameter values used to initialize the calculator, 
allowing the user to revert to the initial state.

It also contains methods for choosing applicable instruments based on the user input
parameters, and for validating the user input parameters against the allowed ranges for each 
instrument. The calculator will use the first applicable instrument for calculations, and if 
there are no applicable instruments, it will proceed with the Default instrument. The calculator
will be accessing the instrument classes and their methods through this class.

.. _atlast-sc-data-module:

data
++++
The ``Data`` class stores all of the configuration information for each of the user input, 
telescope and environment parameters and subsequently derived parameters used in and by the calculator.

The ``Validator`` class provides methods for validating data provided to the calculator.

They both reside in the ``core`` package.


models
++++++
This module resides in the ``core`` package and contains model definitions that describe the 
structure of the data provided to the calculator. The module uses the ``pydantic`` library; 
models within the module inherit from the pydantic ``BaseModel``. Custom validation methods
within the models ensure that input data is of the right type and satisfies the
constraints defined in the ``data.Data`` class.

.. _atlast-sc-instruments-module:

exceptions
++++++++++
This module resides in the ``core`` package and contains the data validation exception and 
warning classes so that the user is informed about why their setup cannot generate a valid output.

utils
+++++
This is a utility module that resides in the ``core`` package and contains classes and methods used 
throughout the application. The contents include helper methods for validating and updating parameters,
performing unit conversions, and file input/output methods for reading and writing data to file.

instruments
+++++++++++
This module contains the instrument data and classes used in the calculator, as well as the
configuration class. The configuration class is the interface in which the developer can add 
a new instrument to the calculator, change the instrument preference order, and contains methods
for reading in the instrument data from the YAML files, validating the data, and populating the
instrument classes with the data.

Each instrument has a defined Python class under the *classes* directory, populated with 
information from its respective YAML file under the *data* directory. Each instrument class 
inherits from the base ``Instrument`` class in the core package, which contains methods and 
parameters common to all instruments. An instrument class can contain any instrument specific 
parameters and methods that are required for the calculations.

parameters
++++++++++
This module contains classes that logically group parameters for use in the calculations. 
The parameter classes are ``UserInputParams``, ``TelescopeEnvironmentParams``, and ``DerivedParameters``. 
These classes are accessed within the calculator through the ``ParameterSetup`` class in the core
package, and are used to store and access the values of each parameter within the parameter classes. 
The parameter classes also contain methods for validating and updating parameter values, and 
performing unit conversions when necessary.

derived_groups
++++++++++++++
This module is in the ``parameters`` package and contains classes that logically group parameters 
derived by the calculator for use in the calculations. Derived parameters are those that are dependent 
on the data provided to the calculator (user input and telescope and environmental properties). 
They are calculated at runtime when the calculator is instantiated, and when any of the 
independent parameters are updated.

The derived group classes are ``AtmosphereParams``, ``Efficiencies``, and
``Temperatures``. Although these classes are accessible via the public API, they
are primarily intended to be used internally.

.. _class structure:

Class Structure
^^^^^^^^^^^^^^^
General class structure can be visualised with the UML diagrams below.

The below diagram shows how each of the parameter classes depend on each other and how the 
ParameterSetup class acts as the container for the current state of each parameter class.

.. image:: imgs/parameter_classes.png
    :alt: Diagram of parameter classes that make up the calculation process
    :align: center

Integration Overview
--------------------
The overall calculation process starts by creating a ``Calculator`` object. Calculator objects
start with default values unless initialised using values from an input file. When using calculator
objects through the Python command line interface (CLI), users can change inputs before calculating sensitivity or integration
time. If parameters are not changed, the calculation uses the initial values. In the web UI, the
calculator uses the current input values when the user clicks the "Calculate" button.

The application chooses an instrument for the sensitivity or integration time calculation based on
the user inputs. Users can also change the chosen instrument manually. See
:ref:`Instrument Selection <instrument selection>` for details.

Once the instrument has been selected by the appropriate method, the calculator will use any 
instrument specific equations or parameters -where available- to calculate sensitivity/integration 
time. These instrument specific equations or parameters would have been defined within the
relative instrument YAML files and classes. 

.. _instrument selection:

Instrument Selection
--------------------
Instrument selection in both the python and web interfaces is executed in the background
when the user inputs observing frequency and bandwidth values in the boxes specified and
clicks the "Calculate" button, and validates the instrument choice against its operational ranges.
In the case where the user input parameters correspond to more than one instrument, the 
calculator will choose the first applicable instrument. If there are no applicable instruments,
the calculator will proceed with the Default instrument. 

On the CLI, the user can override an instrument selection. Because of the internal validation, user input
observing frequency and bandwidth should be specified before selecting an instrument or overriding default selections.
In the case where the user attempts to
select an instrument before specifying the appropriate observing frequency and bandwidth
values, the calculator will return a validation error.

The applicable observing frequency and bandwidth ranges for each instrument along with some
other information about the instruments can be accessed by listing the instruments on the CLI via
``calculator.list_instruments``.

.. _add new instrument:

Adding a New Instrument
----------------------------------------
The application is constructed in a specific way that allows new instruments to be added to the
calculation process. When an instrument needs to be added to the calculator, a couple of steps 
need to be executed within the *atlast_sc/instruments* directory. The process is detailed in the
:doc:`Adding a New Instrument <adding_new_instrument>` section of the developer guide. 

The web application
-------------------
The web client consists of a backend based on the `FastAPI web framework <https://fastapi.tiangolo.com/lo/>`__,
a standard, browser-based HTML/CSS/JavaScript frontend, and a REST API.

The FastAPI application renders the frontend using
the `Jinja templating engine <https://jinja.palletsprojects.com/en/3.1.x/>`__.

FastAPI also auto-generates an OpenAPI schema that can be used to render interactive,
browser-based documentation of the REST API. The documentation can be accessed via the following two URLs:

- ``<app_url>/docs`` to render with Swagger UI
- ``<app_url>/redoc`` to render with Redoc

where ``<app_url>`` is the root URL of the application (e.g., ``localhost:8000``).
