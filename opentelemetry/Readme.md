# Open Telemetry

This example show how to implement open telemetry in python and Fastapi Framework

# Zero Code Instrumentation

Doc: https://opentelemetry.io/docs/zero-code/python/

pip install opentelemetry-distro
opentelemetry-bootstrap -a install


export OTEL_PYTHON_LOGGING_AUTO_INSTRUMENTATION_ENABLED=true
opentelemetry-instrument \
    --traces_exporter console \
    --metrics_exporter console \
    --logs_exporter console \
    --service_name dice-server \
fastapi dev main.py