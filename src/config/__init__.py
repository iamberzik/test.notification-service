import dynaconf

from src.config import schemas

settings = dynaconf.Dynaconf(
    settings_files=['settings.toml', '.secrets.toml'],
    environments=True,
    envvar_prefix=False,
    ignore_unknown_envvars=True,
    merge_enabled=True,
)

app_settings = schemas.AppSettings.model_validate(settings.APP)
server_settings = schemas.ServerSettings.model_validate(settings.SERVER)
