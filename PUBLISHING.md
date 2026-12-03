# 不使用插件的GitHub发布入口

当前仓库尚未发布。课程要求的Repository URL和GitHub最终Commit ID仍需实际发布后取得。

## 已有Git时

1. 将随包的 park-space-project.bundle 放在一个新文件夹中。
2. 在终端中执行：`git clone park-space-project.bundle park-space-project`。
3. 登录GitHub网页，创建自己拥有的空仓库。先确认地图素材的使用范围；可采用私有仓库，并按课程安排授予教师访问。
4. 在克隆后的项目中，将origin改为该仓库真实URL：`git remote set-url origin 真实仓库URL`。
5. 执行 `git push -u origin main`，按Git本身的正常认证方式完成登录。不要把访问令牌写进项目。
6. 在GitHub网页确认README、.agents/skills、输入、输出和测试日志均可访问。进入提交历史复制实际SHA，填入SUBMISSION.md。

也可用GitHub Desktop打开克隆后的项目并发布。

## 采用网页上传时

使用GitHub的Add file上传项目文件。隐藏目录可能未随拖放上传，需专门确认 `.agents/skills/park-space-render/SKILL.md` 和其引用文件齐全。网页方式会形成新的提交版本，必须使用网页实际产生的Commit ID。

## 提交前仍需补齐

姓名、学号、此前A1/框架作业及教师反馈对照。若仓库为私有，确认教师访问权限已经生效。现场尺寸与活动资料尚未核实，方案图继续使用“方案设定”的表述。
