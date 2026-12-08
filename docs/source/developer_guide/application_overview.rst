Application overview
====================
The sensitivity calculator consists of the calculator itself (a Python package) and a web application view of the calculator.
An overview of each component is provided below.

The overall calculation process begins with the creation of a Calculator object which is initialised with a set of
default inputs. The user can then modify these inputs at will and run a calculation. Any unchanged parameters will 
continue to use their default values. If the calculator is used via the Python command line interface (CLI), any of 
the user input parameters can be changed before calculating the sensitivity/integration time. In the web user 
interface (UI), the first calculation is done  with the default values and any specified user input parameters will 
be considered within the calculations once the user clicks the "Calculate" button.

Given the input parameters, the application will choose instrument specific equations for calculating
sensitivity/integration time. The user can override instrument choice manually as described in the user guide
(see :ref:`Instrument Selection <instrument selection>` section).

The calculator
--------------

The ``atlast_sc`` Python package provides the sensitivity and integration-time
calculations. It also manages the parameter configuration used by the calculator,
including default values, allowed values and units, and validation of user input.
In addition, the package includes utilities for reading input data from files and
writing calculation output to files.

The sections below describe the package's modules and classes. For instructions
on using the ``atlast_sc`` Python package in an application or script, see the
:doc:`Python package user guide <../user_guide/using_the_calculator>`.

Packages and modules
^^^^^^^^^^^^^^^^^^^^
Below is an overview of each package and module included in the
``atlast_sc`` package. More detailed information on parameters and relationships is provided in the
:doc:`Public API <../code_docs/public_api>` and :doc:`UML diagrams <../code_docs/uml>`
sections.


Calculator module
+++++++++++++++++
This module contains the main ``Calculator`` class that provides the interface
for performing sensitivity and integration time calculations. A ``Calculator``
object may be instantiated with user input parameters, telescope and environment
parameters, and an optional fine-tuning setting. Alternatively, it can be
instantiated with the default configuration.


Core package
++++++++++++
This package contains the core modules (data, models, exceptions, utilities) and core classes 
(``ParameterSetup`` and ``Instrument``) used throughout the calculator. Together, these components
provide the data structures and functionality the calculator relies on to manage parameters and
perform calculations.


.. _atlast-sc-data-module:

**Data module**
~~~~~~~~~~~~~~~
The ``Data`` class stores all of the configuration information for each of the user input, 
telescope and environment parameters and subsequently derived parameters used in and by the calculator.

The ``Validator`` class provides methods for validating data provided to the calculator.


**Models module**
~~~~~~~~~~~~~~~~~
This module contains model definitions that describe the 
structure of the data provided to the calculator. It uses the ``pydantic`` library where
models within the module are inherited from the pydantic ``BaseModel``. Custom validation methods
within the models ensure that input data is of the right type and satisfies the
constraints defined in their respective models.

**Exceptions module**
~~~~~~~~~~~~~~~~~~~~~
This module contains the data validation exception and warning classes so that the user is 
informed about why their setup cannot generate a valid calculator setup or calculation output.

**Utility module**
~~~~~~~~~~~~~~~~~~
This is a utility module that contains classes and methods used 
throughout the application. The contents include helper methods for validating and updating parameters,
performing unit conversions, and file input/output methods for reading and writing data to files.


**Parameter setup**
~~~~~~~~~~~~~~~~~~~
This class provides a central access point for storing and retrieving values
for the parameters in the following groups:

- User input parameters
- Telescope and environment parameters
- Derived parameters

When a parameter is updated in its respective class, the new value of the parameter 
can be retrieved through this class. It provides access to all models used in 
calculations, computes the derived parameter values, and provides methods for
identifying applicable instruments. This class also stores a copy of the parameter 
values used to initialize the calculator, allowing the user to revert to the initial state.

