from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    openupgrade.update_module_names(
        env.cr,
        [("se7_account_banking_sepa_direct_debit_fix_document", "se7_account_banking_sepa_direct_debit_fix")],
    )
