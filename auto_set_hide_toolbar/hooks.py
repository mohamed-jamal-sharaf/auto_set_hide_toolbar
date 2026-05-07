app_name = "auto_set_hide_toolbar"
app_title = "Auto Set Hide Toolbar"
app_publisher = "Mohamed Jamal Sharaf"
app_description = "Automatically sets hide_toolbar = 0 on all DocTypes on install and after every migrate."
app_email = "mohamed-jamal-sharaf@users.noreply.github.com"
app_license = "MIT"

# Run once when the app is installed
after_install = "auto_set_hide_toolbar.auto_set_hide_toolbar.api.after_install"

# Run after every `bench migrate`
after_migrate = "auto_set_hide_toolbar.auto_set_hide_toolbar.api.after_migrate"
