from fastapi import FastAPI
import uvicorn

# 1. OpenTelemetry Imports
from opentelemetry import trace
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import (
    ConsoleSpanExporter,
    SimpleSpanProcessor,
)

# 2. OpenTelemetry Initialization
# Set up a tracer provider
provider = TracerProvider()
processor = SimpleSpanProcessor(ConsoleSpanExporter())
provider.add_span_processor(processor)

# Sets the global default tracer provider
trace.set_tracer_provider(provider)

# Create FastAPI app instance
app = FastAPI()

# 3. Apply Instrumentation
# This will automatically instrument all incoming requests
FastAPIInstrumentor.instrument_app(app)


# Define a simple endpoint
@app.get("/")
def read_root():
    """A simple endpoint that returns a greeting."""
    return {"Hello": "World"}


# Main execution block
if __name__ == "__main__":
    # This block is for running the app directly with uvicorn for development.
    # In a production environment, you would typically use a WSGI server like Gunicorn.
    uvicorn.run(app, host="0.0.0.0", port=8000)