from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    openupgrade.update_module_names(
        env.cr,
        [("se7_partner_alias", "partner_search_alias")],
    )
    if openupgrade.column_exists(
        env.cr, "res_partner", "alias"
    ) and not openupgrade.column_exists(env.cr, "res_partner", "search_alias"):
        openupgrade.rename_columns(
            env.cr,
            {"res_partner": [("alias", "search_alias")]},
        )
