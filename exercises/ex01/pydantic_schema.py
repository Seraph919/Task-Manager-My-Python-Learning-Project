from pydantic_settings import BaseSettings
from pydantic import Field


# Validation constraints used inside Pydantic or FastAPI model fields
# (Field(), Query(), Path(), Body()). In this context, le (Less than or
# Equal) and gt (Greater Than) are numeric constraints. When you include
# elements like min_length, you are looking at the complete set of data
# validation and metadata elements available for a field.

# ==========================================
# COMPLETE LIST OF FIELD VALIDATION ELEMENTS
# ==========================================
# These elements are broken down by the type of data they validate:

# --- Numeric Constraints ---
# gt: Greater than
# ge: Greater than or equal to
# lt: Less than
# le: Less than or equal to
# multiple_of: Must be a multiple of the given number
# allow_inf_nan: Allows 'inf', '-inf', or 'nan' values (boolean)

# --- String & Collection Constraints ---
# min_length: Minimum length of a string, list, set, or tuple
# max_length: Maximum length of a string, list, set, or tuple
# pattern: A regular expression (regex) string that the value must match

# --- Decimal-Specific Constraints ---
# max_digits: Maximum number of digits allowed in a Decimal
# decimal_places: Maximum number of decimal places allowed


# ========================================
# COMPLETE LIST OF FIELD METADATA ELEMENTS
# ========================================
# Aside from validation, you can pass these elements to document
# or configure the behavior of the field:

# --- Documentation & Schema ---
# default: The fallback value if no data is provided
# default_factory: A callable function to dynamically generate a default value
# alias: An alternative name for the field when parsing input data
# title: A human-readable title for documentation
# description: A detailed description explaining the field
# examples: A list of example values for API documentation
# deprecated: Marks the field as deprecated in documentation (boolean)
# json_schema_extra: Custom dictionary data to add to the generated JSON schema

# --- Control Flags ---
# frozen: Makes the specific field immutable once created (boolean)
# exclude: Excludes the field when converting the model to a dict or JSON
# repr: Determines if the field shows up when you print the object (boolean)
# init: Controls if the field can be populated during initialization (boolean)


class Schema(BaseSettings):
  periority: int = Field(gt=0, lt=4)
  task: str = Field(min_length=3, max_length=50)


data = {
    "periority": 3,
    "task": "write a small essay",
}

try:
  schema = Schema(**data)
  print(schema.periority)
except BaseException as e:
  print("ERROR!", {e}, sep="\n")
