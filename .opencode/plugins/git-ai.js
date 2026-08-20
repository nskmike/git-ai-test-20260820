const EDITS = new Set(["edit", "write", "patch"])

export const GitAi = async ({ $ }) => {
  const checkpoint = (phase) =>
    $`git-ai checkpoint opencode --phase ${phase} --quiet`.nothrow()

  return {
    "tool.execute.before": async (input) => {
      if (EDITS.has(input.tool)) await checkpoint("pre")
    },
    "tool.execute.after": async (input) => {
      if (EDITS.has(input.tool)) await checkpoint("post")
    },
  }
}
