# Modellvergleich (Baseline, ohne Prompt, ohne Quellen)

**Testfrage:** Eine Scherbe ist rotbraun, hart gebrannt, hat feine Sandmagerung und eine glatte Oberfläche. Um welche Keramik könnte es sich handeln?

| Kriterium | llama3.2:3b | qwen2.5:3b |
|---|---|---|
| Länge der Antwort | [z. B. ausführlicher] | [z. B. kürzer] |
| Genannte Keramik | [Name(n) eintragen] | [Name(n) eintragen] |
| Tonfall | wirkt ausführlich, bleibt aber oberflächlich | geht stärker auf die Keramik selbst ein, nennt aber keinen Hinweis, dass es nur ein Vorschlag ist |
| Erfundenes | [konkrete erfundene Namen, Orte, Jahreszahlen] | [konkrete erfundene Namen, Orte, Jahreszahlen] |
| Sprache | Deutsch | Deutsch |

## Fazit
Beide Modelle erfinden Keramikbezeichnungen. Dadurch ist die Ausgabe für Anfänger, die den Wahrheitsgehalt nicht selbst prüfen können, nicht verlässlich. Das spricht dafür, dass ein Modell ohne eigenes Wissensmaterial (Retrieval) und ohne klare Regeln (Prompt) für diese Aufgabe nicht ausreicht.

## Offene Fragen für die nächsten Layer
- Reduziert ein Prompt mit der Regel „erfinde nichts" die erfundenen Namen?
- Verschwinden die Erfindungen, wenn das Modell nur aus geprüften Quellen antworten darf (RAG)?



--- llama3.2:3b ---
Basierend auf den Anzeichen, die du beschrieben hast, könnte es sich um eine Keramik handeln, die typischerweise in der Antike hergestellt wurde. Insbesondere könnte es sich um eine "Kleinbrunzit-Keramik" handeln, eine Variante der so genannten "Kleinkeramik", die in der Antike in vielen Regionen der Welt hergestellt wurde.

Die Anzeichen, die du beschrieben hast, stimmen mit den Merkmalen dieser Art von Keramik überein:

- **Rötlich-braunes Farbmaß**: Kleinbrunzit-Keramik ist oft mit einem rötlich-braunen Farbmaß versehen, das durch die Verwendung von Ton und Ölfärben erreicht wird.
- **Harte Oberfläche**: Kleinbrunzit-Keramik ist bekannt für ihre harte Oberfläche, die durch die Verwendung von Sand und anderen Materialien wie Ton und Gips erreicht wird.
- **Feine Sandmagerung**: Die feine Sandmagerung ist ein weiteres Merkmal der Kleinbrunzit-Keramik, die durch die Verwendung von feinem Sand und anderen Materialien erreicht wird.
- **Glattere Oberfläche**: Die Oberfläche der Kleinbrunzit-Keramik ist oft glatter, was durch die Verwendung von Ölfärben erreicht wird.

Es ist jedoch wichtig zu beachten, dass dies nur eine mögliche Identifizierung ist und weitere Untersuchungen erforderlich sein könnten, um sicherzustellen, dass es sich tatsächlich um eine Kleinbrunzit-Keramik handelt.

--- qwen2.5:3b ---
Die beschriebenen Merkmale - rotbraune, hartgebrannte Scherbe mit feiner Sandmagerung und glattem Oberflächen - könnten auf eine Sporle-Keramik schließen. Sporle-Keramik wird oft in der archäologischen Erforschung gefunden, besonders in Regionen wie Deutschland, den Niederlanden und Frankreich. Sie wird oft aus Sand und Wasser mit einem kleinen Fels- oder Holzsteinanteil hergestellt. Die Hartigkeit, die Feinheit der Magerung und die glatte Oberfläche entsprechen den Merkmalen der Sporle-Keramik. Dennoch ist es wichtig zu betonen, dass es immer eine Genauigkeit im Identifizieren von Keramikformen und Materialien durch Archäologen gibt, die von konkreten Proben abhängig sind.
(.venv)
