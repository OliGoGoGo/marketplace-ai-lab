"""Statistical helpers retained for the completed coupon test contract."""
import ast
import math


def quantile(xs, p):
    s = sorted(xs)
    k = (len(s) - 1) * p
    lo = math.floor(k)
    hi = math.ceil(k)
    return s[lo] + (s[hi] - s[lo]) * (k - lo)


def parse_list(value):
    result = ast.literal_eval(value)
    if not isinstance(result, list) or any(type(x) is not int for x in result):
        raise ValueError('Expected a list of integer identifiers')
    return result