It contains methods for choosing applicable instruments based on the user input 
parameters, and for validating the user input parameters against the allowed ranges for each 
instrument. The calculator accesses the instrument classes and their methods 
through this class. 

.. _atlast-sc-instruments-module:

Instruments package
++++++++++++++++++++
This package contains the instrument data and classes used in the calculator, as well as the
configuration class. The configuration class is the interface in which the developer can add 
a new instrument to the calculator, change the instrument preference order, and contains methods
for reading in the instrument data from the YAML files, validating the data, and populating the
instrument classes with the data.

Each instrument has a defined Python class under the *classes* directory, populated with 
information from its respective YAML file under the *data* directory. Each instrument class 
inherits from the base ``Instrument`` class in the core package, which contains methods and 
parameters common to all instruments. An instrument class can contain any instrument specific 
parameters and methods that are required for the calculations.

Parameters package
++++++++++++++++++
This package contains classes that logically group parameters for use in the calculations. 
The parameter classes are ``UserInputParams``, ``TelescopeEnvironmentParams``, and ``DerivedParameters``. 
These classes are accessed within the calculator through the ``ParameterSetup`` class in the core
package, and are used to store and access the values of each parameter within the parameter classes. 
The parameter classes provide access to parameter values and methods for validating and updating them.


**Derived parameter groups**
~~~~~~~~~~~~~~~~~~~~~~~~~~~~
This module contains classes that logically group parameters 
derived by the calculator for use in the calculations. Derived parameters are those that are dependent 
on the data provided to the calculator (user input and telescope and environmental properties). 
They are calculated at runtime when the calculator is instantiated, and when any of the 
modifiable parameters are updated.

The derived group classes are ``AtmosphereParams``, ``Efficiencies``, and
``Temperatures``. These classes support the calculator’s internal derivations 
and are not intended as part of its supported public API.”

.. _class structure:

Class Structure
^^^^^^^^^^^^^^^
General class structure can be visualised with the UML diagrams according to the legend
diagram below.

.. image:: imgs/classes/legend-for-diagrams.png
    :alt: Visualisation of legends for UML diagrams
    :align: center
    :width: 20%

The diagrams show how each of the classes are setup and how they depend on each other.

Calculation Service
+++++++++++++++++++
.. image:: imgs/classes/calculation-service.png
    :alt: Diagram of classes that make up the calculation service
    :align: center
    :width: 80%

Parameters
++++++++++
.. image:: imgs/classes/parameters.png
    :alt: Diagram of parameter classes that are used as input during calculation process
    :align: center
    :width: 40%

Derived Groups
++++++++++++++
.. image:: imgs/classes/derived-groups.png
    :alt: Diagram of derived classes that are used during calculation process
    :align: center
    :width: 50%

Utils
+++++
.. image:: imgs/classes/utils.png
    :alt: Diagram of utility classes
    :align: center
    :width: 70%

Models
++++++
.. image:: imgs/classes/models.png
    :alt: Diagram of model classes
    :align: center

Data
++++
.. image:: imgs/classes/data.png
    :alt: Diagram of data classes
    :align: center
    :width: 90%

Exceptions
++++++++++
.. image:: imgs/classes/exceptions.png
    :alt: Diagram of exception classes
    :align: center
    :width: 70%

Integration Overview
--------------------
The overall calculation process is starts with a creation of a Calculator object using the
Calculator class. Initially, the calculator object is created with default values (unless
initialised with custom values). If the calculator is used via the Python CLI, any of the user 
input parameters can be changed before calculating the sensitivity/integration time. If 
parameters are not changed, the calculations will be done with default values. In the web UI, 
the first calculation is done with the default values and any specified user input parameters 
will be considered within the calculations once the user clicks the "Calculate" button. 

The application will choose an instrument to use for calculating 
sensitivity/integration time according to the user input parameters. The user can also change
the chosen instrument manually. For more details about the instrument selection 
process refer to the :ref:`Instrument Selection <instrument selection>` section.

