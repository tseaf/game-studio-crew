# game-studio-crew

手游工作室岗位班组技能：一个岗位就是一个独立 agent，12 个岗位各有负责范围、开工输入、交付物、验收人与越界禁区，用交接单和版本门禁串起来推进手游 / 小游戏开发。

适用于立项、写游戏设计方案与策划案、拆版本排期、按岗位分工推进、模拟工作室团队协作；不适用于只问引擎 API 或只修一段报错。

## 目录结构

- `SKILL.md`：核心模型、三条硬规则、快速启动、单台轮值与多 agent 派发模式
- `references/roles.md`：12 张岗位卡（负责 / 不负责 / 开工输入 / 交付物 / 验收 / 常见坑）
- `references/workflow.md`：G0–G6 版本门禁、交接单协议、裁决边界表、并行矩阵、精简 5 人兼任映射
- `references/templates.md`：立项案、系统策划案、数值表列定义、交接单、验收记录、派发片段骨架
- `scripts/init_project_docs.py`：初始化项目产出目录与交接台账

## 安装

把本仓库放进技能根目录，目录名保持 `game-studio-crew`，`SKILL.md` 位于该目录根下：

```
<skills-root>/game-studio-crew/SKILL.md
```

## 初始化项目目录

```bash
python scripts/init_project_docs.py <项目目录> --name <项目名>
```

只创建缺失的目录与空台账，已存在的文件一律不动。
