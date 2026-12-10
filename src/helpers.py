import pyscreeze
import config


def retina_compat(point: pyscreeze.Point | None) -> pyscreeze.Point:
    """Compatibility for Retina displays"""
    if point is None:
        raise TypeError("Point is None")

    if config.USING_RETINA:
        return pyscreeze.Point(point.x // 2, point.y // 2)
    else:
        return point
