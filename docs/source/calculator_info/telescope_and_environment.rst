Telescope and Environment parameters
------------------------------------------

.. list-table::
    :widths: 10 10 5 5 20
    :header-rows: 1

    * - Parameter
      - Label
      - Value
      - Unit
      - Permitted range or values
    * - Surface RMS
      - surface_rms
      - 25
      - micron
      - >0
    * - Dish radius
      - dish_radius
      - 25
      - m
      - 1-50 m
    * - Ambient temperature
      - T_amb
      - 270
      - K
      - >0
    * - Temperature of CMB
      - T_cmb
      - 2.726
      - K
      - Constant
    * - Forward efficiency
      - eta_eff
      - 0.95
      -
      - >0, <=1
    * - Illumination efficiency
      - eta_ill
      - 0.8
      -
      - >0, <=1
    * - Spillover efficiency
      - eta_spill
      - 0.95
      -
      - >0, <=1
    * - Lowered efficiency due to blocking
      - eta_block
      - 0.94
      -
      - >0, <=1
    * - Polarisation efficiency
      - eta_pol
      - 0.995
      - 
      - >0, <=1