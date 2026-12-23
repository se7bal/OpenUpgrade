from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    openupgrade.update_module_names(
        env.cr,
        [("se7_account_move_report_draft_proforma", "se7_account_move_report_proforma")],
    )
