import fs from "node:fs/promises";
import path from "node:path";

const root = process.cwd();
const outputDir = path.join(root, "输出");
const date = new Date().toISOString().slice(0, 10);
const folder = path.join(outputDir, `${date}-每日工作包`);

const dailyPlan = [
  `# ${date} 每日工作包`,
  "",
  "## 今日目标",
  "",
  "- 记录 5-10 个小学家长问题。",
  "- 生成 10 个图文选题。",
  "- 选择 1 个选题生成内容包。",
  "- 完成合规检查。",
  "- 人工发布或存为待发布草稿。",
  "",
  "## 今日 Agent 顺序",
  "",
  "1. 用户洞察 Agent：整理用户问题。",
  "2. 选题 Agent：生成图文选题。",
  "3. 小学教育研究 Agent：补充依据和边界。",
  "4. 图文脚本 Agent：生成 6-8 页图文。",
  "5. 标题封面 Agent：生成标题和封面文案。",
  "6. 视觉结构 Agent：规划图文页面。",
  "7. 教育合规 Agent：检查风险。",
  "8. AI 标识与版权 Agent：检查标识和素材。",
  "9. 发布运营 Agent：整理发布包。",
  "",
  "## 今日禁止事项",
  "",
  "- 不做口播。",
  "- 不做直播。",
  "- 不做真人出镜。",
  "- 不承诺提分。",
  "- 不暴露未成年人隐私。",
  "- 不自动发布。",
  "",
  "## 发布后记录",
  "",
  "- 标题：",
  "- 栏目：",
  "- 发布时间：",
  "- 链接：",
  "- 24 小时数据：",
  "- 评论问题：",
  "- 产品化信号："
].join("\n");

const weeklyReview = [
  `# ${date} 周复盘模板`,
  "",
  "## 本周发布",
  "",
  "- 发布数量：",
  "- 最好的一条：",
  "- 最弱的一条：",
  "",
  "## 数据",
  "",
  "- 总曝光：",
  "- 总点赞：",
  "- 总收藏：",
  "- 总评论：",
  "- 新增关注：",
  "- 私信/领取意向：",
  "",
  "## 判断",
  "",
  "- 下周加码的栏目：",
  "- 下周暂停的栏目：",
  "- 值得做成模板的问题：",
  "- 需要更新的合规风险："
].join("\n");

async function main() {
  await fs.mkdir(folder, { recursive: true });
  await fs.writeFile(path.join(folder, "今日计划.md"), dailyPlan);
  await fs.writeFile(path.join(folder, "周复盘模板.md"), weeklyReview);
  console.log(`已生成每日工作包：${folder}`);
}

main().catch((error) => {
  console.error(error.message);
  process.exit(1);
});
