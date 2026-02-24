from functools import wraps
from inspect import signature, _empty


def validate_types(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        sig = signature(func)
        bound = sig.bind(*args, **kwargs)

        for param_name, value in bound.arguments.items():
            annotation = sig.parameters[param_name].annotation
            if not isinstance(value, annotation) and annotation is not _empty:
                raise TypeError(
                    f"Argument {param_name} expected {annotation}, got {type(value)}"
                )

        expected_result_type = sig.return_annotation
        result = func(*args, **kwargs)
        if (
            not isinstance(result, expected_result_type)
            and expected_result_type is not _empty
        ):
            raise TypeError(
                f"Return value expected {expected_result_type}, got {type(result)}"
            )
        return result

    return wrapper
