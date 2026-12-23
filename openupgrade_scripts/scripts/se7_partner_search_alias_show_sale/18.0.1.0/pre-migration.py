from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    openupgrade.update_module_names(
        env.cr,
        [("se7_partner_alias_sale", "se7_partner_search_alias_show_sale")],
    )
