from odoo import http
from odoo.http import request
import json

class GeideaController(http.Controller):

    @http.route('/geidea/test', type='json', auth='public', methods=['POST'], csrf=False)
    def test_connection(self, **kwargs):
        return {"success": True, "message": "Connection successful"}
