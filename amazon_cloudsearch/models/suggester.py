from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .document_suggester_options import DocumentSuggesterOptions, DocumentSuggesterOptionsDict


class Suggester(SdkBaseModel):
    suggester_name: str = Field(alias="SuggesterName")
    document_suggester_options: DocumentSuggesterOptions = Field(alias="DocumentSuggesterOptions")


class SuggesterDict(TypedDict):
    suggester_name: str
    document_suggester_options: DocumentSuggesterOptionsDict
