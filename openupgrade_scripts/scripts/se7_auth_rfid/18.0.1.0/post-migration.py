import hashlib

from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    legacy_col = openupgrade.get_legacy_name("rfid_code")
    if not openupgrade.column_exists(env.cr, "res_users", legacy_col):
        return
    env.cr.execute(
        f"""
        SELECT id, "{legacy_col}"
        FROM res_users
        WHERE "{legacy_col}" IS NOT NULL
          AND "{legacy_col}" != ''
          AND (rfid_code_hash IS NULL OR rfid_code_hash = '')
        """
    )
    for user_id, rfid_code in env.cr.fetchall():
        rfid_hash = hashlib.sha256(rfid_code.encode()).hexdigest()
        env.cr.execute(
            """
            UPDATE res_users
            SET rfid_code_hash = %s
            WHERE id = %s
            """,
            (rfid_hash, user_id),
        )
