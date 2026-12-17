#!/usr/bin/env bash
# Aplica a Nextcloud una configuración de privacidad por defecto (art. 25 RGPD) y la deja registrada.
# Práctica 4.3 · Normativa de ciberseguridad (5026).
# Uso (en la carpeta del compose.yaml):  ./privacidad-por-defecto.sh
# Cada ajuste lleva su motivo: la salida es la evidencia de la configuración aplicada.
set -euo pipefail

occ() { docker compose exec -T -u www-data app php occ "$@"; }

echo "== Nextcloud: $(occ status --output=json | sed -n 's/.*"versionstring":"\([^"]*\)".*/\1/p')"

ajuste() {  # ajuste "motivo" orden...
  local motivo=$1; shift
  printf '\n[%s]\n  → occ %s\n' "$motivo" "$*"
  occ "$@"
}

# 1. Compartir: minimización y limitación del plazo
ajuste "Enlaces públicos con caducidad por defecto"           config:app:set core shareapi_default_expire_date --value=yes
ajuste "Caducidad máxima de 7 días"                            config:app:set core shareapi_expire_after_n_days --value=7
ajuste "La caducidad es obligatoria"                           config:app:set core shareapi_enforce_expire_date --value=yes
ajuste "Contraseña obligatoria en los enlaces públicos"        config:app:set core shareapi_enforce_links_password --value=yes
ajuste "Sin subida pública a carpetas compartidas"             config:app:set core shareapi_allow_public_upload --value=no
ajuste "Sin volver a compartir lo que otro ha compartido"      config:app:set core shareapi_allow_resharing --value=no
ajuste "No mostrar la lista de usuarios al compartir"          config:app:set core shareapi_allow_share_dialog_user_enumeration --value=no

# 2. Conservación limitada
ajuste "Papelera: borrado automático a los 30 días"            config:system:set trashbin_retention_obligation --value="auto, 30"
ajuste "Versiones antiguas: borrado a los 90 días"             config:system:set versions_retention_obligation --value="auto, 90"
ajuste "Registro de actividad: 90 días"                        config:system:set activity_expire_days --value=90 --type=integer

# 3. Perfiles no públicos por defecto
ajuste "Perfiles de usuario desactivados"                      config:system:set profile.enabled --value=false --type=boolean

# 4. Contraseñas y segundo factor
ajuste "Política de contraseñas activada"                      app:enable password_policy
ajuste "Contraseñas de al menos 12 caracteres"                 config:app:set password_policy minLength --value=12
ajuste "Comprobar contraseñas filtradas (Have I Been Pwned)"   config:app:set password_policy enforceHaveIBeenPwned --value=1
# twofactor_totp viene incluida en las versiones recientes; si no, se descarga de la tienda de aplicaciones
if ! ajuste "Segundo factor TOTP disponible" app:enable twofactor_totp; then
  ajuste "Descargar el segundo factor TOTP" app:install twofactor_totp \
    || echo "  (no se pudo instalar desde la tienda de aplicaciones: ¿hay salida a Internet?)"
fi
echo
echo "Para obligar a usar el segundo factor, cuando cada persona lo haya configurado:"
echo "  docker compose exec -u www-data app php occ twofactorauth:enforce --on"

echo
echo "== Configuración resultante (compártela como evidencia, no contiene contraseñas)"
occ config:list core | grep -E '"shareapi_' || true
occ config:system:get trashbin_retention_obligation
occ config:system:get versions_retention_obligation
occ config:system:get activity_expire_days
