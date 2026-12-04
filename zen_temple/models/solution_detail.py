import os

from pydantic import BaseModel
from zen_garden.postprocess.results import Results

from ..config import config
from ..versions import get_variable_name
from .scenario_detail import ScenarioDetail


class SolutionDetail(BaseModel):
    """
    SolutionDetail is the model that includes all the detail information of a solution. This includes the ScenarioDetail for all scenarios of a solution.
    """

    name: str
    folder_name: str
    scenarios: dict[str, ScenarioDetail]
    version: str
    objective: str

    @staticmethod
    def from_path(path: str) -> "SolutionDetail":
        """
        Generator that instantiates a SolutionDetail given the path of a solution.
        It creates a Solution-instance of ZEN Gardens solution class and extracts the necessary dataframes from this solution.

        :param path: Path to the results folder.
        """
        name = os.path.split(path)[-1]
        relative_path = os.path.relpath(path, start=config.SOLUTION_FOLDER)
        results = Results(path)
        results_version = results.get_analysis().zen_garden_version
        scenario_details = {}

        for scenario_name, scenario in results.scenarios.items():
            reference_carriers = {
                str(key): val
                for key, val in results.get_unprocessed_result(
                    get_variable_name("set_reference_carriers", results_version),
                    scenario_name=scenario_name,
                )
                .to_dict()
                .items()
            }

            df_input_carriers = results.get_unprocessed_result(
                get_variable_name("set_input_carriers", results_version),
                scenario_name=scenario_name,
            )

            df_output_carriers = results.get_unprocessed_result(
                get_variable_name("set_output_carriers", results_version),
                scenario_name=scenario_name,
            )

            edges = results.get_unprocessed_result(
                get_variable_name("set_nodes_on_edges", results_version),
                scenario_name=scenario_name,
            )

            carriers_input_dict = {
                str(key): [v for v in val.split(",") if v != ""]
                for key, val in df_input_carriers.to_dict().items()
            }
            carriers_output_dict = {
                str(key): [v for v in val.split(",") if v != ""]
                for key, val in df_output_carriers.to_dict().items()
            }
            edges_dict = {str(key): val for key, val in edges.to_dict().items()}
            carriers = sorted(
                {c for cs in carriers_input_dict.values() for c in cs}
                | {c for cs in carriers_output_dict.values() for c in cs}
            )

            scenario_details[scenario_name] = ScenarioDetail(
                system=scenario.system,
                reference_carrier=reference_carriers,
                carriers=carriers,
                carriers_input=carriers_input_dict,
                carriers_output=carriers_output_dict,
                edges=edges_dict,
            )

        version = results.get_analysis().zen_garden_version
        if version is None:
            version = "0.0.0"

        objective = results.get_analysis().objective
        if objective is None:
            objective = ""

        return SolutionDetail(
            name=name,
            folder_name=str(relative_path),
            scenarios=scenario_details,
            version=version,
            objective=objective,
        )
