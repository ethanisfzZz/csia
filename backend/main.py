#Citations:
#- Flask application factory pattern: https://flask.palletsprojects.com/en/2.3.x/patterns/appfactories/
#- Background threading in Python: https://docs.python.org/3/library/threading.html
#- Application startup patterns: https://realpython.com/python-application-layouts/

from api_routes import create_app, register_routes
from trading_bot import start_background_trading
from auth import ensure_user_csv_exists

def main(): #MAIN ENTRY POINT FOR ORCHESTRATION OF BOTH WEB GUI AND TRADING ENGINE

    print("TRADING BOT SYSTEM STARTED")
    
    # initialize authentication system first
    print("initializing auth system")
    ensure_user_csv_exists()  # creates secure default admin user if needed
    
    app = create_app() # create flask app app using factory pattern for better organization

    
    # register all routes (includes both API and auth endpoints)
    register_routes(app)
    
    print("starting backend trading algo")# start background trading system in separate thread
    start_background_trading()  # non-blocking - runs in daemon thread
    
    print("="*60)
    print("CRYPTO TRADING BOT READY!")

    # provide clear user instructions for accessing the system
    print("Web Interface:")
    print("Login: http://localhost:5000/login.html")
    print("Dashboard: http://localhost:5000/index.html")
    print("API: http://localhost:5000/")
    print()
    print("Authentication:")
    print("username: admin")
    print("Password: [Check project documentation]")
    print("Press Ctrl+C to stop")

    
    # start Flask development server - this blocks until shutdown
    try:
        # debug=True enables auto-reload, use_reloader=False prevents double startup with threading
        app.run(debug=True, use_reloader=False)
    except KeyboardInterrupt:
        print("Application stopped by user")

if __name__ == '__main__':
    main()  # entry point when script is run directly