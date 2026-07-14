import json
import os
import subprocess
from datetime import datetime
from pathlib import Path


LARK = r"C:\Users\33546\AppData\Roaming\npm\lark-cli.cmd"
OUT = Path(r"E:\33546\project\Workspace\Project_005_PsychologyAgent\04_Outputs")
IDENTITY = "user"

LIKERT = [
    {"name": "1 非常不同意", "hue": "Gray"},
    {"name": "2 比较不同意", "hue": "Blue"},
    {"name": "3 不确定/一般", "hue": "Yellow"},
    {"name": "4 比较同意", "hue": "Green"},
    {"name": "5 非常同意", "hue": "Green"},
]


def run(args):
    proc = subprocess.run(
        [LARK, *args],
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            "Command failed:\n"
            + " ".join([LARK, *args])
            + "\nSTDOUT:\n"
            + proc.stdout
            + "\nSTDERR:\n"
            + proc.stderr
        )
    return json.loads(proc.stdout)


def select_q(title, options, required=True, multiple=False, description=None):
    q = {
        "type": "select",
        "title": title,
        "required": required,
        "multiple": multiple,
        "option_display_mode": 1,
        "options": [{"name": item, "hue": "Blue"} for item in options],
    }
    if description:
        q["description"] = description
    return q


def likert_q(n, dim, text, description=None):
    q = {
        "type": "select",
        "title": f"Q{n}【{dim}】{text}",
        "required": True,
        "multiple": False,
        "option_display_mode": 1,
        "options": LIKERT,
    }
    if description:
        q["description"] = description
    return q


def text_q(n, title, description=None, required=False):
    q = {"type": "text", "title": f"Q{n} {title}", "required": required}
    if description:
        q["description"] = description
    return q


