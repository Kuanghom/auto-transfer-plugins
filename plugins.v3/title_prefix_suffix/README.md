# 标题前后缀（title_prefix_suffix）

自动转种示例插件：在发布到目标站的标题前 / 后追加自定义文本。

## 功能

- 标题前缀：例如 `[转载] `
- 标题后缀：例如 ` -AutoTransfer`
- 仅对指定目标站生效（留空表示全部目标站）
- 相同前后缀不会重复追加；仅修改最终发布标题，不影响源站 RSS 和查重前标题

## 配置项

| 配置 | 类型 | 说明 |
| --- | --- | --- |
| `prefix` | text | 标题前缀，留空不追加 |
| `suffix` | text | 标题后缀，留空不追加 |
| `apply_targets` | list | 仅对以下目标站 ID 生效，每行一个，留空=全部 |

## 安装

在自动转种的「插件中心 → 插件市场」中找到「标题前后缀」点击安装，然后在「我的插件」中启用并填写配置即可。

## 开发要点

- 入口文件 `plugin.py` 中定义继承 `PluginBase` 的 `Plugin` 类
- `config_groups` 定义 Web 配置表单
- `on_meta(meta, context)` 在 `context["phase"] == "final"` 时修改 `meta["title"]`
