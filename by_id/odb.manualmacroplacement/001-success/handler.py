from librelane.steps import OdbpyStep


def handle(step):
    class Verify(OdbpyStep):
        id = "Odb.Verify"
        outputs = []
        def get_script_path(self):
            return "verify-odb.py"

    verify = Verify(step.config, step.state_out)
    verify.start(step_dir="verify")
