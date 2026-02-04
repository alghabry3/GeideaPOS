{
    "name": "POS Geidea Integration",
    "version": "1.0",
    "summary": "Integrate Geidea Payment Terminal with Odoo POS",
    "description": "Send POS payments to Geidea terminal over network (Wi-Fi, USB-over-TCP).",
    "author": "YourName",
    "license": "LGPL-3",
    "category": "Point of Sale",
    "depends": ["point_of_sale"],
    "data": [
        "views/pos_payment_method_view.xml",
        "security/ir.model.access.csv"
    ],
    "assets": {
        "point_of_sale.assets": [
            "pos_geidea_integration/static/src/js/pos_geidea_payment.js"
        ]
    },
    "installable": True,
    "auto_install": False,
    "application": False
}