# 心镜方AI预调研问卷飞书发布说明 v1

## 发布对象

- 问卷来源文件：`04_Outputs/20260713_XinJingFangAI_Respondent_Questionnaire_v1.1.md`
- 飞书 Base 名称：`心镜方AI大学生焦虑体验与产品需求预调研问卷_v1.1`
- Base token：`Pgh0bu8fqaJVvbs0Y4Bct4ykncc`
- Table ID：`tblikftxDOvhdb9e`
- Form ID：`vewq2KNfap`
- Base 链接：`https://mcnab2mn8tcf.feishu.cn/base/Pgh0bu8fqaJVvbs0Y4Bct4ykncc`

## 已完成状态

- 已通过飞书 CLI 使用用户身份创建多维表格和表单。
- 已将问卷 v1.1 写入飞书表单，共 63 道题。
- 已删除默认占位题，仅保留正式问卷题目。
- 已验证表单题目数量：`total=63`。
- 第一题：`Q1 你的年龄是：____ 周岁`
- 最后一题：`Q63 你最希望心镜方AI帮助你解决什么问题？或者你最不希望它做什么？`

## 公开权限状态

飞书 Drive 公开权限已设置并验证：

- `external_access: true`
- `invite_external: true`
- `share_entity: anyone`
- `link_share_entity: anyone_readable`
- `security_entity: anyone_can_view`

这表示 Base 文档层面已允许外部访问和任意人链接访问。

## 当前限制

飞书 CLI 当前可读取内部 Form ID，但 `form-get` / `form-list` 未返回表单填写分享链接的 `share_token`。CLI 文档显示真实填写链接格式为：

```text
https://<tenant>.feishu.cn/share/base/form/<share_token>
```

因此，最终给被试填写的匿名表单链接仍需要在飞书网页端打开 Base 后，从表单视图的“分享/发布/复制链接”入口复制一次。拿到 `/share/base/form/...` 链接后，可以再用 CLI 的 `base +form-detail --share-token <share_token>` 验证题目结构与可提交状态。

已额外测试：`https://mcnab2mn8tcf.feishu.cn/share/base/form/vewq2KNfap` 会跳转登录页，说明内部 Form ID 不是公开填写用的 `share_token`，不能直接构造最终填写链接。

## 建议后续动作

1. 打开 Base 链接：`https://mcnab2mn8tcf.feishu.cn/base/Pgh0bu8fqaJVvbs0Y4Bct4ykncc`
2. 进入表单：`心镜方AI大学生焦虑体验与产品需求预调研问卷_v1.1`
3. 在表单分享设置中复制公开填写链接。
4. 用无痕浏览器测试一次是否无需登录即可打开并提交。
5. 小范围预调研前，先提交 1-2 条测试数据，检查多选、量表题和开放题是否落表正确。
