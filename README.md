# Kizuna-Lab 無料ツール集 / Free Starter Tools

Discord BOTとLinuxサーバー運用の入門用無料ツールです。
Free starter tools for Discord bots and Linux server setup.

## 中身 / Contents

### discord-bot-starter/ — Discord BOT入門版

Python (discord.py) 製の最小BOTです。新規メンバーへの挨拶、`!ping`、`!help` が入っています。

使い方:
1. [Discord Developer Portal](https://discord.com/developers/applications) でBOTを作成し、トークンを取得する。あわせて「Server Members Intent」と「Message Content Intent」を有効化する
2. `pip install -r discord-bot-starter/requirements.txt`
3. 環境変数 `DISCORD_TOKEN` にトークンを設定して `python discord-bot-starter/bot.py`

挨拶チャンネル名と文面は `bot.py` 冒頭の定数を書き換えてください。

### server-starter/ — サーバー初期設定 入門版

Ubuntu / Debian系サーバーを立てた直後の最低限の設定（システム更新、ufw有効化、セキュリティ更新の自動適用）を1本にまとめたスクリプトです。

使い方: `sudo bash server-starter/setup.sh`
SSHポートを変更している場合は `SSH_PORT=2222 sudo -E bash server-starter/setup.sh` のように指定してください。

## 有料版・代行メニュー / Paid products & services

無料版で足りない分は、完成品の販売と作成代行を受け付けています。注文・相談はDMへ。お支払いは先払い（PayPay / Amazonギフト券）、納品は共有リンクです。

| メニュー | 価格 |
|---|---|
| Discord BOTテンプレート（ロール付与・お知らせ・設定分離） | 1,000円 |
| Linuxサーバー初期構築スクリプト集（ユーザー作成・SSH硬化・バックアップ等5本） | 500円 |
| 上記2点セット | 1,000円 |
| Discord BOT作成代行 | 5,000円〜 |
| Discordサーバー構築＋BOT＋月額保守 | 月1,500円 |
| Minecraft / ゲームサーバー構築・保守 | 月1,500円 |
| Linuxサーバー構築代行 | 8,000円〜 |
| サーバー・サイト月額保守（監視・更新・障害対応） | 月1,500円 |
| 小さい自動化ツール作成 | 3,000円〜 |
| Web表示修正 | 2,000円〜 |
| アイコン・ヘッダー制作 | 1,000円 |
| 小さいお店のHP制作 | 8,000円 |
| ローカルLLM導入支援 | 8,000円 |

相談先: Instagram / Threads / X @kizuna_lab_jp のDM

---

## English

Free starter tools by Kizuna-Lab:

- **discord-bot-starter/** — Minimal Python Discord bot (welcome message, `!ping`, `!help`). Set the `DISCORD_TOKEN` environment variable and run `python bot.py`. Enable the Server Members and Message Content intents in the Developer Portal.
- **server-starter/** — One-script initial setup for Ubuntu/Debian servers (system update, ufw firewall, automatic security updates). Run with `sudo bash setup.sh`.

Need more? Full templates, custom Discord bot development, Discord/Minecraft/game server setup and monthly maintenance (1,500 JPY/month) are available. Contact via DM on Instagram / Threads / X: @kizuna_lab_jp. Payment in advance (PayPay / Amazon gift card; crypto accepted for overseas clients).

## License

MIT License. See [LICENSE](LICENSE).
