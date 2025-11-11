from typing import Callable, Any


class Functor:
    def __init__(self, func: Callable) -> None:
        self.func = func

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        return self.func(*args, **kwargs)

    def __add__(self, other: 'Functor') -> 'Functor':
        def added_func(*args: Any, **kwargs: Any) -> Any:
            return self(*args, **kwargs) + other(*args, **kwargs)
        return Functor(added_func)

    def __sub__(self, other: 'Functor') -> 'Functor':
        def subbed_func(*args: Any, **kwargs: Any) -> Any:
            return self(*args, **kwargs) - other(*args, **kwargs)
        return Functor(subbed_func)

    def __mul__(self, other: 'Functor | int') -> 'Functor':
        if isinstance(other, int):
            def mulled_func(*args: Any, **kwargs: Any) -> Any:
                return self(*args, **kwargs) * other
        elif isinstance(other, Functor):
            def mulled_func(*args: Any, **kwargs: Any) -> Any:
                return self(other(*args, **kwargs))
        else:
            raise TypeError(f"Unsupported operand type(s) for *: 'Functor' and '{type(other).__name__}'")
        return Functor(mulled_func)

    def __pow__(self, num: int) -> 'Functor':
        target = Functor(self.func)
        for _ in range(num - 1):
            target = target * self
        return target


def main() -> None:
    f1 = Functor(lambda x: x + 2)
    f2 = Functor(lambda x: x * 3)

    f3 = f1 + f2
    f4 = f1 * f2
    f5 = f1 ** 3
    f6 = f2 * 4

    print(f3(4))
    print(f4(4))
    print(f5(2))
    print(f6(5))


if __name__ == '__main__':
    main()
