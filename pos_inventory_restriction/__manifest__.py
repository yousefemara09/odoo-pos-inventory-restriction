{
    'name': 'POS Inventory Restriction',
    'version': '17.0.1.0.0',
    'category': 'Point of Sale',
    'summary': 'Restrict selling products in POS based on inventory',
    'author': 'Youssef Ibrahim',
    'license': 'LGPL-3',
    'depends': [
        'point_of_sale', 'stock_account'
    ],
    'data': [
        'views/res_config_settings.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}