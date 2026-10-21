# Telegram Bot API snapshot (paraphrased excerpts via WebFetch summariser)
fetched_at: 2026-10-21T07:16:20Z
Note: WebFetch returned summaries and short quotes, not full verbatim text. Only changelog chars 0-100000 and api chars 0-100000 read.

## Changelog https://core.telegram.org/bots/api-changelog
- Bot API 10.3, 2026-08-24 (current): rich message buttons, ephemeral message params, can_send_welcome_messages admin right, stopped_message_generation update.
- 10.2, 2026-07-14: ephemeral messages, Communities, subscription updates, Mini App hardening.
- 10.1, 2026-06-11: Rich Messages, join request query methods.
- 10.0, 2026-05-08: Guest mode (guest_message update, guest_bot_caller_user), business bots manage accounts without Premium, bot-to-bot messaging.
- 9.6 2026-04-03, 9.5 2026-03-01 (sender_tag on messages, member tags), 9.4 2026-02-09, 9.3 2025-12-31.
- No entry mentioning message.from semantics, sender_chat, privacy mode, secret_token or update_id ordering in these entries.

## Bot API reference https://core.telegram.org/bots/api
- Message.from: "Sender of the message; may be empty for messages sent to channels."
- Message.sender_chat: "Sender of the message when sent on behalf of a chat."
- setWebhook secret_token: "A secret token to be sent in a header 'X-Telegram-Bot-Api-Secret-Token' in every webhook request, 1-256 characters."
- update_id: "Update identifiers start from a certain positive number and increase sequentially"; useful with webhooks to "ignore repeated updates or to restore the correct update sequence, should they get out of order."

## Privacy mode https://core.telegram.org/bots/features#privacy-mode
Enabled by default except bots added to a group as admins (bot admins always receive all messages). With privacy mode a bot sees: commands explicitly meant for it; general commands (e.g. /start) if it was the last bot to send a message to the group; inline messages sent via the bot; replies to messages meant for the bot. Always received: all service messages, all messages from private chats, all messages from channels where it is a member.
