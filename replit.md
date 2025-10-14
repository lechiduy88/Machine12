# Equipment Inspection & Maintenance Management System

## Overview
This is a Flask-based web application for managing equipment inspection and maintenance. The system supports multi-department equipment tracking, QR code generation for quick access, and comprehensive inspection workflows with before/after evaluation tracking.

**Current Status**: Successfully imported and configured for Replit environment
**Last Updated**: October 8, 2025

## Project Architecture

### Technology Stack
- **Backend**: Flask 3.1.2 (Python 3.11)
- **Database**: PostgreSQL (via Replit managed database)
- **ORM**: SQLAlchemy with Flask-SQLAlchemy
- **Authentication**: Flask-Login
- **QR Code Generation**: qrcode with PIL
- **Excel Export**: openpyxl
- **Production Server**: Gunicorn

### Key Features
1. **User Authentication & Authorization**
   - Role-based access control (Admin/User)
   - Department-based equipment access
   - Session management with Flask-Login

2. **Equipment Management**
   - Equipment registration with QR codes
   - Machine type categorization
   - Department assignment
   - External equipment tracking

3. **Inspection Workflow**
   - Customizable inspection criteria
   - Global and machine-type-specific criteria
   - Before/after evaluation tracking
   - Root cause analysis and countermeasures
   - Deadline tracking for corrective actions

4. **Reporting & Export**
   - Inspection history with search filters
   - Excel export functionality
   - Equipment-specific reports

### Database Schema
- **User**: User accounts with role and department
- **Department**: Organizational units
- **MachineType**: Equipment categorization
- **Equipment**: Equipment/machine records
- **InspectionCriteria**: Evaluation standards (global or type-specific)
- **InspectionRecord**: Inspection sessions
- **InspectionResult**: Detailed inspection results per criterion
- **ExternalEquipment**: External equipment tracking

## Recent Changes

### October 8, 2025 - Replit Environment Setup
1. **Database Migration**: Migrated from MSSQL to PostgreSQL
   - Updated connection to use Replit's managed PostgreSQL
   - Configured environment variable-based database connection
   - Removed MSSQL-specific connection options

2. **Security Improvements**
   - Enforced SESSION_SECRET environment variable (no fallback)
   - Implemented proper password hashing with Werkzeug
   - **Important**: Existing user passwords need to be reset/rehashed on first login

3. **Development Environment**
   - Configured Flask dev server for Replit proxy (0.0.0.0:5000)
   - Added ProxyFix middleware for proper header handling
   - Created .gitignore for Python project

4. **Deployment Configuration**
   - Set up autoscale deployment with Gunicorn
   - Production server: `gunicorn --bind=0.0.0.0:5000 --reuse-port main:app`

## Project Structure
```
.
├── main.py                 # Main Flask application with routes
├── database.py             # Database configuration
├── models.py              # SQLAlchemy models
├── requirements.txt       # Python dependencies
├── templates/            # HTML templates
│   ├── login.html
│   ├── index.html
│   ├── inspection.html
│   ├── history.html
│   └── ...
├── static/
│   └── qrcodes/         # Generated QR codes for equipment
└── web.config           # Legacy IIS configuration (not used in Replit)
```

## Environment Variables
- `SESSION_SECRET`: Flask session secret key (configured)
- `DATABASE_URL`: PostgreSQL connection string (auto-configured)
- `PGHOST`, `PGPORT`, `PGUSER`, `PGPASSWORD`, `PGDATABASE`: Individual DB connection params

## Development Workflow

### Running the Application
The Flask app is configured to run automatically via the workflow:
- **Development**: `python main.py` (runs on 0.0.0.0:5000)
- **Production**: Gunicorn WSGI server on autoscale deployment

### First-Time Setup
1. The database tables are auto-created on first run
2. Create an admin user through the database or application
   - **Note**: New users must have passwords hashed using the `set_password()` method
   - Existing plaintext passwords from the old system will not work and need to be reset
3. Set up departments and machine types
4. Register equipment and generate QR codes

### QR Code System
- QR codes are automatically generated when equipment is added
- Each QR code contains a URL to the equipment's inspection page
- Codes are stored in `static/qrcodes/` directory
- Scanning a QR code directly opens the inspection form for that equipment

## User Preferences & Notes
- Application uses Vietnamese language (GMT+7 timezone)
- UTF-8 encoding enforced throughout the application
- Responsive design for mobile inspection use
- The original system was deployed on IIS with MSSQL - now migrated to Replit with PostgreSQL

## Known Limitations
- LSP diagnostics show import errors (false positives - packages are correctly installed)
- Minor 404 error for favicon (cosmetic, doesn't affect functionality)
- Development server warning (expected for Flask dev mode)

## Deployment
The application is configured for Replit's autoscale deployment:
- Uses Gunicorn for production-grade WSGI serving
- Automatically scales based on traffic
- Connects to managed PostgreSQL database
- SESSION_SECRET is securely managed via environment variables
