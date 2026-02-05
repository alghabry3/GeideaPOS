{
    "name": "POS Geidea Integration",
    "version": "19.0.1.0.0",
    "summary": "Geidea payment terminal integration for Odoo POS",
    "description": "Process POS payments through Geidea terminals over TCP/IP or USB-over-TCP.",
    "author": "Geidea",
    "license": "LGPL-3",
    "category": "Point of Sale",
    "depends": ["point_of_sale"],
    "data": [
        "views/pos_payment_method_view.xml"
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "pos_geidea_integration/static/src/js/pos_geidea_payment.js"
        ]
    },
    "installable": True,
    "auto_install": False,
    "application": True,
}



