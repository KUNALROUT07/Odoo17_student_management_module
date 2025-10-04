from odoo import fields, models

class Student(models.Model):
    _name = 'student.student'   # Techinacle name of our module
    _description = 'Student Info'

    # Now Create Fields
    name = fields.Char(string='Name')
    student_id = fields.Char(string = 'Student Id')
    image = fields.Binary(string='Image')
    dob = fields.Date(string='Date of Birth')
    gender = fields.Selection([
        ('female', 'Female'),
        ('male', 'Male'),
        ('other', 'Other')
    ], string='Gender')
    email = fields.Char(string='Email')
    phone = fields.Char(string='Phone number')
    address = fields.Text(string='Address')
    guardian_name = fields.Char(string='Guardian name')
    guardian_phone = fields.Char(string='Guardian phone')
    admission_date = fields.Date(string='Admission date') 