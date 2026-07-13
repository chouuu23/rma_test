{
    "name" : "School Management",
    "version" : "17.0.1.0.0",
    "summary" : "school Management System",
    "author" : "Ly Minh Chou",
    "category" : "Education",
    "license" : "LGPL-3",
    "depends" : ["base"],

    "data": [
    "security/security.xml",
    "security/ir.model.access.csv",
    "security/rules.xml",

    "views/student_views.xml",
    "views/teacher_views.xml",
    "views/subject_views.xml",
    "views/attendance_views.xml",
    "views/class_views.xml",

    # Reports first
    "report/schedule_template.xml",
    "report/schedule_report.xml",

    # Then views that reference the report
    "views/schedule_views.xml",

    "views/menu.xml",
],

    "application": True,
    "installable" : True,

    "auto_install" : False,
}