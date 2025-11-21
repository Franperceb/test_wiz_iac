from fastapi import FastAPI

# OpenTelemetry Imports
from opentelemetry import trace
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import (
    ConsoleSpanExporter,
    SimpleSpanProcessor,
)

# OpenTelemetry Initialization
# Set service name and resource attributes
resource = Resource(attributes={
    "service.name": "fastapi-service"
})

# Create a TracerProvider
trace_provider = TracerProvider(resource=resource)

# Use a ConsoleSpanExporter for demonstration purposes
# This prints spans to the console
span_processor = SimpleSpanProcessor(ConsoleSpanExporter())
trace_provider.add_span_processor(span_processor)

# Set the global TracerProvider
trace.set_tracer_provider(trace_provider)

# Create the FastAPI app instance
app = FastAPI()

# Apply the FastAPI instrumentation to the app
FastAPIInstrumentor.instrument_app(app)

# Your existing application logic
@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}