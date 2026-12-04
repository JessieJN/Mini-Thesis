from zxcvbn import zxcvbn


def evaluate_zxcvbn(password):
    """Evaluate password strength using the zxcvbn model."""

    # Evaluate the password
    result = zxcvbn(password)

    # Return the relevant password strength metrics
    return {
        "zxcvbn_guesses": result["guesses"],
        "zxcvbn_log10_guesses": result["guesses_log10"],
        "zxcvbn_score": result["score"]
    }