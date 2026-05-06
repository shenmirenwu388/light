import fs from "node:fs/promises";
import path from "node:path";

const root = process.cwd();
const outputDir = path.join(root, "输出");
const date = new Date().toISOString().slice(0, 10);
const folder = path.join(outputDir, `${date}-选题库`);

const pains = [
  {
    column: "作业效率",
    pain: "孩子写作业拖拉，家长越催越崩溃",
    angle: "用 15 分钟作业复盘替代反复催促",
    product: "作业复盘表"
  },
  {
    column: "阅读表达",
    pain: "孩子读了很多书，但写作文还是没话说",
    angle: "把阅读记录从摘抄改成三句话输出",
    product: "阅读输出卡"
  },
  {
    column: "AI 辅助学习",
    pain: "家长想让孩子用 AI，又怕孩子直接抄答案",
    angle: "把 AI 定位成提问教练，不是作业替身",
    product: "AI 提问提示词卡"
  },
  {
    column: "学习习惯",
    pain: "孩子每天学习很忙，但不知道自己哪里进步了",
    angle: "用一张周复盘表让孩子看见自己的学习过程",
    product: "周复盘表"
  },
  {
    column: "亲子沟通",
    pain: "家长一开口就变成批评，孩子越来越不愿意说",
    angle: "把批评句改成问题句，先问卡在哪里",
    product: "家长沟通话术卡"
  },
  {
    column: "错题整理",
    pain: "孩子错题本写得很满，但下次还是错",
    angle: "错题本不要只抄题，要写下一次怎么避开",
    product: "错题复盘表"
  },
  {
    column: "时间管理",
    pain: "孩子放学后时间很多，但真正有效学习很少",
    angle: "用 3 段式晚间安排减少磨蹭",
    product: "放学后时间表"
  },
  {
    column: "自主学习",
    pain: "孩子总等家长安排，自己不会开始学习",
    angle: "先训练开始动作，而不是一上来要求自律",
    product: "学习启动清单"
  },
  {
    column: "考试复盘",
    pain: "考完试只看分数，孩子不知道下次怎么改",
    angle: "考试复盘先看三类失分，不急着批评",
    product: "考试复盘表"
  },
  {
    column: "家庭学习系统",
    pain: "家里学习工具很多，但没有固定流程",
    angle: "用一个家庭学习看板把计划、作业、阅读、复盘放一起",
    product: "家庭学习看板"
  }
];

function makeTopic(item, index) {
  const title = `${index + 1}. ${item.pain.replace(/，.*$/, "")}，先试试这个方法`;
  return {
    id: `T${String(index + 1).padStart(2, "0")}`,
    column: item.column,
    title,
    pain: item.pain,
    angle: item.angle,
    format: "小红书 6-8 页图文",
    cover: item.angle,
    saveReason: `家长可以直接照着做，并关联 ${item.product}`,
    product: item.product,
    risk: "避免承诺提分，避免把个案写成普遍规律"
  };
}

function toMarkdown(topics) {
  return [
    `# ${date} 图文选题库`,
    "",
    "使用方法：每天先从这 10 个选题中选 1 个，进入 `npm run generate` 的内容包生产。当前脚本是模板型选题，后续接入 OpenAI API 后可改成真实 agent 生成。",
    "",
    "| ID | 栏目 | 标题 | 痛点 | 角度 | 产品关联 | 风险 |",
    "| --- | --- | --- | --- | --- | --- | --- |",
    ...topics.map((topic) => `| ${topic.id} | ${topic.column} | ${topic.title} | ${topic.pain} | ${topic.angle} | ${topic.product} | ${topic.risk} |`),
    "",
    "## 今日建议",
    "",
    "- 新号第一周优先选：作业效率、阅读表达、AI 辅助学习。",
    "- 每篇只解决一个问题，不要把多个痛点揉在一起。",
    "- 先做收藏价值，再考虑涨粉。"
  ].join("\n");
}

function toCsv(topics) {
  const header = "编号,栏目,标题,痛点,角度,形式,封面文案,收藏理由,关联产品,风险提醒";
  const rows = topics.map((topic) =>
    [
      topic.id,
      topic.column,
      topic.title,
      topic.pain,
      topic.angle,
      topic.format,
      topic.cover,
      topic.saveReason,
      topic.product,
      topic.risk
    ].map((value) => `"${String(value).replaceAll('"', '""')}"`).join(",")
  );
  return [header, ...rows].join("\n");
}

async function main() {
  const topics = pains.map(makeTopic);
  await fs.mkdir(folder, { recursive: true });
  await fs.writeFile(path.join(folder, "图文选题库.md"), toMarkdown(topics));
  await fs.writeFile(path.join(folder, "图文选题库.csv"), toCsv(topics));
  console.log(`已生成选题库：${folder}`);
}

main().catch((error) => {
  console.error(error.message);
  process.exit(1);
});
