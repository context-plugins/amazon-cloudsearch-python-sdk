from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldStats(SdkBaseModel):
    min: Optional[str] = UNSET
    """The minimum value found in the specified field in the result set. If the field is numeric (int, int-array,
    double, or double-array), min is the string representation of a double-precision 64-bit floating point value. If the
    field is date or date-array, min is the string representation of a date with the format specified in IETF RFC3339:
    yyyy-mm-ddTHH:mm:ss.SSSZ."""

    max: Optional[str] = UNSET
    """The maximum value found in the specified field in the result set. If the field is numeric (int, int-array,
    double, or double-array), max is the string representation of a double-precision 64-bit floating point value. If the
    field is date or date-array, max is the string representation of a date with the format specified in IETF RFC3339:
    yyyy-mm-ddTHH:mm:ss.SSSZ."""

    count: Optional[int] = UNSET
    """The number of documents that contain a value in the specified field in the result set."""

    missing: Optional[int] = UNSET
    """The number of documents that do not contain a value in the specified field in the result set."""

    sum: Optional[float] = UNSET
    """The sum of the field values across the documents in the result set. null for date fields."""

    sum_of_squares: Optional[float] = Field(default=UNSET, alias="sumOfSquares")
    """The sum of all field values in the result set squared."""

    mean: Optional[str] = UNSET
    """The average of the values found in the specified field in the result set. If the field is numeric (int,
    int-array, double, or double-array), mean is the string representation of a double-precision 64-bit floating point
    value. If the field is date or date-array, mean is the string representation of a date with the format specified in
    IETF RFC3339: yyyy-mm-ddTHH:mm:ss.SSSZ."""

    stddev: Optional[float] = UNSET
    """The standard deviation of the values in the specified field in the result set."""


class FieldStatsDict(TypedDict):
    min: NotRequired[str]
    max: NotRequired[str]
    count: NotRequired[int]
    missing: NotRequired[int]
    sum: NotRequired[float]
    sum_of_squares: NotRequired[float]
    mean: NotRequired[str]
    stddev: NotRequired[float]
