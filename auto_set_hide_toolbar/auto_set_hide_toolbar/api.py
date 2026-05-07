import frappe


def set_hide_toolbar_zero():
	"""
	Set hide_toolbar = 0 on every DocType record in the system.
	Runs on install and after every migration.
	"""
	try:
		# Bulk update at the DB level — fast and safe
		frappe.db.sql(
			"""
			UPDATE `tabDocType`
			SET `hide_toolbar` = 0
			WHERE `hide_toolbar` != 0 OR `hide_toolbar` IS NULL
			"""
		)
		frappe.db.commit()

		# Clear caches so the change is reflected immediately in the UI
		frappe.clear_cache()

		count = frappe.db.count("DocType")
		print(f"[auto_set_hide_toolbar] hide_toolbar set to 0 for {count} DocTypes.")
	except Exception as e:
		frappe.log_error(
			title="auto_set_hide_toolbar failed",
			message=frappe.get_traceback(),
		)
		print(f"[auto_set_hide_toolbar] Error: {e}")


def after_install():
	"""Hook: runs once when the app is installed."""
	set_hide_toolbar_zero()


def after_migrate():
	"""Hook: runs after every `bench migrate`."""
	set_hide_toolbar_zero()
