PHOENIX PORTAL FRAMEWORK - SETUP GUIDE
=======================================
Developer: Dhananjay Purohit
Project: High Performance Web Dev Application
Tech Stack: FastAPI + PostgreSQL + Redis + Nginx
=======================================

BEFORE YOU START
----------------
Make sure you have all these folders:
- installers/
- nginx-1.30.3/
- offline_packages/
- project/

=======================================
STEP 1: INSTALL PYTHON
=======================================
1. Open the "installers" folder
2. Double click "python-3.12.1-amd64.exe"
3. IMPORTANT: Check the box "Add Python to PATH"
4. Click "Install Now"
5. Click "Close" when done

=======================================
STEP 2: INSTALL POSTGRESQL (Database)
=======================================
1. Open the "installers" folder
2. Double click "postgresql-18.4-windows-x64.exe"
3. Keep clicking "Next"
4. Set a password (Remember this password!)
5. Keep port as 5432
6. Click "Next" until installed
7. Click "Finish"

=======================================
STEP 3: INSTALL MEMURAI (Redis Cache)
=======================================
1. Open the "installers" folder
2. Double click "Memurai-for-Redis-v4.2.3.msi"
3. Keep clicking "Next"
4. Click "Install"
5. Click "Finish"
   (It will start automatically in background)

=======================================
STEP 4: CREATE DATABASE
=======================================
1. Open "pgAdmin" from Start Menu
2. Enter the password you set in Step 2
3. On the left side click "Servers"
4. Click "PostgreSQL"
5. Right click on "Databases"
6. Click "Create" then "Database"
7. In Name field type: phoenix_db
8. Click "Save"

=======================================
STEP 5: UPDATE PASSWORD IN PROJECT
=======================================
1. Open the "project" folder
2. Find the file named ".env"
3. Open it with Notepad
4. Find this line:
   DATABASE_URL=postgresql://postgres:YOURPASSWORD@localhost:5432/phoenix_db
5. Replace YOURPASSWORD with the password
   you set in Step 2
6. Save the file (Ctrl+S)

=======================================
STEP 6: SETUP PROJECT
=======================================
1. Open PowerShell
   (Search "PowerShell" in Start Menu)
2. Type these commands one by one:

   cd project
   python -m venv venv
   venv\Scripts\activate

3. You will see (venv) appear - that means
   it is working correctly

=======================================
STEP 7: INSTALL LIBRARIES (No Internet)
=======================================
1. In the same PowerShell window type:

   pip install --no-index --find-links=../offline_packages/ -r requirements.txt

2. Wait for all libraries to install
3. You will see "Successfully installed" message

=======================================
STEP 8: START NGINX
=======================================
1. Search "PowerShell" in Start Menu
2. Right click and select "Run as Administrator"
3. Type these commands:

   cd nginx-1.30.3
   .\nginx.exe

4. No output means it is running correctly

=======================================
STEP 9: START THE PROJECT
=======================================
1. Go back to the first PowerShell window
2. Type these commands:

   cd project
   venv\Scripts\activate
   uvicorn main:app --reload

3. Wait until you see this message:
   "Application startup complete"
   That means the project is running!

=======================================
STEP 10: OPEN IN BROWSER
=======================================
1. Open any browser (Chrome, Edge)
2. Type this in address bar:
   https://localhost/docs

3. You will see a warning:
   "Your connection is not private"
4. Click "Advanced"
5. Click "Proceed to localhost"
6. You will see Phoenix Portal running!

=======================================
HOW TO TEST THE PROJECT
=======================================
Register a new user:
- Click "POST /auth/register"
- Click "Try it out"
- Fill username, email, password
- Click "Execute"

Login:
- Click "POST /auth/login"
- Click "Try it out"
- Fill username and password
- Click "Execute"
- You will get an access token

Get Profile:
- Click "GET /auth/profile/{user_id}"
- Click "Try it out"
- Enter user id (1 or 2)
- Click "Execute"
- First time shows: "source: database"
- Second time shows: "source: cache"

=======================================
COMMON PROBLEMS AND SOLUTIONS
=======================================
Problem: "python is not recognized"
Solution: Reinstall Python and make sure
          to tick "Add Python to PATH"

Problem: Database not connecting
Solution: Check the password in .env file
          Make sure it matches Step 2 password

Problem: Page not opening in browser
Solution: Make sure all 3 are running:
          - Memurai (Redis)
          - Nginx
          - uvicorn main:app --reload

Problem: Port already in use
Solution: Restart your laptop and try again

=======================================
PROJECT API ENDPOINTS
=======================================
Register : POST https://localhost/auth/register
Login    : POST https://localhost/auth/login
My Info  : GET  https://localhost/auth/me
Profile  : GET  https://localhost/auth/profile/1

=======================================
ABOUT THIS PROJECT
=======================================
Phoenix Portal Framework is a secure backend
system that uses:

FastAPI   - Handles all API requests
PostgreSQL - Stores user data permanently
Redis     - Caches data for faster response
Nginx     - Manages traffic and HTTPS security
JWT       - Keeps users securely logged in

=======================================