def questions():
    intro = (
        "本问卷匿名填写，不收集姓名。结果仅用于课程/项目研究与产品设计分析，"
        "不作为医学诊断，也不能替代专业心理咨询或医疗服务。预计填写时间 8-12 分钟。"
    )
    q = [
        text_q(1, "你的年龄是：____ 周岁", intro, True),
        select_q("Q2 你的性别是：", ["男", "女", "其他", "不愿透露"]),
        select_q("Q3 你目前所在年级是：", ["大一", "大二", "大三", "大四", "大五及以上", "研究生", "其他"]),
        select_q("Q4 你的学历层次是：", ["专科", "本科", "硕士研究生", "博士研究生", "其他"]),
        select_q(
            "Q5 你的专业类别更接近：",
            ["哲学", "经济学", "法学", "教育学", "文学", "历史学", "理学", "工学", "农学", "医学", "管理学", "艺术学", "其他或交叉学科"],
        ),
        select_q("Q6 你的生源地或主要成长地区是：", ["直辖市或省会城市", "地级市", "县城", "乡镇或农村", "其他"]),
        select_q(
            "Q7 你每月可支配生活费大约为：",
            ["1000 元以下", "1000-1500 元", "1501-2000 元", "2001-3000 元", "3000 元以上", "不便透露"],
        ),
        likert_q(8, "家庭焦虑", "我对于家庭未来的发展状况感到忧虑。", "第二部分：情境焦虑。请根据近一个月真实感受作答。"),
        likert_q(9, "家庭焦虑", "家庭氛围或家庭关系有时会让我感到压迫。"),
        likert_q(10, "家庭焦虑", "当家庭对我有较高期待时，我会感到明显紧张。"),
        likert_q(11, "学习焦虑", "学习时我经常心烦意乱，注意力难以集中。"),
        likert_q(12, "学习焦虑", "上课或自学时，如果一时理解不了内容，我会感到慌张。"),
        likert_q(13, "学习焦虑", "面对考试、作业或绩点压力时，我容易担心自己不够好。"),
        likert_q(14, "未来与就业焦虑", "专升本、考研、考博、考证等升学或资格考试会让我感到紧张。"),
        likert_q(15, "未来与就业焦虑", "一想到未来的发展方向和选择，我的内心会很烦乱。"),
        likert_q(16, "未来与就业焦虑", "我常常因为担心找不到理想工作而忧心忡忡。"),
        likert_q(17, "社交焦虑", "在公共场合讲话时，我会因为紧张而表达不顺。"),
        likert_q(18, "社交焦虑", "在现实或网络中被大家关注，会让我不知所措。"),
        likert_q(19, "社交焦虑", "我担心重要的朋友、伴侣或同伴会疏远我。"),
        likert_q(20, "经济焦虑", "经济差距会让我在某些场合感到局促不安。"),
        likert_q(21, "经济焦虑", "当生活费或经济条件难以满足需要时，我会明显焦虑。"),
        likert_q(22, "外貌焦虑", "我担心自己可能因为外貌或身材而失去一些机会。"),
        likert_q(23, "外貌焦虑", "听到别人评价我的外貌或身材时，我容易感到不安。"),
        likert_q(24, "身份期待与社会角色压力", "他人对“我应该成为什么样的人”的期待会让我感到压力。"),
        likert_q(25, "身份期待与社会角色压力", "我有时会因为身份标签、性别角色或社会评价而感到受限。"),
        likert_q(26, "身份期待与社会角色压力", "当我觉得自己不符合外界期待时，会产生明显的自我怀疑。"),
        likert_q(27, "注意力检测", "为了确认你正在认真作答，请本题选择“比较不同意”。"),
        text_q(60, "请简要描述你最近最明显的一类焦虑来源。", "情境焦虑开放题。可以简短回答；如果暂时没有，可以填写“暂无”。"),
        likert_q(28, "怒：烦躁、生气、压抑后的不适", "我容易因为学习、人际或生活中的小事突然烦躁、生气。", "第三部分：情志反应。这里只了解压力反应，不做医学诊断。"),
        likert_q(29, "怒：烦躁、生气、压抑后的不适", "情绪压抑时，我会感到胸闷、憋屈或有说不出来的难受。"),
        likert_q(30, "怒：烦躁、生气、压抑后的不适", "生气之后，我常常需要较长时间才能真正平复下来。"),
        likert_q(31, "喜：情绪起伏与兴奋后的失衡", "我的情绪有时起伏较大，很难快速平静。"),
        likert_q(32, "喜：情绪起伏与兴奋后的失衡", "情绪兴奋或波动后，我的睡眠或日常节奏容易受影响。"),
        likert_q(33, "思：反复思考与难以停止的内耗", "即使事情已经结束，我也会反复回想、不断琢磨。"),
        likert_q(34, "思：反复思考与难以停止的内耗", "夜深时我容易陷入反复思考，难以停止。"),
        likert_q(35, "思：反复思考与难以停止的内耗", "压力较大时，我的食欲、胃口或消化状态容易受影响。"),
        likert_q(36, "忧：消极预期与沉重感", "我常觉得事情很难向好的方向发展。"),
        likert_q(37, "忧：消极预期与沉重感", "遇到困难时，我容易先想到不好的结果，并感到沉重。"),
        likert_q(38, "恐：担心突发事件与害怕被否定", "我经常担心一些事情会突然发生。"),
        likert_q(39, "恐：担心突发事件与害怕被否定", "我害怕自己做不好而被否定。"),
        text_q(61, "当你压力较大时，身体或情绪上最明显的反应是什么？", "情志反应开放题。可以简短回答；如果暂时没有，可以填写“暂无”。"),
        likert_q(40, "数字内耗与信息过载焦虑", "我常因刷短视频、社交媒体后产生疲惫或空虚感。", "第四部分：时代特征压力。请根据数字媒体、社交平台、效率工具、AI 技术等日常体验作答。"),
        likert_q(41, "数字内耗与信息过载焦虑", "面对大量信息时，我会出现“越看越焦虑”的情况。"),
        likert_q(42, "数字内耗与信息过载焦虑", "我有时会因为消息、通知或信息流太多而难以真正放松。"),
        likert_q(43, "社交媒体比较与错失恐惧", "看到别人在线上展示成绩或生活状态时，我容易怀疑自己。"),
        likert_q(44, "社交媒体比较与错失恐惧", "我担心错过重要消息、机会或圈层动态。"),
        likert_q(45, "自我优化与持续努力压力", "即使已经很累，我仍担心停下来会落后别人。"),
        likert_q(46, "自我优化与持续努力压力", "我常觉得自己应该持续努力，否则会有负罪感。"),
        likert_q(47, "自我优化与持续努力压力", "学习打卡、排行榜、效率工具或成功学内容会加重我的自我要求。"),
        likert_q(48, "AI 替代与技术适应焦虑", "我担心 AI 的发展会影响我的学习、就业或能力价值。"),
        likert_q(49, "AI 替代与技术适应焦虑", "当身边人都在使用 AI 工具时，我会担心自己不会用而落后。"),
        likert_q(50, "注意力检测", "为了保证问卷质量，请本题选择“非常同意”。"),
        text_q(62, "数字媒体、社交平台或 AI 工具给你带来的压力主要体现在哪些方面？", "时代特征压力开放题。可以简短回答；如果暂时没有，可以填写“暂无”。"),
        select_q(
            "Q51 你是否有过心理测评、心理咨询、学校心理中心咨询或类似求助经历？",
            ["没有相关经历", "做过心理测评", "做过学校心理中心咨询", "做过校外心理咨询", "有过其他类似求助经历", "想尝试但还没有", "不愿透露"],
            multiple=True,
            description="第五部分：产品期望。以下问题用于了解你对心镜方AI产品形态、功能和风险顾虑的看法。",
        ),
        select_q(
            "Q52 你是否使用过心理健康类产品或工具？",
            ["没有使用过", "使用过心理健康 App", "使用过心理健康小程序", "使用过情绪记录或日记工具", "使用过冥想、呼吸、放松类工具", "使用过学校或机构提供的心理服务平台", "不确定"],
            multiple=True,
        ),
        select_q(
            "Q53 你是否用过 AI 工具进行以下事情？",
            ["从未使用过", "情绪倾诉", "压力管理", "学习规划", "职业或升学咨询", "信息查询", "写作或作业辅助", "生活建议", "其他"],
            multiple=True,
        ),
        select_q("Q54 如果使用心镜方AI，你更希望它以什么形式出现？", ["网页", "小程序", "App", "公众号或企微", "学校平台内嵌", "聊天机器人", "其他"], multiple=True),
        select_q("Q55 你更希望它提供哪些功能？", ["焦虑测评", "聊天倾诉", "情绪日记", "可视化结果", "放松训练", "学习计划", "任务打卡", "人工帮助入口", "其他"], multiple=True),
        likert_q(56, "产品接受度", "我愿意尝试一个能展示焦虑画像和压力来源的 AI 工具。"),
        likert_q(57, "产品接受度", "如果产品操作简单、反馈清晰，我更可能持续使用它。"),
        likert_q(58, "中医情志特色接受度", "我能接受产品中加入中医情志特色的解释或提示。"),
        likert_q(59, "隐私、误判与依赖顾虑", "我会担心这类 AI 心理支持产品存在隐私泄露、误判或过度依赖的问题。"),
        text_q(63, "你最希望心镜方AI帮助你解决什么问题？或者你最不希望它做什么？", "产品期望开放题。可以简短回答；如果暂时没有，可以填写“暂无”。"),
    ]
    return q


