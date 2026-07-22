{
    "name" : "School Management",
    "version" : "19.0.1.0.0",
    "summary" : "school Management System",
    "author" : "Ly Minh Chou",
    "category" : "Education",
    "license" : "LGPL-3",
    "depends" : ["base",
                 "mail",
                 "sale",
                 "stock",
                 "account",
                 "product"],

    "data": [
            "security/security.xml",
            "security/ir.model.access.csv",
            "security/rules.xml",

            "views/student_views.xml",
            "views/teacher_views.xml",
            "views/subject_views.xml",
            "views/attendance_views.xml",
            "views/class_views.xml",
            "data/dashboard_data.xml",

            # Reports first
            "report/schedule_template.xml",
            "report/schedule_report.xml",

            # Then
                #
                # views that reference the report
            "views/schedule_views.xml",
            "views/school_fee_views.xml",
            "data/sequence_data.xml",
            # "data/email_template.xml",
            "views/partner_views.xml",
            "views/dashboard_views.xml",
            "views/major_views.xml",
            "views/supplier_views.xml",
            "views/purchase_order_views.xml",
            "views/book_views.xml",

            "views/vendor_bill_views.xml",
            # "views/vendor_views.xml",
            "views/fee_type_views.xml",

                # Reports
                "report/book_receipt_template.xml",
                "report/report_action.xml",

                "views/book_receipt_views.xml",
                "views/sale_order_views.xml",


            "views/menu.xml",
],

"assets": {
    "web.assets_backend": [
        "om_school/static/src/css/dashboard.css",
        "om_school/static/src/css/schedule.css",
        "om_school/static/src/css/student.css",
        "om_school/static/src/css/teacher.css",
        "om_school/static/src/css/schedule_report.css",
        "om_school/static/src/css/class.css",
        "om_school/static/src/css/schoolfee.css",
    ],
},


    "application": True,
    "installable" : True,

    "auto_install" : False,
}