Once the instrument has been selected by the appropriate method, the calculator will use any 
instrument specific equations or parameters -where available- to calculate sensitivity/integration 
time. These instrument specific equations or parameters would have been defined within the
relative instrument YAML files and classes. 

.. _instrument selection:

Instrument Selection
--------------------

The calculator will consider instrument specific equations if an instrument is applicable to the 
user input parameters.However, instrument selection is done slightly differently in the Python CLI 
and the web UI.

In the CLI, the instrument selection is executed when the user inputs observing frequency and/or
bandwidth values. The calculator will automatically choose the first applicable instrument according to 
the user input parameters. If there are no applicable instruments, the calculator will proceed with 
the Default instrument. If the user has specified an instrument preference order, the calculator 
will use the first applicable instrument in the list. If the user wants to override the instrument 
selection, they can do so by following the :ref:`instrument selection instructions <section_instrument_selection>` 
in the User Guide. The calculator will update the chosen instrument according to user specification 
after validating the instrument operational ranges against the user input parameters. 

However, it should be noted that observing frequency and bandwidth should be specified before selecting 
an instrument due to the nature of instrument selection validation process. In the case where the user 
attempts to select an instrument before specifying the appropriate observing frequency and bandwidth 
values, the calculator will return a validation error and the instrument selection will not be updated.
The applicable observing frequency and bandwidth ranges for each instrument along with some
other information about the instruments can be accessed by listing the instruments on the CLI via
``calculator.list_instruments``.

In the web UI, the instrument specific equations are only considered if the instrument is selected on the 
right side of the interface. The calculation will only be performed when the user input parameters correspond
to the selected instrument. Different to the CLI, the calculator in the web UI does not automatically choose an
applicable instrument. 

The web application
-------------------
The web client has three parts: a FastAPI backend, a browser-based frontend built with
HTML, CSS, and JavaScript, and a versioned REST API. The backend renders the frontend
with the `Jinja templating engine <https://jinja.palletsprojects.com/en/3.1.x/>`__.
The page's JavaScript uses AJAX requests to send JSON to the API and update the
calculator interface with the returned results.

When a browser requests the application root (``/``), FastAPI renders the calculator
page and provides the available instrument names. Template context processors supply
the page with parameter defaults, units, allowed ranges, validation messages, and
application and API version information. The backend also serves the frontend's
static resources and JavaScript files.

Calculation requests are validated against Pydantic request models. User input
parameters are sent with a value and unit; the request also includes the selected
instrument and, for sensitivity calculations, whether the result should be expressed
as brightness temperature. The backend converts supported special units, creates a
calculator using the submitted user inputs and the default telescope and environment
parameters, and returns the calculated value and unit as JSON. Invalid inputs or an
instrument that does not support the requested frequency and bandwidth are reported
as validation errors on the frontend.

The versioned API exposes these endpoints (``<api_version>`` is derived from the
application package version):

* ``POST /<api_version>/sensitivity`` calculates sensitivity from the submitted
  integration time.
* ``POST /<api_version>/integration-time`` calculates integration time from the
  submitted sensitivity.
* ``GET /<api_version>/param-values-units`` returns parameter defaults, units,
  allowed ranges, and related validation metadata used to initialise the frontend.
* ``POST /<api_version>/set-instrument/convert-velocity`` converts a velocity
  bandwidth to its frequency equivalent.
* ``POST /<api_version>/set-instrument/applicable-instruments`` determines which
  instruments support the submitted observing frequency and bandwidth.
* ``GET /<api_version>/get-instrument/ranges?instrument_name=...`` returns an
  instrument's observing-frequency and bandwidth ranges.

FastAPI generates an OpenAPI schema for the REST API. Interactive documentation is
available at ``<app_url>/docs`` (Swagger UI) and ``<app_url>/redoc`` (Redoc), where
``<app_url>`` is the application's root URL, such as ``http://localhost:8000``.
