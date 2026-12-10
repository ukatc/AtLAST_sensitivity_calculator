web client
^^^^^^^^^^

.. uml::

    @startuml web_client_package

    top to bottom direction
    skinparam packageStyle rectangle
    skinparam nodesep 60
    skinparam ranksep 200

    package "web_client" as web_client {
      package "main.py" as web_client.main
      package "calculator.py" as web_client.calculator
      package "schemas.py" as web_client.schemas
      package "utils.py" as web_client.utils
      package "context_processors.py" as web_client.context_processors
      package "templates, scripts, and static assets" as web_client.frontend
    }

    package "atlast_sc" as atlast_sc {
      package "calculator.py" as atlast_sc.calculator
      package "core" as atlast_sc.core {
        package "data.py" as atlast_sc.core.data
        package "exceptions.py" as atlast_sc.core.exceptions
        package "parameter_setup.py" as atlast_sc.core.parameter_setup
        package "utils.py" as atlast_sc.core.utils
      }
    }

    web_client.main --> web_client.calculator
    web_client.main --> web_client.schemas
    web_client.main --> web_client.utils
    web_client.main --> web_client.context_processors
    web_client.main --> web_client.frontend
    web_client.main --> atlast_sc
    web_client.main --> atlast_sc.core.utils

    web_client.calculator --> atlast_sc.calculator
    web_client.calculator --> atlast_sc.core.data
    web_client.calculator --> atlast_sc.core.exceptions
    web_client.calculator --> atlast_sc.core.parameter_setup
    web_client.schemas --> atlast_sc.core.data
    web_client.utils --> atlast_sc.core.parameter_setup
    web_client.utils --> atlast_sc.core.utils
    web_client.context_processors --> atlast_sc.core.data
    web_client.context_processors --> atlast_sc

    @enduml
