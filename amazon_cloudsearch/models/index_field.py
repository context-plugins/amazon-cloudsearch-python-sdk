from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_array_options import DateArrayOptions, DateArrayOptionsDict
from .date_options import DateOptions, DateOptionsDict
from .double_array_options import DoubleArrayOptions, DoubleArrayOptionsDict
from .double_options import DoubleOptions, DoubleOptionsDict
from .enums.index_field_type import IndexFieldTypeOrStr
from .int_array_options import IntArrayOptions, IntArrayOptionsDict
from .int_options import IntOptions, IntOptionsDict
from .lat_lon_options import LatLonOptions, LatLonOptionsDict
from .literal_array_options import LiteralArrayOptions, LiteralArrayOptionsDict
from .literal_options import LiteralOptions, LiteralOptionsDict
from .text_array_options import TextArrayOptions, TextArrayOptionsDict
from .text_options import TextOptions, TextOptionsDict


class IndexField(SdkBaseModel):
    index_field_name: str = Field(alias="IndexFieldName")
    """A string that represents the name of an index field. CloudSearch supports regular index fields as well as dynamic
    fields. A dynamic field's name defines a pattern that begins or ends with a wildcard. Any document fields that don't
    map to a regular index field but do match a dynamic field's pattern are configured with the dynamic field's indexing
    options. Regular field names begin with a letter and can contain the following characters: a-z (lowercase), 0-9, and
    _ (underscore). Dynamic field names must begin or end with a wildcard (*). The wildcard can also be the only
    character in a dynamic fie"""

    index_field_type: IndexFieldTypeOrStr = Field(alias="IndexFieldType")
    int_options: Optional[IntOptions] = Field(default=UNSET, alias="IntOptions")
    double_options: Optional[DoubleOptions] = Field(default=UNSET, alias="DoubleOptions")
    literal_options: Optional[LiteralOptions] = Field(default=UNSET, alias="LiteralOptions")
    text_options: Optional[TextOptions] = Field(default=UNSET, alias="TextOptions")
    date_options: Optional[DateOptions] = Field(default=UNSET, alias="DateOptions")
    lat_lon_options: Optional[LatLonOptions] = Field(default=UNSET, alias="LatLonOptions")
    int_array_options: Optional[IntArrayOptions] = Field(default=UNSET, alias="IntArrayOptions")
    double_array_options: Optional[DoubleArrayOptions] = Field(default=UNSET, alias="DoubleArrayOptions")
    literal_array_options: Optional[LiteralArrayOptions] = Field(default=UNSET, alias="LiteralArrayOptions")
    text_array_options: Optional[TextArrayOptions] = Field(default=UNSET, alias="TextArrayOptions")
    date_array_options: Optional[DateArrayOptions] = Field(default=UNSET, alias="DateArrayOptions")


class IndexFieldDict(TypedDict):
    index_field_name: str
    index_field_type: IndexFieldTypeOrStr
    int_options: NotRequired[IntOptionsDict]
    double_options: NotRequired[DoubleOptionsDict]
    literal_options: NotRequired[LiteralOptionsDict]
    text_options: NotRequired[TextOptionsDict]
    date_options: NotRequired[DateOptionsDict]
    lat_lon_options: NotRequired[LatLonOptionsDict]
    int_array_options: NotRequired[IntArrayOptionsDict]
    double_array_options: NotRequired[DoubleArrayOptionsDict]
    literal_array_options: NotRequired[LiteralArrayOptionsDict]
    text_array_options: NotRequired[TextArrayOptionsDict]
    date_array_options: NotRequired[DateArrayOptionsDict]
