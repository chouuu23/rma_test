{
    "name": "Hospital Management",
    "version": "19.0.1.0.0",
    "summary": "someone you never know",
    "author": "LyMinhChou",
    "category": "Healthcare",
    "license": "LGPL-3",

    "depends": [
        "base",
        "web",
        "mail",
        "purchase",
        "sale",
        "product",
    ],

    "data": [
        "security/security.xml",
        "security/ir.model.access.csv",
        # "security/rules.xml",

        "wizard/patient_report_xlsx_views.xml",
        "data/patient_mail_template.xml",

        "views/res_partner_views.xml",
        "views/patient_report_views.xml",
        "views/appointment_views.xml",

        "reports/patient_report.xml",
        "reports/patient_report_template.xml",


        "views/purchase_order_views.xml",
        "views/patient_report_views.xml",
        "views/menu.xml",
        "views/patient_views.xml",
        "views/doctor_views.xml",
        "views/disease_views.xml",


    ],

'assets': {
    'web.assets_backend': [
        'om_hospital/static/src/scss/hospital.scss',
    ],
},

    # 'assets': {
    #     'web.assets_backend': [
    #         'om_hospital/static/src/scss/hospital.scss',
    #         'om_hospital/static/src/js/state_badge.js',
    #         'om_hospital/static/src/xml/state_badge.xml',
    #     ],
    # },

    "installable": True,
    "application": True,
}