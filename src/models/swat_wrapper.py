class SwatPlusWrapper:
    def build_project(self, name, hrus=10):
        return {"name": name, "hrus": hrus, "status": "built"}

    def run_simulation(self, years=10):
        return {"status": "completed", "years": years}
