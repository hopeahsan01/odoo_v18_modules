{
    'name': 'Quantity Precision',
    'version': '1.0',
    'summary': 'Set product quantities to 3 decimal places in Sales, Purchase, Inventory, and Accounting',
    'category': 'Customization',
    'author': "Muhammad Ahsan Absar",
    'website': "https://www.linkedin.com/in/ahsanazhar13/",
    'depends': ['sale', 'purchase', 'stock', 'account'],
    'data': [
        'views/uom_qty_precision_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
