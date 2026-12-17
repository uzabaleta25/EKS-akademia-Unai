{
    'name': 'Akademia',

    'summary': 'Ikastaroen, irakasleen eta matrikulen kudeaketa',

    'description': """
Long description of module's purpose
    """,

    'author': 'Unai',
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Education',
    'version': '19.0.1.0.0',

    # any module necessary for this one to work correctly
    'depends': ['base'],
    'license': 'LGPL-3',
    'application': True,

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'data/akademia_ikastaroa_data.xml',
        'views/akademia_ikastaroa_views.xml',
        'views/views.xml',
        'views/templates.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

