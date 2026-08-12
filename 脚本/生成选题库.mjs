import fs from "node:fs/promises";
import path from "node:path";

const root = process.cwd();
const outputDir = path.join(root, "输出");
const poolPath = path.join(root, "数据", "选题池.json");
const date = new Date().toISOString().slice(0, 10);
const folder = path.join(outputDir, `${date}-选题库`);

function dayIndex(dateString) {
  return [...dateString].reduce((sum, char) => sum + char.charCodeAt(0), 0);
}

function rotate(items, offset) {
  return items.map((_, index) => items[(index + offset) % items.length]);
}

function makeTopic(item, index) {
  const title = `${index + 1}. ${item["痛点"].replace(/，.*$/, "")}，先试试这个方法`;
  return {
    "编号": `T${String(index + 1).padStart(2, "0")}`,
    "栏目": item["栏目"],
    "标题": title,
    "痛点": item["痛点"],
    "角度": item["角度"],
    "形式": "小红书 6-8 页图文",
    "封面文案": item["角度"],
    "收藏理由": `家长可以直接照着做，并关联 ${item["关联产品"]}`,
    "关联产品": item["关联产品"],
    "风险提醒": "避免承诺提分，避免把个案写成普遍规律",
    "年级": "小学3-6年级",
    "受众": "家长"
  };
}

function toMarkdown(topics) {
  return [
    `# ${date} 图文选题库`,
    "",
    "使用方法：先从这 10 个选题中选 1 个，然后运行 `npm run select T03`。之后再运行 `npm run generate`，内容包会按你选中的题目生成。",
    "",
    "| 编号 | 栏目 | 标题 | 痛点 | 角度 | 关联产品 | 风险 |",
    "| --- | --- | --- | --- | --- | --- | --- |",
    ...topics.map((topic) => `| ${topic["编号"]} | ${topic["栏目"]} | ${topic["标题"]} | ${topic["痛点"]} | ${topic["角度"]} | ${topic["关联产品"]} | ${topic["风险提醒"]} |`),
    "",
    "## 今日建议",
    "",
    "- 新号第一周优先选：作业效率、阅读表达、AI 辅助学习。",
    "- 每篇只解决一个问题，不要把多个痛点揉在一起。",
    "- 如果昨天做了作业拖拉，今天优先做同栏目第二篇，形成小系列。",
    "- 先做收藏价值，再考虑涨粉。"
  ].join("\n");
}

function toCsv(topics) {
  const header = "编号,栏目,标题,痛点,角度,形式,封面文案,收藏理由,关联产品,风险提醒,年级,受众";
  const rows = topics.map((topic) =>
    [
      topic["编号"],
      topic["栏目"],
      topic["标题"],
      topic["痛点"],
      topic["角度"],
      topic["形式"],
      topic["封面文案"],
      topic["收藏理由"],
      topic["关联产品"],
      topic["风险提醒"],
      topic["年级"],
      topic["受众"]
    ].map((value) => `"${String(value).replaceAll('"', '""')}"`).join(",")
  );
  return [header, ...rows].join("\n");
}

async function main() {
  const pool = JSON.parse(await fs.readFile(poolPath, "utf8"));
  const rotated = rotate(pool, dayIndex(date) % pool.length);
  const topics = rotated.slice(0, 10).map(makeTopic);

  await fs.mkdir(folder, { recursive: true });
  await fs.writeFile(path.join(folder, "图文选题库.md"), toMarkdown(topics));
  await fs.writeFile(path.join(folder, "图文选题库.csv"), toCsv(topics));
  await fs.writeFile(path.join(folder, "图文选题库.json"), JSON.stringify(topics, null, 2));

  console.log(`已生成选题库：${folder}`);
  console.log("下一步：从 图文选题库.md 里选择编号，然后运行 npm run select T03");
}

main().catch((error) => {
  console.error(error.message);
  process.exit(1);
});
