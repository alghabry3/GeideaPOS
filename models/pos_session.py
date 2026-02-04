from odoo import models


class PosSession(models.Model):
    _inherit = "pos.session"

    def _loader_params_pos_payment_method(self):
        params = super()._loader_params_pos_payment_method()
        params["search_params"]["fields"].extend(
            [
                "is_geidea_terminal",
                "geidea_ip",
                "geidea_port",
                "geidea_connection_type",
            ]
        )
        return params
