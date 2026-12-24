# auto-transfer-plugins

[自动转种（auto-transfer）](https://github.com/Kuanghom) 的官方插件仓库与示例插件集合。

插件中心默认读取本仓库根目录的 `package.v3.json` 索引，在「插件中心 → 插件市场」中即可在线浏览、安装和更新插件。

## 已收录插件

| 插件 ID | 名称 | 分类 | 版本 | 说明 |
| --- | --- | --- | --- | --- |
| `title_prefix_suffix` | 标题前后缀 | 元数据 | v1.0.0 | 在发布到目标站的标题前 / 后追加自定义文本，支持按目标站限定 |

## 如何在自动转种中使用

1. 打开自动转种 Web 控制台，进入 **扩展与通知 → 插件中心**。
2. 切换到 **插件市场** 页签，仓库地址默认已配置为：

   ```text
   https://github.com/Kuanghom/auto-transfer-plugins
   ```

   如果需要使用自己的仓库，可在「市场设置」中修改或追加仓库地址（每行一个）。
3. 在市场列表中找到需要的插件，点击 **安装**。
4. 回到 **我的插件**，打开启用开关，点击 **配置** 填写参数并保存，插件会热加载生效。

索引有 5 分钟内存缓存；点击「刷新市场」可强制重新拉取。

## 仓库结构

```text
auto-transfer-plugins/
├── README.md                       # 仓库说明
├── package.v3.json                 # 插件市场索引（MoviePilot 风格，键为插件 ID）
└── plugins.v3/
    └── title_prefix_suffix/        # 示例插件目录
        ├── plugin.py               # 插件入口，需定义 PluginBase 子类
        ├── icon.svg                # 插件卡片图标
        └── README.md               # 插件说明
```

插件目录放在 `plugins.v3/<id>/` 或 `plugins/<id>/` 下均可，入口文件可以是 `plugin.py` 或 `__init__.py`（MoviePilot 风格）。

## 索引格式

`package.v3.json`（也支持 `plugin_market.json` / `package.json`）：

```json
{
  "title_prefix_suffix": {
    "name": "标题前后缀",
    "version": "1.0.0",
    "author": "Kuanghom",
    "description": "在发布到目标站的标题前 / 后追加自定义文本，支持按目标站限定",
    "labels": "元数据",
    "icon": "plugins.v3/title_prefix_suffix/icon.svg",
    "homepage": "https://github.com/Kuanghom/auto-transfer-plugins",
    "path": "plugins.v3/title_prefix_suffix",
    "history": {
      "v1.0.0": "首个示例版本"
    }
  }
}
```

常用字段缚

| 字段 | 说明 |
| --- | --- |
| `name` | 插件显示名称 |
| `version` | 版本号，用于判断是否有更新 |
| `author` | 作者 |
| `description` | 插件说明 |
| `labels` / `kind` | 分类：`源站适配` / `目标站适配` / `过滤规则` / `元数据` / `通知增强` / `工具` |
| `icon` | 插件图标地址，支持 `https://` 地址或相对仓库的路径 |
| `path` | 插件目录相对仓库路径（可省略，默认匹配 `plugins.v3/<id>/` 或 `plugins/<id>/`） |
| `homepage` | 项目主页 |
| `history` | 版本历史（对象或 `[{version, description}]` 列表） |
| `release` | 设为 `false` 时市场显示「未发布」，不允许在线安装 |

## 示例插件：标题前后缀

`plugins.v3/title_prefix_suffix/` 演示了完整的插件写法：

- 类元数据：`id` / `name` / `version` / `author` / `kind` / `icon` / `description`
- `config_groups`：生成 Web 配置表单（前缀、后缀、生效目标站）
- `on_meta(meta, context)`：在 `phase == "final"` 时改写 `meta["title"]`
- `on_config_saved()`：配置保存后调

可以直接复制该目录，修改目录名、`id` 与 `name`，实现你自己的钩子后提交 Pull Request。

## 插件开发参考

在自动转种 Web 控制台的 **扩展与通知 → 插件说明** 页面可以查看完整开发文档，包括：

- 四种添加方式：GitHub 仓库市场 / 上传 Zip / 手动放入目录 / 内置示例
- 插件目录结构与元数据字段
- 生命周期钩子：`on_filter` / `on_meta` / `on_precheck` / `on_event` / `register_sources` / `register_targets`
- 事件与 Payload、源站与目标站适配器开发

## 注意事项

- 插件是运行在服务端进程内的 Python 代码，请只安装你信任的插件。
- 仓库需要公开可访问；私有仓库暂不支持。
- 单次安装下载的压缩包上限 80MB，只解压目标插件目录，解压后体积上限 16MB。
