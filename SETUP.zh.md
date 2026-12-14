# April 和 Young 的设置指南（约 5 分钟）

## 最快的方式：不需要 GitHub，不需要安装

每位成员都有一个公开链接的简报，里面有你的镜头、等你处理的反馈、其他人最近做了什么，以及风格规则。每 15 分钟更新一次。

- April: https://crackyone.github.io/normal-hub/brief/april.txt
- Young: https://crackyone.github.io/normal-hub/brief/young.txt

每次开始工作时，对你的 AI（ChatGPT 或 Codex）说：

> Read https://crackyone.github.io/normal-hub/brief/april.txt and follow it while we work on NORMAL.

如果你的 AI 打不开链接，就自己打开链接，把文字粘贴给它。

汇报进度的方式不变：继续在分镜协作站点上设置镜头状态、留言或添加链接。看板会在 15 分钟内同步，
镜头下的留言会传到该镜头负责人的 AI。

这种方式下，你的 AI 知道每个人负责什么，但不会自动记录它自己的工作。想要自动记录，请用下面的完整设置。

---

# 完整设置（约 5 分钟，AI 自动记录工作）

## 1. 获取权限

1. 如果没有 GitHub 账号，先在 [github.com](https://github.com) 免费注册一个。
2. 把你的 GitHub 用户名发给 Vusal。
3. Vusal 会邀请你。在 GitHub 发来的邮件里接受邀请，或者打开
   [github.com/notifications](https://github.com/notifications) 接受。

看板地址：https://crackyone.github.io/normal-hub/ ，不需要账号就能查看。

## 2. 连接你的 Codex（A 或 B 选一个）

### A. 电脑上的 Codex（推荐：全部自动）

Codex 桌面应用、Codex CLI、VS Code 里的 Codex 插件都可以。

1. 如果电脑上没有 [git](https://git-scm.com/downloads) 和 [Python](https://www.python.org/downloads/)，先安装。
2. 在任意文件夹打开 Codex，输入：

   > 把 https://github.com/CrackyOne/normal-hub 克隆到我的"文档"文件夹并打开。

   如果 git 要求登录 GitHub，登录一次即可。
3. 在 Codex 里打开 `normal-hub` 文件夹，输入（换成你自己的名字）：

   > I am april. Follow AGENTS.md and give me my brief.

完成。以后在这个文件夹里，Codex 每次都会自动读取 `AGENTS.md`。

### B. 浏览器里的 Codex（chatgpt.com/codex）

1. 打开 [chatgpt.com/codex](https://chatgpt.com/codex)，连接你的 GitHub 账号，选择 `normal-hub` 仓库。
2. 新建任务，输入：`I am april. Follow AGENTS.md and give me my brief.`
3. 浏览器版不能直接写入仓库。任务结束时它会提示 **创建 Pull Request**，点一下，
   然后在 GitHub 上点 **Merge**。和方案 A 相比只多这一步。

## 3. 在你做片子的文件夹里也自动生效

你大概是在另一个文件夹里制作镜头。为了让 Codex 在那里也会查看团队中心，请在那个文件夹里新建一个
`AGENTS.md` 文件（已有的话就加进去），写入下面这段。记得改路径和名字：

```
I am april, a member of the NORMAL film team.
The team hub is the git repository at ~/Documents/normal-hub.
At the start of every session, go to that folder, run `git pull --rebase`, read its AGENTS.md
and run `python3 scripts/hub.py brief april --full`. Follow the rules in its hub/rules.md for
every visual. After each meaningful step, log it with scripts/hub.py as that AGENTS.md
describes, and at the end run `python3 scripts/hub.py sync april`.
```

## 4. 日常使用：直接用自然语言说

| 你对 Codex 说 | 效果 |
|---|---|
| "给我我的简报" | 你的镜头、等你处理的反馈、其他人最近做了什么 |
| "我开始做镜头 2.3" | 看板上 2.3 显示为制作中 |
| "记录：我完成了 2.3 的滑条动画" | 出现在全组动态里 |
| "2.3 可以审核了，链接是 https://..." | 状态和链接更新到看板 |
| "给 vusal 发反馈，镜头 1.5：灰色层应该和菜单边缘对齐" | Vusal 的 AI 下次开始工作时会看到 |
| "把反馈 F-... 标记为已处理，我改了颜色" | 反馈关闭 |
| "同步团队中心" | 你的改动共享给全组，看板大约一分钟内更新 |

## 需要记住的规则

- 视频和大图不要放进仓库。照常上传到你平时用的地方，把链接告诉 Codex。
- 不要手动修改 `DASHBOARD.md` 和 `hub/events/` 里的文件。
- 出错时，把错误信息复制发给 Vusal。
