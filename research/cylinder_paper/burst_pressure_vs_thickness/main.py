import os

from composite_cylinder_module.config_utils.cylinder_config import CompositeCylinderConfig
from composite_cylinder_module.vessel_analysis.runner import run_from_yaml

from composite_cylinder_module.vessel_analysis.load_analysis_plotting import plot_burst_pressure
from composite_cylinder_module.common import Load
from composite_cylinder_module.vessel_analysis.sweep_analysis import run_thickness_study

def main(config: dict):
    
    config_class = CompositeCylinderConfig(config)

    load = Load(inner_pressure=1.1, outer_pressure=0, axial_load=0, operating_temperature=0, reference_temperature=0)
    
    thicknesses, results = run_thickness_study(config_class, load)
    
    return plot_burst_pressure(
        thicknesses,
        results,
        config_class.plotting.x,
        config_class.plotting.y,
    )


if __name__ == "__main__":
    base_path = os.path.dirname(os.path.abspath(__file__))
    run_from_yaml(main, base_path)

# End