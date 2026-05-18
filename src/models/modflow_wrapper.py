class ModflowWrapper:
    def __init__(self, executable="mf6"):
        self.executable = executable

    def build_model(self, name, nrow, ncol, delr, delc):
        return {"name": name, "grid": f"{nrow}x{ncol}", "status": "built"}

    def run(self, model_dir):
        return {"status": "completed", "model_dir": model_dir}
