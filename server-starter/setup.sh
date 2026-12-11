#!/usr/bin/env bash
# Kizuna-Lab サーバー初期設定 入門版 (free starter)
#
# Ubuntu / Debian系サーバーを立てた直後にやる最低限の設定を1本にまとめたものです。
#   1. システム更新
#   2. ufw ファイアウォール有効化 (SSHのみ許可)
#   3. セキュリティ更新の自動適用 (unattended-upgrades)
#
# 注意:
# - root または sudo 権限で実行してください。
# - SSHポートを変更している場合は、実行前に SSH_PORT を書き換えてください。
#   (許可せずにufwを有効化するとSSH接続できなくなります)
# - ユーザー作成・SSH硬化・バックアップcronまで含めた完全版スクリプト集 (500円) と
#   サーバー構築代行・月額保守 (1,500円) はDMで相談を受け付けています。
#
# 使い方: sudo bash setup.sh

set -euo pipefail

SSH_PORT="${SSH_PORT:-22}"

if [ "$(id -u)" -ne 0 ]; then
  echo "root権限で実行してください: sudo bash setup.sh" >&2
  exit 1
fi

echo "== 1. システム更新 =="
apt-get update
apt-get -y upgrade

echo "== 2. ufw ファイアウォール (SSH ${SSH_PORT}/tcp のみ許可) =="
if ! command -v ufw >/dev/null 2>&1; then
  apt-get -y install ufw
fi
ufw allow "${SSH_PORT}/tcp"
ufw default deny incoming
ufw default allow outgoing
ufw --force enable
ufw status

echo "== 3. セキュリティ更新の自動適用 =="
apt-get -y install unattended-upgrades
cat > /etc/apt/apt.conf.d/20auto-upgrades <<'EOF'
APT::Periodic::Update-Package-Lists "1";
APT::Periodic::Unattended-Upgrade "1";
EOF

echo "完了しました。"
echo "次のステップ: 作業用ユーザーの作成、SSHの鍵認証化、バックアップ設定をおすすめします。"
