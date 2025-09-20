# -*- coding: utf-8 -*-
{
    'name': "Birthday Month Widget",
    'category':"Customization/Customization",
    'summary': """
        show birthday icon(🎉) in kanban view of employee.
    """,

    'description': """
       Birthday Month Widget in Datetime Field
    """,

    'author': "My Company",
    'website': "http://www.yourcompany.com",
    'license':'LGPL-3',
    'author': 'San San Win',
    'version': '1.0.1',

    # any module necessary for this one to work correctly
    'depends': ['base','hr'],

    # always loaded
    'data': [
        'views/hr_employee_view.xml',
    ],
    'assets': {
        'web._assets_primary_variables': [
        ],
        'web.assets_backend': [
                'birthday_widget/static/src/js/birthday_month_widget.js',
                'birthday_widget/static/src/xml/birthday_month_widget.xml',
        ],
        'web.assets_frontend': [

        ],
        'web.assets_tests': [

        ],
        'web.qunit_suite_tests': [

        ],
        'web.report_assets_common': [
        ],
        'web.report_assets_pdf': [
        ],
    },
    # only loaded in demonstration mode
    'application': True,
    'installable': True,
}
