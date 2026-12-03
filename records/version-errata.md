# 早期加载记录的版本核查

核查日期：2026年11月30日。

原始记录全部保留，不回填为没有发生过的运行。

| 证据 | 实际哈希 | 本次判断 |
| --- | --- | --- |
| records/skill-load.json | 6b311ba4d4ed015769399d6e156c7758fabb9fbd445b1cda7daf4c05208cea1b | 早期加载快照记录，未随包保存相同哈希的源文件 |
| records/skill-v01-used.md | eeeee1996b9a9dfc94c1b6f08b9d2c6ed2bf8842d5c9293c6ccee60ed2bf8e71 | 所存v01原文，与早期加载快照不一致 |
| 当前提交SKILL.md | 9a8b1d14bdb197c69392a6a033cbe88d45abb6f47c21f4c8c6a9325c268e5ff6 | 与本次显式读取、实际平剖复测相同 |

因此，原 records/skill-used-version.json 中“T1_T2_T3_used_skill_sha256”不能单独证明两次早期生成式运行使用的精确文件版本。历史G1/G2实际输入、输出、调用提示词及结果哈希可以核对，但不作为最终版本逐字一致的出图证明。

为解除这一缺口，本次从已交付Git bundle独立克隆项目，完整读取最终SKILL.md，按其同源模型分支重新执行T1-final平面、T2-final有效剖面视图变化、T3-final缺少模型三项测试。三项均记录相同的最终Skill哈希及脚本哈希。两次有效出图均有新PNG，源模型哈希保持不变。证据见 records/recheck-skill-load.json、records/current-version-recheck.json 和各自完整log。

本次没有重新调用image_gen。G1/G2的树冠区域外变化仍按原图如实报告。选择器自动发现仍未独立验证。
