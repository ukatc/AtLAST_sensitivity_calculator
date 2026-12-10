atlast_sc
^^^^^^^^^

.. uml::

    @startuml atlast_sc_package

    left to right direction
    skinparam packageStyle rectangle
    skinparam nodesep 60
    skinparam ranksep 200

    package "atlast_sc" as atlast_sc {
      package "calculator.py" as atlast_sc.calculator

      package "core" as atlast_sc.core {
        package "data.py" as atlast_sc.core.data
        package "instrument.py" as atlast_sc.core.instrument
        package "models.py" as atlast_sc.core.models
        package "parameter_setup.py" as atlast_sc.core.parameter_setup
      }

      package "instruments" as atlast_sc.instruments {
        package "config.py" as atlast_sc.instruments.config
        package "classes" as atlast_sc.instruments.classes
        package "data (YAML)" as atlast_sc.instruments.data
      }

      package "parameters" as atlast_sc.parameters {
        package "derived_groups.py" as atlast_sc.parameters.derived_groups
        package "derived_parameters.py" as atlast_sc.parameters.derived_parameters
        package "telescope_and_environment_parameters.py" as atlast_sc.parameters.telescope_and_environment_parameters
        package "user_input_parameters.py" as atlast_sc.parameters.user_input_parameters
      }

      package "static/lookups" as atlast_sc.static.lookups
    }

    atlast_sc.calculator --> atlast_sc.core.data
    atlast_sc.calculator --> atlast_sc.core.parameter_setup
    atlast_sc.calculator --> atlast_sc.parameters.derived_parameters
    atlast_sc.calculator --> atlast_sc.parameters.user_input_parameters
    atlast_sc.calculator --> atlast_sc.parameters.telescope_and_environment_parameters

    atlast_sc.core.instrument --> atlast_sc.core.data
    atlast_sc.core.models --> atlast_sc.core.data
    atlast_sc.core.parameter_setup --> atlast_sc.core.models
    atlast_sc.core.parameter_setup --> atlast_sc.instruments.config
    atlast_sc.core.parameter_setup --> atlast_sc.parameters.derived_groups

    atlast_sc.instruments.config --> atlast_sc.core.instrument
    atlast_sc.instruments.config --> atlast_sc.instruments.classes
    atlast_sc.instruments.config --> atlast_sc.instruments.data
    atlast_sc.instruments.classes --> atlast_sc.core.instrument
    atlast_sc.instruments.classes --> atlast_sc.parameters.derived_groups

    @enduml
