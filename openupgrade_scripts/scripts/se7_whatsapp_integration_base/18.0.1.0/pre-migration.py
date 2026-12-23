from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    openupgrade.update_module_names(
        env.cr,
        [("se7_whatsapp_integration", "se7_whatsapp_integration_base")],
    )
