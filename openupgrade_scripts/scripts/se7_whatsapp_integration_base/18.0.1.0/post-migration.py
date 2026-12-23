from openupgradelib import openupgrade

# Map installed Odoo core app -> corresponding SE7 WhatsApp 18.0 submodule
WHATSAPP_SUBMODULES = {
    "sale": "se7_whatsapp_integration_sale",
    "crm": "se7_whatsapp_integration_crm",
    "account": "se7_whatsapp_integration_invoice",
    "purchase": "se7_whatsapp_integration_purchase",
    "stock": "se7_whatsapp_integration_stock",
}


@openupgrade.migrate()
def migrate(env, version):
    Module = env["ir.module.module"].sudo()
    to_install = []
    for base_mod, wa_mod in WHATSAPP_SUBMODULES.items():
        if openupgrade.is_module_installed(env.cr, base_mod):
            mod = Module.search(
                [("name", "=", wa_mod), ("state", "=", "uninstalled")], limit=1
            )
            if mod:
                to_install.append(mod.id)
    if to_install:
        Module.browse(to_install).button_install()
