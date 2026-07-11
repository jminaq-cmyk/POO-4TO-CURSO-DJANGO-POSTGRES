from django.db import migrations


def seed_menu(apps, schema_editor):
    MenuItem = apps.get_model("core", "MenuItem")

    modules = [
        {
            "name": "Dashboard",
            "icon": "bi-speedometer2",
            "url_name": "core:dashboard",
            "children": [],
        },
        {
            "name": "Seguridad",
            "icon": "bi-shield-lock",
            "url_name": "",
            "children": [
                {"name": "Usuarios", "icon": "bi-people", "url_name": ""},
                {"name": "Roles", "icon": "bi-person-badge", "url_name": ""},
            ],
        },
        {
            "name": "Notas",
            "icon": "bi-journal-text",
            "url_name": "",
            "children": [
                {"name": "Mis notas", "icon": "bi-card-checklist", "url_name": "core:dashboard"},
                {"name": "Nueva nota", "icon": "bi-plus-circle", "url_name": "core:note_create"},
            ],
        },
        {
            "name": "Catálogo",
            "icon": "bi-box",
            "url_name": "",
            "children": [
                {"name": "Categorías", "icon": "bi-tags", "url_name": ""},
                {"name": "Productos", "icon": "bi-box-seam", "url_name": ""},
            ],
        },
        {
            "name": "Reportes",
            "icon": "bi-graph-up",
            "url_name": "",
            "children": [
                {"name": "Reporte de notas", "icon": "bi-file-earmark-bar-graph", "url_name": ""},
            ],
        },
    ]

    for idx, mod in enumerate(modules, start=1):
        module = MenuItem.objects.create(
            name=mod["name"],
            icon=mod["icon"],
            url_name=mod["url_name"],
            order=idx,
        )

        for jdx, sub in enumerate(mod["children"], start=1):
            MenuItem.objects.create(
                parent=module,
                name=sub["name"],
                icon=sub["icon"],
                url_name=sub["url_name"],
                order=jdx,
            )


def reverse_seed(apps, schema_editor):
    MenuItem = apps.get_model("core", "MenuItem")
    MenuItem.all_objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0002_note_deleted_at_note_is_active_menuitem"),
    ]

    operations = [
        migrations.RunPython(seed_menu, reverse_seed),
    ]