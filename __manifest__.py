# -*- coding: utf-8 -*-
{
    'name': 'Return PO / Delivery Report Extended (GST)',
    'version': '19.0.1.0.0',
    'category': 'Inventory/Reporting',
    'summary': 'Adds full vendor, company, GST and address details to Return Delivery PDF reports.',
    'author': 'Custom',
    'license': 'LGPL-3',
    'depends': ['stock', 'purchase', 'purchase_stock'],
    'data': [
        'report/report_hide_address.xml',
        'report/report_deliveryslip_inherit.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
