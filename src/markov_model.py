from lib_SMML import SMMLEstimator


def train_markov_model(dataset_path):
    """Train an SMML Markov model using the provided dataset."""
    model = SMMLEstimator()
    model.train(dataset_path)
    return model


def evaluate_password(model, password):
    """Calculate the SMML strength score for a password."""

    # Return NaN if the password length is not supported by the model
    if len(password) not in model.databases:
        return float("nan")

    return model.calculate_score(password)