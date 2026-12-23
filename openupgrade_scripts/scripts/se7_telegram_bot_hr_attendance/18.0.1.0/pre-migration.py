from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    openupgrade.update_module_names(
        env.cr,
        [("se7_telegram_bot_glue_hr", "se7_telegram_bot_hr_attendance")],
    )
