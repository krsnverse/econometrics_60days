"""Small, standard-library tools for the Applied Econ Lab notebooks."""
import csv
import math
from pathlib import Path
from statistics import mean, median, stdev


def table(name):
    """Read a course CSV. Keep labels as text and parse numeric cells."""
    path = Path("data") / (name + ".csv")
    if not path.exists():
        path = Path("..") / path
    with path.open(encoding="utf-8", newline="") as source:
        return [
            {key: parse(value) for key, value in row.items()}
            for row in csv.DictReader(source)
        ]


def parse(value):
    if value == "":
        return None
    try:
        return int(value)
    except ValueError:
        try:
            return float(value)
        except ValueError:
            return value


def col(rows, key):
    """Pull one named column out of a list of row dictionaries."""
    return [row[key] for row in rows]


def difference(values):
    return [current - previous for previous, current in zip(values, values[1:])]


def corr(x, y):
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("Use two same-length lists with at least two observations.")
    x_centered = [value - mean(x) for value in x]
    y_centered = [value - mean(y) for value in y]
    return sum(a * b for a, b in zip(x_centered, y_centered)) / math.sqrt(
        sum(a * a for a in x_centered) * sum(b * b for b in y_centered)
    )


def inverse(matrix):
    size = len(matrix)
    work = [list(row) + [float(i == j) for j in range(size)] for i, row in enumerate(matrix)]
    for column in range(size):
        pivot = max(range(column, size), key=lambda i: abs(work[i][column]))
        work[column], work[pivot] = work[pivot], work[column]
        scale = work[column][column]
        if abs(scale) < 1e-10:
            raise ValueError("These predictors are perfectly collinear or constant.")
        work[column] = [value / scale for value in work[column]]
        for i in range(size):
            if i != column:
                factor = work[i][column]
                work[i] = [a - factor * b for a, b in zip(work[i], work[column])]
    return [row[size:] for row in work]


def dot(a, b):
    return sum(left * right for left, right in zip(a, b))


def ols(y, *predictors):
    """Fit ordinary least squares with an intercept. Coefs follow predictor order."""
    k = 1 + len(predictors)
    n = len(y)
    if n <= k or any(len(column) != n for column in predictors):
        raise ValueError("Use equal-length columns and more observations than coefficients.")
    columns = [[1] * n, *predictors]
    design = list(zip(*columns))
    gram_inverse = inverse([[dot(a, b) for b in columns] for a in columns])
    cross = [dot(column, y) for column in columns]
    beta = [dot(row, cross) for row in gram_inverse]
    fitted = [dot(row, beta) for row in design]
    residuals = [actual - predicted for actual, predicted in zip(y, fitted)]
    sse = sum(value ** 2 for value in residuals)
    avg_y = mean(y)
    tss = sum((value - avg_y) ** 2 for value in y)
    se = [math.sqrt(max(0, row[i] * sse / (n - k))) for i, row in enumerate(gram_inverse)]
    # HC1 sandwiches the squared residuals between two copies of (X'X)^-1.
    weighted = [
        (error * a for error, a in zip(residuals, column)) for column in columns
    ]
    weighted = [list(column) for column in weighted]
    hc1 = [
        math.sqrt(n / (n - k) * sum(dot(row, obs) ** 2 for obs in zip(*weighted)))
        for row in gram_inverse
    ]
    return {
        "coef": beta, "fitted": fitted, "residuals": residuals,
        "sse": sse, "r2": 1 - sse / tss if tss else None, "se": se, "hc1": hc1,
        "n": n, "df": n - k,
    }


def logit(probability):
    """Log odds for a probability strictly between zero and one."""
    return math.log(probability / (1 - probability))


def logistic(log_odds):
    """Convert log odds back to the probability scale."""
    if log_odds >= 0:
        return 1 / (1 + math.exp(-log_odds))
    numerator = math.exp(log_odds)
    return numerator / (1 + numerator)


def iv_ratio(y, x, instrument):
    """Exactly identified one-regressor IV with an intercept. Point estimate only."""
    return ols(y, instrument)["coef"][1] / ols(x, instrument)["coef"][1]
