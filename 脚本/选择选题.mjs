import fs from "node:fs/promises";
import path from "node:path";

const root = process.cwd();
const outputDir = path.join(root, "输出");
const date = new Date().toISOString().slice(0, 10);
const topicFolder = path.join(outputDir, `${date}-选题库`);
const topicJsonPath = path.join(topicFolder, "图文选题库.json");
const selectedPath = path.join(outputDir, "今日选中选题.json");

function normalizeId(value) {
  return String(value || "").trim().toUpperCase();
}

async function main() {
  const requestedId = normalizeId(process.argv[2]);
  if (!requestedId) {
    throw new Error("请指定选题编号，例如：npm run select T03");
  }

  const topics = JSON.parse(await fs.readFile(topicJsonPath, "utf8"));
  const selected = topics.find((topic) => normalizeId(topic["编号"]) === requestedId);

  if (!selected) {
    throw new Error(`没有找到选题 ${requestedId}。请先运行 npm run topics，并从 输出/${date}-选题库/图文选题库.md 里选择编号。`);
  }

  await fs.writeFile(selectedPath, JSON.stringify(selected, null, 2));
  console.log(`已选择选题：${selected["编号"]}｜${selected["标题"]}`);
  console.log(`选择文件：${selectedPath}`);
}

main().catch((error) => {
  console.error(error.message);
  process.exit(1);
});
