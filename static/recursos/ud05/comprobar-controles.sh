#!/usr/bin/env bash
# Comprueba en un servidor Debian algunos controles técnicos derivados del ENS (RD 311/2022, anexo II)
# y deja un informe con la evidencia de cada uno. Práctica 5.3 · Normativa de ciberseguridad (5026).
# Uso: sudo ./comprobar-controles.sh [fichero-informe.md]
# No cambia nada en el sistema: solo lee la configuración.
set -uo pipefail

INFORME=${1:-controles-$(hostname)-$(date +%F).md}
ok=0; ko=0

if [[ $EUID -ne 0 ]]; then echo "Ejecútalo con sudo para poder leer toda la configuración."; exit 1; fi

control() {  # control "medida ENS" "descripción" orden-de-comprobación
  local medida=$1 desc=$2; shift 2
  local salida
  if salida=$("$@" 2>&1); then
    echo "| $medida | $desc | ✅ cumple | \`$(echo "$salida" | head -1 | tr '|' '/' )\` |" >> "$INFORME"; ((ok++))
  else
    echo "| $medida | $desc | ❌ no cumple | \`$(echo "${salida:-sin salida}" | head -1 | tr '|' '/')\` |" >> "$INFORME"; ((ko++))
  fi
}


{
  echo "# Comprobación de controles técnicos · $(hostname)"
  echo
  echo "Fecha: $(date -Is) · Sistema: $(. /etc/os-release; echo "$PRETTY_NAME") · Núcleo: $(uname -r)"
  echo
  echo "| Medida ENS | Control | Resultado | Evidencia |"
  echo "|---|---|---|---|"
} > "$INFORME"

control "op.acc.6" "SSH no admite el acceso directo de root" \
  bash -c 'v=$(sshd -T 2>/dev/null | awk "\$1==\"permitrootlogin\"{print \$2}"); echo "PermitRootLogin $v"; [[ $v == no || $v == prohibit-password ]]'
control "op.acc.6" "SSH no admite contraseñas (solo claves)" \
  bash -c 'v=$(sshd -T 2>/dev/null | awk "\$1==\"passwordauthentication\"{print \$2}"); echo "PasswordAuthentication $v"; [[ $v == no ]]'
control "op.acc.6" "Contraseñas locales de al menos 12 caracteres (pam_pwquality)" \
  bash -c 'v=$(grep -hE "^\s*minlen" /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf 2>/dev/null | tail -1 | tr -dc 0-9); echo "minlen=${v:-sin definir}"; [[ ${v:-0} -ge 12 ]]'
control "op.exp.4" "Actualizaciones de seguridad automáticas activadas" \
  bash -c 'dpkg -s unattended-upgrades >/dev/null 2>&1 && grep -qs "Unattended-Upgrade \"1\"" /etc/apt/apt.conf.d/20auto-upgrades && echo "unattended-upgrades activo"'
control "op.exp.4" "Sin actualizaciones de seguridad pendientes" \
  bash -c 'n=$(apt-get -s upgrade 2>/dev/null | grep -c "^Inst.*security"); echo "$n paquetes de seguridad pendientes"; [[ $n -eq 0 ]]'
control "op.exp.8" "Registro de auditoría del sistema (auditd) en marcha" \
  bash -c 'systemctl is-active auditd'
control "op.exp.8" "El diario de systemd se guarda en disco" \
  bash -c 'v=$(grep -hE "^\s*Storage=" /etc/systemd/journald.conf /etc/systemd/journald.conf.d/*.conf 2>/dev/null | tail -1); echo "${v:-Storage=auto}"; [[ -d /var/log/journal ]]'
control "op.exp.8" "La hora está sincronizada (necesario para la trazabilidad)" \
  bash -c 'v=$(timedatectl show -p NTPSynchronized --value); echo "NTPSynchronized=$v"; [[ $v == yes ]]'
control "mp.com.1" "Cortafuegos activo con política de entrada restrictiva" \
  bash -c 'nft list ruleset 2>/dev/null | grep -qE "hook input .*policy drop" && echo "nftables: input policy drop"'
control "mp.info.6" "Hay copias de seguridad recientes (menos de 24 h) en /var/backups/mitienda" \
  bash -c 'f=$(find /var/backups/mitienda -type f -mmin -1440 2>/dev/null | head -1); echo "${f:-ninguna copia reciente}"; [[ -n $f ]]'

{
  echo
  echo "**Resultado:** $ok controles cumplen y $ko no cumplen."
  echo
  echo "SHA-256 de este informe (sin esta línea): se calcula con \`head -n -1 $INFORME | sha256sum\`."
} >> "$INFORME"

cat "$INFORME"
