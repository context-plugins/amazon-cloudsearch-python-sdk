from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalysisSchemeLanguage(str, Enum):
    AR = "ar"
    BG = "bg"
    CA = "ca"
    CS = "cs"
    DA = "da"
    DE = "de"
    EL = "el"
    EN = "en"
    ES = "es"
    EU = "eu"
    FA = "fa"
    FI = "fi"
    FR = "fr"
    GA = "ga"
    GL = "gl"
    HE = "he"
    HI = "hi"
    HU = "hu"
    HY = "hy"
    ID = "id"
    IT = "it"
    JA = "ja"
    KO = "ko"
    LV = "lv"
    MUL = "mul"
    NL = "nl"
    NO = "no"
    PT = "pt"
    RO = "ro"
    RU = "ru"
    SV = "sv"
    TH = "th"
    TR = "tr"
    ZH_HANS = "zh-Hans"
    ZH_HANT = "zh-Hant"

    __str__ = str.__str__


AnalysisSchemeLanguageOrStr: TypeAlias = Annotated[
    AnalysisSchemeLanguage | str, open_enum_validator(AnalysisSchemeLanguage)
]
