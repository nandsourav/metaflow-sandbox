"""parallel_eval.py — Hyperparameter sweep using Metaflow `foreach`."""
from metaflow import FlowSpec, step

class ParallelEval(FlowSpec):
    @step
    def start(self):
        # 4 hyperparameter configurations to evaluate in parallel
        self.configs = [
            {"n_estimators": 50, "max_depth": 5},
            {"n_estimators": 100, "max_depth": 10},
            {"n_estimators": 200, "max_depth": 15},
            {"n_estimators": 100, "max_depth": None},
        ]
        self.next(self.train_one, foreach="configs")

    @step
    def train_one(self):
        """One branch per config. In a real flow, decorate with @batch / @kubernetes / @resources."""
        cfg = self.input
        # TODO: train model with cfg, store metrics
        self.config = cfg
        self.score = 0.0  # stub
        self.next(self.join)

    @step
    def join(self, inputs):
        self.results = [(i.config, i.score) for i in inputs]
        for c, s in self.results:
            print(c, "->", s)
        self.next(self.end)

    @step
    def end(self):
        pass

if __name__ == "__main__":
    ParallelEval()
