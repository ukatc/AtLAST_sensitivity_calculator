AtLAST package
^^^^^^^^^^^^^^

.. uml::

    @startuml atlast_sc_package

    left to right direction

    package "atlast_sc" as atlast_sc {
    }
    package "atlast_sc.calculator" as atlast_sc.calculator {
    }
    package "atlast_sc.core" as atlast_sc.core {
    }
    package "atlast_sc.parameters" as atlast_sc.parameters {
    }
    package "atlast_sc.instruments" as atlast_sc.instruments {
    }
    atlast_sc.calculator --> atlast_sc.core
    atlast_sc.calculator --> atlast_sc.parameters
    
    @enduml