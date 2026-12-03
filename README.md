# 黑沙环公园临街公共空间微更新设计

本项目把地图区位判断、休憩节点设计、同源制图和生成式材料比较组织为可复核的空间出图流程。个人技能名称为 `park-space-render`。

## 已完成内容

- 选定公园临街公共空间作为设计关注范围，提出研究问题和设计问题。
- 建立一个24 m × 12 m的方案节点，配置3 m连续通行带、廊架、两条长凳及三处方案树位。
- 从同一模型生成平面、剖面和固定机位透视底图。
- 实际调用图像工具生成木质坐面及砖红色坐面两张透视图。
- 完成T1正常、T2材料变化、T3缺项边界测试，保留真实失败和修订记录。

## 设计资料的性质

`examples/input/site-context.png`是用户提供的地图截图，用于区位与周边空间判断。其平台、影像日期及准确比例待登记。

`model/node-v01.blend`是本轮提出的设计节点模型。24 m × 12 m、3 m通行带、廊架高度和树位均为方案设定。模型没有从截图推算高程，尚未落实为场地测绘坐标。现场边界、入口、现状设施及高差需要进一步核实。

此前A1、理论框架作业、教师反馈及现场调查原件尚未提供。汇报如实标明本轮已完成工作及待开展工作，不冒充此前学期成果。

## 文件入口

| 文件 | 内容 |
| --- | --- |
| `.agents/skills/park-space-render/SKILL.md` | 技能规则原文件 |
| `.agents/skills/park-space-render/scripts/render_view.py` | Blender视图渲染适配脚本 |
| `model/node-v01.blend` | 可复跑的方案模型 |
| `model/scene-manifest.json` | 尺寸设定、相机、切面及空间锚点 |
| `examples/input/perspective-base.png` | 实际用于第一次生成的透视输入 |
| `examples/output/plan-recheck-v03.png` | 同源模型平面表达 |
| `examples/output/section-recheck-v03.png` | 同源模型A-A剖面 |
| `examples/output/perspective-timber-v01.png` | G1实际生成图（历史T1） |
| `examples/output/perspective-brick-v01.png` | G2实际生成图（历史T2） |
| `tests/test-log.md` | 三类测试、版本关系与核对结论 |
| `records/execution-record.html` | 完整执行记录整理页 |
| `reports/` | 汇报文件与逐页内容 |

## 运行环境与技术路线

实际执行环境是本会话中的ChatGPT Work及云执行环境。模型制图工具是Blender 4.3.2，使用CPU Cycles。生成式透视表达实际使用会话提供的 `image_gen__imagegen` 工具。

本项目采用基于设计视图的生成式转换，另保留同源模型的平剖制图作校核。未使用Rhino、Rhino MCP或未配置的API。本文记录的显式使用方式是按技能名称定位并读取完整SKILL.md，再遵循其步骤执行。未独立验证技能选择器自动发现。

## 复跑模型视图

安装具备Cycles的Blender，在项目根目录执行以下命令。脚本会读取模型，不将修改保存回原模型。输出文件已存在时需另选新文件名。

```sh
blender -b --python .agents/skills/park-space-render/scripts/render_view.py -- --model model/node-v01.blend --manifest model/scene-manifest.json --view plan --out reproduced/plan.png
blender -b --python .agents/skills/park-space-render/scripts/render_view.py -- --model model/node-v01.blend --manifest model/scene-manifest.json --view section --out reproduced/section.png
blender -b --python .agents/skills/park-space-render/scripts/render_view.py -- --model model/node-v01.blend --manifest model/scene-manifest.json --view perspective --out reproduced/perspective.png
```

当前适配脚本的剖切范围是y=0、向+y观看。其他切面需修改清单与脚本，不能只更换文字标签。

## 调用生成式透视分支

在能读取项目且提供实际图像编辑工具的Agent环境中，显式选择 `park-space-render`。Codex可使用 `$park-space-render`，本窗口可使用已保存的同名技能入口。把 `examples/input/perspective-base.png` 作为编辑目标，按 `records/T1-prompt.txt` 运行。T2以T1图片为编辑目标，仅授权改变两条长凳的水平坐面。

生成式试验现编号为G1/G2，原文件名T1/T2保留。完整原始提示词及实际结果分别保存在T1/T2的request、prompt和result文件中。若当前环境没有该图像工具，技能应报告缺少执行能力，不能用提示词文本代替生成图片。第三方账户或工具依赖须由复测者自行具备；本项目不包含密钥。

## 本次核查与最终版本测试

汇报现为14页核心内容加2页附录，补入Skill原文、平面A-A标记、概念关系图及资料来源。
最终版本的正式测试编号为T1-final平面、T2-final有效剖面视图变化、T3-final缺模型。原生成式试验G1/G2仍对应历史records/T1、T2文件。

发现早期加载记录与所存v01原文哈希不一致，已保留原记录并写明勘误。随后从交付Git bundle独立克隆项目，读取最终Skill，以同一源模型真实复跑两次有效出图和一次缺项测试。详见tests/test-log.md、records/version-errata.md、records/current-version-recheck.json。

完整核查结果及仍影响课程提交的缺项见reports/核查记录.md。无需安装额外插件的发布方法见PUBLISHING.md。

## 验证与限制

T1取得实际图片，主要对象数量与布局目视可对应。T2的坐面材料变化成功，但树冠纹理等区域外细节也变化。因此，图像生成成功、目视布局保持和区域外像素完全一致是三个不同结论。生成图不能替代模型尺寸校核。

T3仅提供地图截图，技能指出缺少剖切线、方向和高程，停止生成。该停止行为通过缺项测试，不计作成功出图。

首轮模型渲染遇到缺少OpenImageDenoise的错误；关闭降噪后以同一模型复测成功。保留原错误及修订后日志。

## GitHub提交

仓库尚未发布。本地提交记录位于随附版本资料。用户选择不安装GitHub连接插件；可按PUBLISHING.md通过网页、Git或GitHub Desktop自行发布。发布后须在提交说明中填写真实Repository URL、Skill名称和GitHub最终Commit ID。网页逐文件上传会生成新的Commit，不能把本地SHA冒充为GitHub指定版本。

可优先创建私有个人仓库，并根据教师公布的GitHub用户名授予访问权限。公开地图截图前应补充来源并核实使用授权。不要上传账号凭证。

## 资料来源与AI协作

- 用户提供的卫星地图及三份课程任务文件。
- 澳门公共建设局，2026年11月26日，东北空中走廊分阶段有序开放公告：https://www.gov.mo/zh-hant/news/1284946/
- WHO，Outdoor Spaces and Buildings：https://extranet.who.int/agefriendlyworld/age-friendly-practices/outdoor-spaces-and-buildings/
- Agent Skills规范：https://agentskills.io/specification
- OpenAI，Build skills：https://learn.chatgpt.com/docs/build-skills

本轮由用户授权助手代拟空间任务。ChatGPT辅助编写规则、节点建模、代码、图像生成和汇报整理，记录真实工具行为。提交作者需理解并能够解释核心规则、设计取舍与测试结论。现有资料不包括作者姓名与学号。
