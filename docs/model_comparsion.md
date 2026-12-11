# Model Comparison (Baseline, no prompt, no sources)

**Test Question:** A shard is reddish-brown, hard-fired, has a fine sandy texture, and a smooth surface. What type of ceramic could this be?

| Criterion | llama3.2:3b | qwen2.5:3b |
|---|---|---|
| Length of response | [e.g., more detailed] | [e.g., shorter] |
| Ceramic mentioned | [Enter name(s)] | [Enter name(s)] |
| Tone | Seems detailed but remains superficial | Delves deeper into the ceramic itself but gives no indication that it is only a suggestion |
| Fictional elements | [specific fictional names, places, dates] | [specific fictional names, places, dates] |
| Language | German | German |

## Conclusion
Both models invent names for ceramics. As a result, the output is not reliable for beginners who cannot verify the accuracy of the information themselves. This suggests that a model without its own knowledge base (retrieval) and without clear rules (prompt) is insufficient for this task.

## Open Questions for the Next Layers
- Does a prompt with the rule “don’t invent anything” reduce the number of invented names?
- Do the inventions disappear if the model is only allowed to respond from verified sources (RAG)?


--- llama3.2:3b ---
Based on the characteristics you described, this could be a type of pottery typically produced in antiquity. Specifically, it could be “Kleinbrunzit pottery,” a variant of the so-called “small pottery” that was produced in many regions of the world in antiquity.

The characteristics you described match those of this type of pottery:

- **Reddish-brown color**: Kleinbrunzit pottery often has a reddish-brown color achieved through the use of clay and oil-based pigments.
- **Hard surface**: Kleinbrunzit pottery is known for its hard surface, which is achieved through the use of sand and other materials such as clay and plaster.
- **Fine sand tempering**: Fine sand tempering is another characteristic of Kleinbrunzit pottery, achieved through the use of fine sand and other materials.
- **Smoother surface**: The surface of Kleinbrunzit pottery is often smoother, which is achieved through the use of oil glazes.

However, it is important to note that this is only a possible identification, and further examination may be necessary to confirm that it is indeed Kleinbrunzit pottery.


--- qwen2.5:3b ---
The characteristics described—reddish-brown, hard-fired shards with a fine sand temper and a smooth surface—could indicate Sporle pottery. Sporle pottery is often found in archaeological excavations, particularly in regions such as Germany, the Netherlands, and France. It is often made from sand and water with a small amount of rock or wood chips. The hardness, the fineness of the temper, and the smooth surface correspond to the characteristics of Sporle pottery. Nevertheless, it is important to emphasize that archaeologists must always rely on specific samples to accurately identify pottery forms and materials.
(.venv)

 ls src/01_baseline_llm src/02_prompt_engineering src/03_RAG src/evaluation
src/01_baseline_llm:
README.md  baseline.py

src/02_prompt_engineering:
prompt_log.md  prompts/  run_prompts.py

src/03_RAG:
README.md  ingest.py  query.py

src/evaluation:
README.md  evaluate.py  questions.md
(.venv)