def chunks(items, size=10):
    for i in range(0, len(items), size):
        yield items[i : i + size]


def main():
    title = "心镜方AI大学生焦虑体验与产品需求预调研问卷_v1.1"
    existing_base_token = os.environ.get("FEISHU_BASE_TOKEN")
    if existing_base_token:
        base = {"ok": True, "data": {"base": {"base_token": existing_base_token}}, "reused": True}
        base_token = existing_base_token
    else:
        base = run([
            "base",
            "+base-create",
            "--as",
            IDENTITY,
            "--name",
            title,
            "--time-zone",
            "Asia/Shanghai",
            "--format",
            "json",
        ])
        data = base.get("data", {})
        nested_base = data.get("base", {})
        base_token = (
            data.get("app_token")
            or data.get("base_token")
            or data.get("token")
            or nested_base.get("base_token")
            or nested_base.get("app_token")
            or nested_base.get("token")
        )
    if not base_token:
        raise RuntimeError("Cannot find base token in response: " + json.dumps(base, ensure_ascii=False))

    tables = run(["base", "+table-list", "--as", IDENTITY, "--base-token", base_token, "--format", "json"])
    table_items = tables["data"].get("items") or tables["data"].get("tables") or []
    if not table_items:
        raise RuntimeError("Cannot find table in response: " + json.dumps(tables, ensure_ascii=False))
    table_id = table_items[0].get("table_id") or table_items[0].get("id")

    desc = (
        "匿名填写，不收集姓名。结果仅用于课程/项目研究与产品设计分析，不作为医学诊断，"
        "也不能替代专业心理咨询或医疗服务。预计填写时间 8-12 分钟。"
    )
    form = run([
        "base",
        "+form-create",
        "--as",
        IDENTITY,
        "--base-token",
        base_token,
        "--table-id",
        table_id,
        "--name",
        title,
        "--description",
        desc,
        "--format",
        "json",
    ])
    form_id = form["data"].get("form_id") or form["data"].get("id")
    if not form_id:
        raise RuntimeError("Cannot find form_id in response: " + json.dumps(form, ensure_ascii=False))

    created_batches = []
    for batch in chunks(questions(), 10):
        res = run([
            "base",
            "+form-questions-create",
            "--as",
            IDENTITY,
            "--base-token",
            base_token,
            "--table-id",
            table_id,
            "--form-id",
            form_id,
            "--questions",
            json.dumps(batch, ensure_ascii=False),
            "--format",
            "json",
        ])
        created_batches.append(res)

    form_get = run([
        "base",
        "+form-get",
        "--as",
        IDENTITY,
        "--base-token",
        base_token,
        "--table-id",
        table_id,
        "--form-id",
        form_id,
        "--format",
        "json",
    ])

    result = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "title": title,
        "base_token": base_token,
        "table_id": table_id,
        "form_id": form_id,
        "base_create_response": base,
        "form_create_response": form,
        "form_get_response": form_get,
        "question_batches": created_batches,
    }
    out_path = OUT / "20260713_XinJingFangAI_Feishu_Form_Publish_Result_v1.json"
    out_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
