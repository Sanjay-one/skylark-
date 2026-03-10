#!/usr/bin/env python
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

if __name__ == "__main__":
    # Import the module to execute it
    import src.app as app_module
    port = int(os.getenv("PORT", 5000))
    print("Starting server from run.py...", file=sys.stderr)
    app_module.app.run(host="0.0.0.0", port=port, debug=True, use_reloader=False)
