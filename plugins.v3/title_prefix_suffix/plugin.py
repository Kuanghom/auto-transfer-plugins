"""示例插件：标题前后缀（元数据钩子示范）。

在发布到目标站的标题前 / 后追加自定义文本，可按目标站限定；
同时演示 auto-transfer 插件的基本结构：
- 类元数据声明（id / name / version / kind / icon 等）
- config_groups Web 配置表单
- on_meta(meta, context) 元数据钩子
- on_config_saved() 配置保存回调
"""
from __future__ import annotations

from typing import Any, Dict, List

from plugin_manager import PluginBase


class Plugin(PluginBase):
    id = "title_prefix_suffix"
    name = "标题前后缀"
    version = "1.0.0"
    author = "Kuanghom"
    homepage = "https://github.com/Kuanghom/auto-transfer-plugins"
    kind = "元数据"
    builtin = False
    default_enabled = False
    description = (
        "在发布到目标站的标题前 / 后追加自定义文本（如 [转载] 前缀或 -AutoTransfer 后缀），"
        "支持按目标站限定；仅修改目标站发布标题，不影响源站 RSS。"
    )
    default_config = {
        "prefix": "",
        "suffix": "",
        "apply_targets": [],
    }
    config_groups = [
        {
            "key": "title",
            "title": "标题前后缀",
            "desc": "留空表示不追加；若标题已包含相同前后缀则不会重复追加。",
            "fields": [
                {
                    "path": "prefix",
                    "label": "标题前缀",
                    "type": "text",
                    "placeholder": "例如：[转载] ",
                },
                {
                    "path": "suffix",
                    "label": "标题后缀",
                    "type": "text",
                    "placeholder": "例如： -AutoTransfer",
                },
                {
                    "path": "apply_targets",
                    "label": "仅对以下目标站生效（目标站 ID，每行一个，留空=全部）",
                    "type": "list",
                    "hint": "例如 pterclub / springsunday / mteam，不区分大小写",
                },
            ],
        }
    ]

    @staticmethod
    def _as_list(value: Any) -> List[str]:
        if isinstance(value, (list, tuple)):
            return [str(x).strip() for x in value if str(x).strip()]
        return [
            line.strip()
            for line in str(value or "").replace("\r\n", "\n").split("\n")
            if line.strip()
        ]

    def on_meta(self, meta: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        if not isinstance(meta, dict):
            return meta
        ctx = context if isinstance(context, dict) else {}
        # 只在最终发布阶段修改，避免影响查重前的标题识别
        if str(ctx.get("phase") or "final") != "final":
            return meta
        cfg = self.plugin_cfg or {}
        targets = [x.lower() for x in self._as_list(cfg.get("apply_targets"))]
        target_id = str(ctx.get("target_id") or "").strip().lower()
        if targets and target_id not in targets:
            return meta
        title = str(meta.get("title") or "").strip()
        if not title:
            return meta
        prefix = str(cfg.get("prefix") or "")
        suffix = str(cfg.get("suffix") or "")
        if prefix and not title.startswith(prefix):
            title = prefix + title
        if suffix and not title.endswith(suffix):
            title = title + suffix
        meta["title"] = title
        return meta

    def on_config_saved(self) -> None:
        self.logger.info("标题前后缀插件配置已更新")
