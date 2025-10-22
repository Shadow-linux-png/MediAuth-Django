# MediAuth-Django

A robust Django-based authentication and dashboard system designed for medical applications, supporting two user types: Patients and Doctors. Users can sign up with detailed profiles, log in securely, and access personalized dashboards displaying their information.

## Features

- **User Types**: Support for Patient and Doctor accounts with role-based dashboards.
- **Comprehensive Signup Form**:
  - First Name, Last Name
  - Profile Picture Upload
  - Username, Email
  - Password with Confirmation (validates matching passwords)
  - Address (Line 1, City, State, Pincode)
- **Secure Authentication**: Custom login with Django's built-in authentication system.
- **Role-Based Dashboards**:
  - Patient Dashboard: Displays user details in a clean, Bootstrap-styled interface.
  - Doctor Dashboard: Similar to patient, with "Dr." prefix for doctors.
- **Profile Picture Handling**: Upload and display profile pictures; fallback to default if none provided.
- **Responsive Design**: Built with Bootstrap for mobile-friendly UI.
- **Error Handling**: Form validation for duplicates, password mismatches, and invalid logins.

## Technologies Used

- **Backend**: Django 4.2.7
- **Frontend**: HTML, CSS, Bootstrap 5
- **Database**: SQLite (default; easily configurable for PostgreSQL/MySQL)
- **Image Handling**: Pillow for profile picture processing
- **Forms**: Django Crispy Forms for styling

## Installation

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/Shadow-linux-png/MediAuth-Django.git
   cd MediAuth-Django
   ```

2. **Create a Virtual Environment**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Start the Development Server**:
   ```bash
   python manage.py runserver
   ```

6. **Access the Application**:
   Open your browser and go to `http://127.0.0.1:8000/`.

## Usage

1. **Signup**: Navigate to the signup page, fill in all fields, select user type (Patient or Doctor), upload a profile picture (optional), and ensure passwords match. Submit to create an account.
2. **Login**: Use your username and password to log in. You'll be redirected to your dashboard based on your user type.
3. **Dashboard**: View your profile details, including name, email, address, and profile picture.
4. **Logout**: Click the logout link to end your session.

## Project Structure

```
MediAuth-Django/
├── manage.py
├── requirements.txt
├── db.sqlite3
├── core/                 # Django settings and configuration
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── users/                # User app with models, views, forms
│   ├── models.py         # Custom User model with user_type
│   ├── views.py          # Signup, login, dashboard views
│   ├── forms.py          # Signup form with validation
│   ├── urls.py
│   ├── templates/users/  # HTML templates
│   └── migrations/
├── media/                # Uploaded profile pictures
└── README.md
```

## Screenshots

- **Signup Page**: Form with all required fields and user type selection.
- **Login Page**: Simple username/password form with error display.
- **Patient Dashboard**: Welcome message, user details, and profile picture.
- **Doctor Dashboard**: Similar to patient, with doctor-specific greeting.

## Contributing

Contributions are welcome! Please fork the repository, create a feature branch, and submit a pull request. Ensure code follows Django best practices and includes tests.

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Contact

For questions or issues, open an issue on GitHub or contact the maintainer.
## Creator
Made By:Aryan Shukla
