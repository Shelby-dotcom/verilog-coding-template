"""
Example problem registry for verilog evaluation template.
For internal problems, use phinitylabs/verilog-eval-internal.
"""
import logging
from hud_controller.spec import ProblemSpec, PROBLEM_REGISTRY

logger = logging.getLogger(__name__)

# =============================================================================
# EXAMPLE PROBLEMS - For demonstration only
# =============================================================================

PROBLEM_REGISTRY.append(
   ProblemSpec(
       id="simple_dff",  # Must match your branch prefix
       description="""Complete the implementation in sources/dff.sv.
""",
       difficulty="easy",
       base="simple_dff_baseline",    # Branch names must match exactly
       test="simple_dff_test",
       golden="simple_dff_golden",
       test_files=["tests/test_simple_dff_hidden.py"],  # Path in repo!
   )
)
