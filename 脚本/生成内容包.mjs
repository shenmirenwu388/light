import fs from "node:fs/promises";
import path from "node:path";

const root = process.cwd();
const dataPath = path.join(root, "数据", "示例选题.json");
const selectedTopicPath = path.join(root, "输出", "今日选中选题.json");
const outputDir = path.join(root, "输出");

function getArg(flag) {
  const index = process.argv.indexOf(flag);
  if (index === -1) return null;
  return process.argv[index + 1] || null;
}

function slugify(input) {
  return input
    .toLowerCase()
    .replace(/[^\p{Script=Han}\p{Letter}\p{Number}]+/gu, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 50) || "内容包";
}

function buildXhsPack(topic) {
  const title = `孩子${topic["痛点"].replace(/^孩子/, "").replace(/，.*$/, "")}，先试试这个小方法`;
  const cover = `${topic["角度"]}`;
  const pages = [
    `第1页｜问题\n${topic["痛点"]}。很多家长第一反应是催，但催多了通常只会变成亲子拉扯。`,
    `第2页｜换个目标\n今天先不追求“立刻变自律”，只做一件事：把学习过程变得可看见。`,
    `第3页｜核心方法\n${topic["角度"]}。这个动作越小，越容易坚持。`,
    `第4页｜家长怎么说\n把“你怎么又这么慢”换成“我们一起看看卡在哪里”。`,
    `第5页｜孩子怎么做\n让孩子写下：今天最卡的一步、下次提前准备什么、需要家长帮什么。`,
    `第6页｜AI怎么用\nAI可以帮忙整理问题、生成复盘提问，但不能替孩子完成作业。`,
    `第7页｜一周试运行\n连续试 7 天，只观察流程有没有变清楚，不承诺成绩变化。`,
    `第8页｜工具\n可以配合使用：${topic["关联产品"]}。`
  ];

  return {
    title,
    cover,
    pages,
    caption: [
      `${topic["年级"]}家长可以先从一个很小的动作开始：${topic["角度"]}。`,
      "这不是提分承诺，也不是学科培训，而是一套家庭学习流程整理方法。",
      "如果你愿意，我后面可以继续整理一版可打印模板。"
    ].join("\n\n"),
    tags: ["小学学习方法", "家庭教育", "学习习惯", "亲子沟通", "AI学习"],
    aiDisclosure: "说明：本文由 AI 辅助整理框架，发布前已人工审核。"
  };
}

function buildFormatStrategy(topic) {
  return [
    `# 内容形式建议：${topic["角度"]}`,
    "",
    "## 当前主形式",
    "",
    "小红书图文。优先做 6-8 页图文，不做口播、直播、真人出镜。",
    "",
    "## 图文结构",
    "",
    "- 第 1 页：一个具体家长痛点。",
    "- 第 2 页：把错误做法换成更小的目标。",
    "- 第 3-5 页：给出可执行步骤。",
    "- 第 6 页：说明 AI 可以辅助什么，不能代替什么。",
    "- 第 7 页：给出 7 天试运行方法。",
    "- 第 8 页：引导领取或购买模板。",
    "",
    "## 后期可测试的视频",
    "",
    "- 模板填写屏幕录制。",
    "- PPT 翻页 + 字幕。",
    "- 表格使用前后对比。",
    "- 手部操作拍摄，不露脸。",
    "",
    "## 不做",
    "",
    "- 真人口播。",
    "- 直播。",
    "- 强个人形象 IP。",
    "- 依赖口才表现的课程。"
  ].join("\n");
}

function buildComplianceChecklist(topic, pack) {
  return [
    `选题：${topic["角度"]}`,
    "",
    "发布前检查：",
    "- [ ] 没有承诺提分、升学、考试结果。",
    "- [ ] 没有制造家长焦虑或贬低孩子。",
    "- [ ] 没有展示未成年人姓名、学校、成绩单、面部照片或聊天记录。",
    "- [ ] 没有鼓励 AI 代写作业。",
    "- [ ] 如使用 AI 图片/文本辅助，已主动标识。",
    "- [ ] 如使用案例，已匿名化并获得授权。",
    "",
    "建议 AI 标识：",
    pack.aiDisclosure
  ].join("\n");
}

function buildProductIdea(topic) {
  return [
    `# 产品化建议：${topic["关联产品"]}`,
    "",
    `目标用户：${topic["年级"]}${topic["受众"]}`,
    `核心问题：${topic["痛点"]}`,
    `产品角度：${topic["角度"]}`,
    "",
    "免费版：",
    `- 1 页 ${topic["关联产品"]}`,
    "- 1 页使用说明",
    "",
    "付费版：",
    `- 可打印 ${topic["关联产品"]}`,
    "- 7 天试运行计划",
    "- 家长沟通话术卡",
    "- AI 辅助提问卡",
    "- 小红书同款图文说明页",
    "- 手机查看版和打印版",
    "",
    "边界：",
    "- 不承诺提分。",
    "- 不替代学科教学。",
    "- 不收集孩子隐私信息。",
    "- 不做口播课、直播课和真人出镜课程。"
  ].join("\n");
}

function formatPack(topic, pack) {
  return [
    `# 小红书内容包：${pack.title}`,
    "",
    `年级：${topic["年级"]}`,
    `受众：${topic["受众"]}`,
    `痛点：${topic["痛点"]}`,
    `角度：${topic["角度"]}`,
    `关联产品：${topic["关联产品"]}`,
    "",
    "## 标题",
    pack.title,
    "",
    "## 封面文案",
    pack.cover,
    "",
    "## 图文分页",
    ...pack.pages.map((page) => ["", page].join("")),
    "",
    "## 正文",
    pack.caption,
    "",
    "## 标签",
    pack.tags.map((tag) => `#${tag}`).join(" "),
    "",
    "## AI 标识",
    pack.aiDisclosure
  ].join("\n");
}

async function main() {
  const topics = JSON.parse(await fs.readFile(dataPath, "utf8"));
  const requestedTopic = getArg("--topic");
  const selectedByArgument = requestedTopic
    ? topics.find((topic) => topic["角度"].includes(requestedTopic) || topic["痛点"].includes(requestedTopic))
    : null;
  const selectedByFile = await fs.readFile(selectedTopicPath, "utf8")
    .then((content) => JSON.parse(content))
    .catch(() => null);
  const selected = selectedByArgument || selectedByFile || topics[0];

  if (!selected) {
    throw new Error(`No topic matched: ${requestedTopic}`);
  }

  const pack = buildXhsPack(selected);
  const folder = path.join(outputDir, `${new Date().toISOString().slice(0, 10)}-${slugify(selected["角度"])}`);
  await fs.mkdir(folder, { recursive: true });

  await fs.writeFile(path.join(folder, "小红书内容包.md"), formatPack(selected, pack));
  await fs.writeFile(path.join(folder, "合规检查表.md"), buildComplianceChecklist(selected, pack));
  await fs.writeFile(path.join(folder, "产品化建议.md"), buildProductIdea(selected));
  await fs.writeFile(path.join(folder, "内容形式建议.md"), buildFormatStrategy(selected));

  console.log(`已生成内容包：${folder}`);
  if (selectedByFile && !selectedByArgument) {
    console.log(`使用选中选题：${selected["编号"] || "未编号"}｜${selected["标题"] || selected["痛点"]}`);
  }
}

main().catch((error) => {
  console.error(error.message);
  process.exit(1);
});
