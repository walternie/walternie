import { defineEval } from "@grok/agent-sdk/evals";

export default defineEval({
  tags: ["smoke"],
  description: "A request for 14-2-902 dimensions calls the read-only export tool.",
  async test(t) {
    await t.send("导出公寓 14-2-902 各房间的三维尺寸，单位用米。");
    t.succeeded();
    t.calledTool("get_apartment_dimensions");
  },
});
