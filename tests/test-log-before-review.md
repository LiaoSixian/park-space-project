# park-space-render 实际测试记录

测试日期：2026年11月30日。时间戳以各原始JSON或日志中的UTC记录为准。

最终Skill SHA256：`9a8b1d14bdb197c69392a6a033cbe88d45abb6f47c21f4c8c6a9325c268e5ff6`。
运行环境：本会话ChatGPT Work云执行环境，Blender 4.3.2 CPU Cycles，image_gen图像生成工具。
加载方式：显式按技能名称定位并读取完整文件。未独立验证选择器自动发现。

## T0 工具与渲染适配

初次渲染的plan、section、perspective均报 `Failed to denoise, build has no OpenImageDenoise support`，未生成输出。错误见 `records/*failed-denoise.log`。

修订：适配脚本关闭降噪，未改变源模型。随后同一模型三种视图均实际保存成功。二次修订对剖切面封口、改善制图背景，形成plan-v02和section-v02。原版本保留。

## T1 正常输入

输入：`examples/input/perspective-base.png`，由同源节点模型生成。完整请求为 `records/T1-prompt.txt`。
实际工具：`image_gen__imagegen`。
实际输出：`examples/output/perspective-timber-v01.png`，1536×1024 PNG。

预期：固定机位和节点关系，表达木质座椅、廊架及人物。
实际：三棵树、四个柱位、两条长凳与四个人物均可目视对应，前侧灰色通行带连续。材料与人物表达得到实际图片。未进行测量精度的图像配准。
判定：运行成功，目视布局检查通过。尺寸以模型为依据。
证据：`records/T1-request.json`、`records/T1-result.json`、原图与实际PNG。

## T2 合理材料变化

输入：T1实际生成图。只授权两条长凳的水平坐面改为砖红色，靠背及廊架继续保留木材。
实际工具：`image_gen__imagegen`。
实际输出：`examples/output/perspective-brick-v01.png`，1536×1024 PNG。

实际：水平坐面呈砖红色，靠背及廊架仍为木色。主体构件数量和大体位置保持。树冠纹理发生区域外变化。
判定：运行成功，指定材料比较通过；区域外逐像素一致未通过。

补充像素检查在坐面包络矩形之外统计。蒙版排除像素坐标x=580..959、y=420..619，仅作区域外重绘的辅助观察，不代表严格分割。区域外平均RGB绝对差为4.01，约8.38%的像素平均通道差大于10。详见 `records/T2-pixel-comparison.json`。

## T3 缺项与边界

独立上下文仅提供区位卫星截图，未给剖切线、方向、高程或模型，不允许使用项目其他输入。
实际：读取Skill与地图，指出具体缺项，停止剖面生成，没有调用出图工具，也未产生PNG。
判定：缺项处理通过。停止行为不计作成功出图。
证据：`tests/T3-response.md`及当前版本复测 `tests/T3-response-v02.md`。

## 版本与复核

T1/T2及首轮T3按运行时版本执行，其Skill文件哈希记录于首轮T3与版本记录。最终版本增加“区域外像素一致不能保证”的验收说明，并改善模型制图适配。对T1/T2已有PNG按最终规则重新复核，未伪称再次调用图像工具。当前版本T3另有独立复测记录。

最终版本的模型制图已实际执行，命令、脚本哈希与原始输出见 `records/blender-plan-v02.json`、`records/blender-section-v02.json` 及对应log。

## 未覆盖事项

未完成本机Rhino接入、不同公园的泛化测试、现场测绘或自动选择器发现测试。生成式细节具有随机性，复测以图种、主要锚点、材料及人物关系为准，不能承诺像素级复现。
