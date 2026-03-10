# Gunicorn Production Configuration
# Start with: gunicorn --config gunicorn_config.py 'app:create_app("config.ProductionConfig")'

workers = 4               # 2 × CPU cores recommended
worker_class = "eventlet" # Required for Flask-SocketIO WebSocket support
bind = "0.0.0.0:5000"
timeout = 120
keepalive = 5

# Logging
accesslog = "/var/log/gunicorn/access.log"
errorlog  = "/var/log/gunicorn/error.log"
loglevel  = "info"

# Performance
max_requests = 1000        # Restart workers after N requests (prevents memory leaks)
max_requests_jitter = 100  # Randomise restart to avoid thundering herd
