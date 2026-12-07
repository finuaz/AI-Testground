// Load the optional SDK without requiring TypeScript to resolve its declarations.
const { EvaluationDataset, LLMTestCase, evaluate } = require("deepeval");
type Golden = any;

async function runEvaluation() {
  // Pull from Confident AI
  const dataset = new EvaluationDataset();
  await dataset.pull({ alias: "YOUR-DATASET-ALIAS" });

  // Create test cases
  for (const golden of dataset.goldens as Golden[]) {
    const testCase = new LLMTestCase({
      input: golden.input,
      actualOutput: await llmApp(golden.input), // Replace with your AI app
    });
    dataset.addTestCase(testCase);
  }

  // Run an evaluation
  await evaluate({
    llmTestCases: dataset.testCases as InstanceType<typeof LLMTestCase>[],
    metricCollection: "YOUR-METRIC-COLLECTION-NAME",
  });
}

runEvaluation().catch(console.error);

function llmApp(input: any) {
  throw new Error("Function not implemented.");
}
