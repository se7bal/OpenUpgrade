from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    openupgrade.update_module_names(
        env.cr,
        [("se7_login_with_rfid", "se7_auth_rfid")],
    )
    if openupgrade.column_exists(env.cr, "res_users", "rfid_code"):
        openupgrade.rename_columns(
            env.cr,
            {"res_users": [("rfid_code", openupgrade.get_legacy_name("rfid_code"))]},
        )
