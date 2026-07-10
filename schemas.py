from pydantic import BaseModel, Field
class GenerationRequest(BaseModel):
    prompt:str=Field(
        ...,
        min_length=1,
        json_schema_extra={
            "example":"Please classify the following email: 'Congratulations! You've won a free iPhone! Click here to claim your prize.'"
        },
    )
    max_tokens:int=Field(
        256,
        ge=10,
        le=1024,
        json_schema_extra={
            "example":256
        },
    )
    temperature:float=Field(
        0.7,
        ge=0.0,
        le=1.0,
        json_schema_extra={
            "example":0.7
        },
    )
class GenerationResponse(BaseModel):
    result:str
    token_usage:int
