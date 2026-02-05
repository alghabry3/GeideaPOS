You are reviewing and finalizing an Odoo 19 custom module located at `./`. The module is called `pos_geidea_integration`. It integrates Geidea payment terminals with Odoo POS. Your task is to:

1. Ensure the following fields exist and are added to the model `pos.payment.method`:
    - `is_geidea_terminal` (Boolean)
    - `geidea_ip` (Char)
    - `geidea_port` (Integer)
    - `geidea_connection_type` (Selection: wifi / usb / lan)

2. Modify the form view of POS payment methods:
    - Replace "Terminal" label with "Geidea"
    - Show fields only when `is_geidea_terminal` is enabled

3. In POS session, send the amount to the terminal based on settings. No hardcoded IP/port.

4. JS code should handle frontend payment logic.

5. Fix `__manifest__.py` and ensure Odoo 19 compliance.

6. Remove installation/view errors.

7. Ensure code is optimized for Odoo App Store.

8. Apply all fixes and show final implementation.
