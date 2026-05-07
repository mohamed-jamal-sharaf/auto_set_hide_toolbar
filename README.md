# Auto Set Hide Toolbar

A small Frappe app that automatically sets `hide_toolbar = 0` on **every DocType** in the system.

It runs:

- **Once on install** (`after_install` hook)
- **After every `bench migrate`** (`after_migrate` hook)

This guarantees the standard Frappe toolbar (Save / Menu / etc.) stays visible on every form view, even after upgrades or new app installs that may have flipped `hide_toolbar = 1` on some DocTypes.

---

## Installation

From your bench directory:

```bash
# 1. Get the app
bench get-app https://github.com/mohamed-jamal-sharaf/auto_set_hide_toolbar.git

# 2. Install it on your site
bench --site your-site-name install-app auto_set_hide_toolbar

# 3. (Already runs automatically, but you can re-trigger any time)
bench --site your-site-name migrate
```

After install, you should see in the console:

```
[auto_set_hide_toolbar] hide_toolbar set to 0 for N DocTypes.
```

## How it works

The hook calls a single bulk SQL `UPDATE`:

```sql
UPDATE `tabDocType`
SET `hide_toolbar` = 0
WHERE `hide_toolbar` != 0 OR `hide_toolbar` IS NULL;
```

Then it clears the cache so the change takes effect immediately.

## Manual trigger

You can also run it on demand:

```bash
bench --site your-site-name execute auto_set_hide_toolbar.auto_set_hide_toolbar.api.set_hide_toolbar_zero
```

## License

MIT
