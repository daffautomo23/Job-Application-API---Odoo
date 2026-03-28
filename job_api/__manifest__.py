{
    'name': 'Job Application API',
    'version': '1.0.0',
    'summary': 'API endpoint untuk menerima lamaran kerja',
    'description': 'Modul ini menyediakan endpoint POST /api/job/apply untuk menyimpan data lamaran ke hr.applicant',
    'author': 'Daffa Utomo',
    'category': 'Human Resources',
    'depends': [
        'base',
        'hr_recruitment',   # modul rekrutmen bawaan Odoo
    ],
    'data': [],
    'installable': True,
    'auto_install': False,
    'application': False,
}