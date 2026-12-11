"""Kizuna-Lab Discord BOT 入門版 (free starter)

機能:
- 新規メンバーへの挨拶メッセージ
- !ping 応答確認
- !help コマンド一覧

有料版テンプレートでは、ロール付与 (!role)・お知らせ投稿 (!announce)・
設定ファイル分離など、運用に必要な機能を追加しています。
カスタムBOTの作成代行も受け付けています (DM相談)。

使い方:
1. Discord Developer Portal でBOTを作成し、トークンを取得
2. 環境変数 DISCORD_TOKEN にトークンを設定
3. pip install -r requirements.txt
4. python bot.py
"""

import os

import discord
from discord.ext import commands

# 挨拶メッセージを送るチャンネル名 (自分のサーバーに合わせて変更)
WELCOME_CHANNEL = "general"
WELCOME_MESSAGE = "{member} さん、ようこそ！まずは自己紹介をお願いします。"

intents = discord.Intents.default()
intents.members = True  # 新規メンバー検知に必要 (Developer Portalでも有効化)
intents.message_content = True  # コマンド読み取りに必要 (同上)

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)


@bot.event
async def on_ready():
    print(f"ログインしました: {bot.user}")


@bot.event
async def on_member_join(member: discord.Member):
    channel = discord.utils.get(member.guild.text_channels, name=WELCOME_CHANNEL)
    if channel is not None:
        await channel.send(WELCOME_MESSAGE.format(member=member.mention))


@bot.command()
async def ping(ctx: commands.Context):
    """応答確認"""
    latency_ms = round(bot.latency * 1000)
    await ctx.send(f"Pong! ({latency_ms}ms)")


@bot.command(name="help")
async def help_command(ctx: commands.Context):
    """コマンド一覧"""
    await ctx.send(
        "使えるコマンド:\n"
        "!ping - 応答確認\n"
        "!help - この一覧"
    )


def main():
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise SystemExit("環境変数 DISCORD_TOKEN を設定してください。")
    bot.run(token)


if __name__ == "__main__":
    main()
