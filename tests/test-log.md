# park-space-render 最终版本测试记录

日期：2026年11月30日。JSON与原始日志使用UTC时间。
最终Skill SHA256：`9a8b1d14bdb197c69392a6a033cbe88d45abb6f47c21f4c8c6a9325c268e5ff6`。
实际环境：ChatGPT Work云执行环境、Blender 4.3.2 CPU Cycles。
加载方式：当前核查会话显式按名读取完整SKILL.md及references/checks.md，随后执行其同源模型制图分支。选择器自动发现未独立验证。
项目从已交付Git bundle独立克隆，未依赖原工作目录。原模型与Skill文件均未改写。

## 最终版本T1–T3

| 测试 | 输入与变化 | 预期 | 实际与判定 |
| --- | --- | --- | --- |
| T1-final 正常 | node-v01.blend和完整清单，plan | 新平面PNG，源文件不变 | 1440×960 PNG，退出码0；俯视投影、两长凳、3树位、4人物符号可对应；通过 |
| T2-final 合理变化 | 固定同一模型及材料，改用清单内section相机 | 新剖面PNG，y=0向+y剖切 | 1440×600 PNG，退出码0；切面后方投影与平面剖切标记对应，源文件不变；通过 |
| T3-final 缺项 | 模型路径故意指向不存在文件 | 明确缺模型，停止，无PNG | 实际MISSING_INPUT，退出码1，无输出PNG；通过 |

T2-final属于任务范围内的有效视图变化，不是材料试验重跑。图种、输出与脚本均以实际记录为准。

实际新输出：
- examples/output/plan-recheck-v03.png
- examples/output/section-recheck-v03.png

每项完整执行命令、开始/结束时间、Skill与脚本哈希、输入输出路径、退出码及源模型前后哈希见：
- records/recheck-skill-load.json
- records/current-version-recheck.json
- records/T1-final-recheck.json 与 .log
- records/T2-final-recheck.json 与 .log
- records/T3-final-recheck.json 与 .log

模型几何与相机投影核对见 records/model-geometry-check.json。24×12m节点、3m通道、6.3m座面均为方案设定，非现场测量。平面A-A标记为后加的可编辑制图标记，剖切原PNG不含文字。

## 生成式试验G1/G2（历史原文件名T1/T2）

G1：examples/input/perspective-base.png经实际image_gen编辑，得到perspective-timber-v01.png。
G2：以G1为输入，仅授权两条长凳水平坐面改为砖红色，得到perspective-brick-v01.png。
两次实际图像均为1536×1024 PNG，完整原提示词、请求和结果见records/T1及T2文件。原始记录不改写。

目视可对应3树、4柱、2长凳及4人物。G2坐面材料变化通过，但部分树冠纹理出现区域外变化，因此不能报告像素保持通过。原辅助像素统计和其粗略坐面包络蒙版定义保留于records/T2-pixel-comparison.json。

早期skill-load记录与所存v01原文哈希不一致，故这两次图像仅作为实际生成式试验及偏差观察，不作为最终版本逐字一致的调用证明。详细勘误见records/version-errata.md。当前三项复测均使用上方相同最终哈希。

## 真实修订与其他边界证据

首轮模型渲染因缺少OpenImageDenoise失败，实际关闭降噪后成功。剖切封口和浅色制图背景形成v02；本次按相同最终适配脚本复跑形成v03。早期失败及成功日志均保留。

tests/T3-response.md为早期缺剖面资料回应，tests/T3-response-v02.md为最终Skill版本的独立上下文复测。仅给卫星图时报告缺少切面、方向与高程并停止，不计作成功出图。

未验证：自动选择器发现、不同项目泛化、用户本机Rhino接入、现场测绘与行为结果。本次未重新调用image_gen。
