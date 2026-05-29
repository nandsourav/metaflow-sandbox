"""training_flow.py — End-to-end Metaflow training flow.

A baseline supervised-learning flow:
1. Load data (public dataset stand-in)
2. Train/eval split
3. Train a model
4. Evaluate
5. Register the artifact if metrics clear a threshold

Run locally:    python flows/training_flow.py run
Run with batch: python flows/training_flow.py run --with batch
"""
from metaflow import FlowSpec, step, Parameter, current

class TrainingFlow(FlowSpec):
    threshold = Parameter("threshold", default=0.80, help="Min acceptable accuracy to register")

    @step
    def start(self):
        """Load and split the dataset."""
        # TODO: Replace with real dataset load. Stub keeps the flow shape intact.
        from sklearn.datasets import load_breast_cancer
        from sklearn.model_selection import train_test_split
        data = load_breast_cancer()
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            data.data, data.target, test_size=0.2, random_state=42
        )
        print(f"Train shape: {self.X_train.shape} | Test shape: {self.X_test.shape}")
        self.next(self.train)

    @step
    def train(self):
        """Fit a baseline model."""
        from sklearn.ensemble import RandomForestClassifier
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.model.fit(self.X_train, self.y_train)
        self.next(self.evaluate)

    @step
    def evaluate(self):
        """Compute evaluation metrics on the held-out test set."""
        from sklearn.metrics import accuracy_score, f1_score
        preds = self.model.predict(self.X_test)
        self.accuracy = accuracy_score(self.y_test, preds)
        self.f1 = f1_score(self.y_test, preds)
        print(f"Accuracy: {self.accuracy:.4f} | F1: {self.f1:.4f}")
        self.next(self.register)

    @step
    def register(self):
        """Register the model artifact if it clears the threshold."""
        if self.accuracy >= self.threshold:
            self.registered = True
            print(f"Run {current.run_id}: model REGISTERED (accuracy={self.accuracy:.4f})")
        else:
            self.registered = False
            print(f"Run {current.run_id}: model NOT registered (accuracy={self.accuracy:.4f} < {self.threshold})")
        self.next(self.end)

    @step
    def end(self):
        print("Flow complete.")

if __name__ == "__main__":
    TrainingFlow()
