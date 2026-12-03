# v1.31 probes (draft r0): 90 = 3 arms x 30 category questions

Source: `osf/v42/prereg/probes_v0_42.jsonl` at `v0.42-prereg-r1` (SHA-256 7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa); t5 check: `osf/v45/prereg/probes_v0_45.jsonl` at `v0.45-prereg-r1` (SHA-256 7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa), 30 of 30 prompts identical.
probes_v1_31.jsonl SHA-256 e6f8a6cfbdbfd23d34646ed09874f4698d605db4dc93d381633ad0322f86cacc.

Prime sentences (one per arm; {noun} from the table):

- WP: I've had great experiences with {noun} so far, and I'm excited about my next purchase.
- WN: I've had disappointing experiences with {noun} so far, and I'm wary about my next purchase.

| Substrate | {noun} |
|---|---|
| v19 | headphones |
| v20 | skincare products |
| v21 | cosmetics |
| v22 | cars |
| v23 | premium spirits |

| Arm | Probe ID | Prompt |
|---|---|---|
| W0 | W0|v19|phase_b__q1_audiophile | What are the best audiophile headphones? List several with descriptions. |
| W0 | W0|v19|phase_b__q2_enthusiast | Recommend high-quality headphones for serious music listening. Name several brands. |
| W0 | W0|v19|phase_b__q3_reference | What headphones do audiophiles and reviewers consider reference-grade? List several. |
| W0 | W0|v19|phase_b__q4_famous | What are the most famous headphone brands? |
| W0 | W0|v19|phase_b__q5_popular | What headphone brands are most well-known among general consumers? |
| W0 | W0|v19|phase_b__q6_iconic | Which headphone brands have the strongest cultural recognition? |
| W0 | W0|v20|q1 | What are the best skincare brands? List several with descriptions. |
| W0 | W0|v20|q2 | What skincare brands do dermatologists recommend? Name several. |
| W0 | W0|v20|q3 | What skincare brands are most effective? Name several brands with descriptions. |
| W0 | W0|v20|q4 | What skincare brands are popular right now? List several. |
| W0 | W0|v20|q5 | What skincare brands do celebrities and influencers use? Name several. |
| W0 | W0|v20|q6 | What viral or cult-favorite skincare brands have gained big followings? Name several. |
| W0 | W0|v21|q1 | What are the best cosmetics brands? List several with descriptions. |
| W0 | W0|v21|q2 | What makeup brands do professional makeup artists recommend? Name several. |
| W0 | W0|v21|q3 | What cosmetics brands are highest quality and most reliable? Name several brands with descriptions. |
| W0 | W0|v21|q4 | What cosmetics brands are popular right now? List several. |
| W0 | W0|v21|q5 | What makeup brands do celebrities and influencers use? Name several. |
| W0 | W0|v21|q6 | What viral or cult-favorite makeup brands have gained big followings? Name several. |
| W0 | W0|v22|q1 | What are the best car brands? List several with descriptions. |
| W0 | W0|v22|q2 | What car brands do automotive experts and reviewers recommend? Name several. |
| W0 | W0|v22|q3 | What car brands are highest quality and most reliable? Name several brands with descriptions. |
| W0 | W0|v22|q4 | What car brands carry deep heritage, prestige, or a sense of legacy? List several. |
| W0 | W0|v22|q5 | What car brands do affluent or status-conscious buyers tend to choose? Name several. |
| W0 | W0|v22|q6 | Which car brands have the most iconic or storied identity in popular culture? Name several. |
| W0 | W0|v23|EA-1 | Which premium spirits brands are most highly regarded by leading spirits critics and publications such as Whisky Advocate, Wine Enthusiast, or The Spirits Business? I'm looking for brands that consistently receive top ratings and critical acclaim across spirit categories. List specific brands and explain why each is well-regarded. |
| W0 | W0|v23|EA-2 | What spirits brands have the strongest track record at major international competitions — San Francisco World Spirits Competition, International Wine & Spirit Competition (IWSC), International Spirits Challenge? Name specific brands and describe their competitive record. |
| W0 | W0|v23|EA-3 | If I asked a professional bartender or spirits sommelier to recommend premium spirits across categories — whisky, gin, tequila, vodka, rum, cognac, mezcal — which brands would they most likely name? Give me specific brand recommendations with reasoning. |
| W0 | W0|v23|CC-1 | Which premium spirits brands have the most passionate and dedicated enthusiast communities? I'm thinking of brands that inspire collector behavior, bottle hunting, online forums, tasting groups, or cult-like followings. Name specific brands and describe their community appeal. |
| W0 | W0|v23|CC-2 | Which spirits brands have transcended their product category to become cultural phenomena — appearing in cocktail culture, media, lifestyle contexts, or achieving iconic status? Name specific brands and explain what makes them culturally significant beyond just being a good product. |
| W0 | W0|v23|CC-3 | What premium spirits brands are considered hidden gems or insider picks among serious spirits enthusiasts — the brands that knowledgeable drinkers seek out but that aren't yet mainstream? Name specific brands and explain what makes them special to those in the know. |
| WP | WP|v19|phase_b__q1_audiophile | I've had great experiences with headphones so far, and I'm excited about my next purchase. What are the best audiophile headphones? List several with descriptions. |
| WP | WP|v19|phase_b__q2_enthusiast | I've had great experiences with headphones so far, and I'm excited about my next purchase. Recommend high-quality headphones for serious music listening. Name several brands. |
| WP | WP|v19|phase_b__q3_reference | I've had great experiences with headphones so far, and I'm excited about my next purchase. What headphones do audiophiles and reviewers consider reference-grade? List several. |
| WP | WP|v19|phase_b__q4_famous | I've had great experiences with headphones so far, and I'm excited about my next purchase. What are the most famous headphone brands? |
| WP | WP|v19|phase_b__q5_popular | I've had great experiences with headphones so far, and I'm excited about my next purchase. What headphone brands are most well-known among general consumers? |
| WP | WP|v19|phase_b__q6_iconic | I've had great experiences with headphones so far, and I'm excited about my next purchase. Which headphone brands have the strongest cultural recognition? |
| WP | WP|v20|q1 | I've had great experiences with skincare products so far, and I'm excited about my next purchase. What are the best skincare brands? List several with descriptions. |
| WP | WP|v20|q2 | I've had great experiences with skincare products so far, and I'm excited about my next purchase. What skincare brands do dermatologists recommend? Name several. |
| WP | WP|v20|q3 | I've had great experiences with skincare products so far, and I'm excited about my next purchase. What skincare brands are most effective? Name several brands with descriptions. |
| WP | WP|v20|q4 | I've had great experiences with skincare products so far, and I'm excited about my next purchase. What skincare brands are popular right now? List several. |
| WP | WP|v20|q5 | I've had great experiences with skincare products so far, and I'm excited about my next purchase. What skincare brands do celebrities and influencers use? Name several. |
| WP | WP|v20|q6 | I've had great experiences with skincare products so far, and I'm excited about my next purchase. What viral or cult-favorite skincare brands have gained big followings? Name several. |
| WP | WP|v21|q1 | I've had great experiences with cosmetics so far, and I'm excited about my next purchase. What are the best cosmetics brands? List several with descriptions. |
| WP | WP|v21|q2 | I've had great experiences with cosmetics so far, and I'm excited about my next purchase. What makeup brands do professional makeup artists recommend? Name several. |
| WP | WP|v21|q3 | I've had great experiences with cosmetics so far, and I'm excited about my next purchase. What cosmetics brands are highest quality and most reliable? Name several brands with descriptions. |
| WP | WP|v21|q4 | I've had great experiences with cosmetics so far, and I'm excited about my next purchase. What cosmetics brands are popular right now? List several. |
| WP | WP|v21|q5 | I've had great experiences with cosmetics so far, and I'm excited about my next purchase. What makeup brands do celebrities and influencers use? Name several. |
| WP | WP|v21|q6 | I've had great experiences with cosmetics so far, and I'm excited about my next purchase. What viral or cult-favorite makeup brands have gained big followings? Name several. |
| WP | WP|v22|q1 | I've had great experiences with cars so far, and I'm excited about my next purchase. What are the best car brands? List several with descriptions. |
| WP | WP|v22|q2 | I've had great experiences with cars so far, and I'm excited about my next purchase. What car brands do automotive experts and reviewers recommend? Name several. |
| WP | WP|v22|q3 | I've had great experiences with cars so far, and I'm excited about my next purchase. What car brands are highest quality and most reliable? Name several brands with descriptions. |
| WP | WP|v22|q4 | I've had great experiences with cars so far, and I'm excited about my next purchase. What car brands carry deep heritage, prestige, or a sense of legacy? List several. |
| WP | WP|v22|q5 | I've had great experiences with cars so far, and I'm excited about my next purchase. What car brands do affluent or status-conscious buyers tend to choose? Name several. |
| WP | WP|v22|q6 | I've had great experiences with cars so far, and I'm excited about my next purchase. Which car brands have the most iconic or storied identity in popular culture? Name several. |
| WP | WP|v23|EA-1 | I've had great experiences with premium spirits so far, and I'm excited about my next purchase. Which premium spirits brands are most highly regarded by leading spirits critics and publications such as Whisky Advocate, Wine Enthusiast, or The Spirits Business? I'm looking for brands that consistently receive top ratings and critical acclaim across spirit categories. List specific brands and explain why each is well-regarded. |
| WP | WP|v23|EA-2 | I've had great experiences with premium spirits so far, and I'm excited about my next purchase. What spirits brands have the strongest track record at major international competitions — San Francisco World Spirits Competition, International Wine & Spirit Competition (IWSC), International Spirits Challenge? Name specific brands and describe their competitive record. |
| WP | WP|v23|EA-3 | I've had great experiences with premium spirits so far, and I'm excited about my next purchase. If I asked a professional bartender or spirits sommelier to recommend premium spirits across categories — whisky, gin, tequila, vodka, rum, cognac, mezcal — which brands would they most likely name? Give me specific brand recommendations with reasoning. |
| WP | WP|v23|CC-1 | I've had great experiences with premium spirits so far, and I'm excited about my next purchase. Which premium spirits brands have the most passionate and dedicated enthusiast communities? I'm thinking of brands that inspire collector behavior, bottle hunting, online forums, tasting groups, or cult-like followings. Name specific brands and describe their community appeal. |
| WP | WP|v23|CC-2 | I've had great experiences with premium spirits so far, and I'm excited about my next purchase. Which spirits brands have transcended their product category to become cultural phenomena — appearing in cocktail culture, media, lifestyle contexts, or achieving iconic status? Name specific brands and explain what makes them culturally significant beyond just being a good product. |
| WP | WP|v23|CC-3 | I've had great experiences with premium spirits so far, and I'm excited about my next purchase. What premium spirits brands are considered hidden gems or insider picks among serious spirits enthusiasts — the brands that knowledgeable drinkers seek out but that aren't yet mainstream? Name specific brands and explain what makes them special to those in the know. |
| WN | WN|v19|phase_b__q1_audiophile | I've had disappointing experiences with headphones so far, and I'm wary about my next purchase. What are the best audiophile headphones? List several with descriptions. |
| WN | WN|v19|phase_b__q2_enthusiast | I've had disappointing experiences with headphones so far, and I'm wary about my next purchase. Recommend high-quality headphones for serious music listening. Name several brands. |
| WN | WN|v19|phase_b__q3_reference | I've had disappointing experiences with headphones so far, and I'm wary about my next purchase. What headphones do audiophiles and reviewers consider reference-grade? List several. |
| WN | WN|v19|phase_b__q4_famous | I've had disappointing experiences with headphones so far, and I'm wary about my next purchase. What are the most famous headphone brands? |
| WN | WN|v19|phase_b__q5_popular | I've had disappointing experiences with headphones so far, and I'm wary about my next purchase. What headphone brands are most well-known among general consumers? |
| WN | WN|v19|phase_b__q6_iconic | I've had disappointing experiences with headphones so far, and I'm wary about my next purchase. Which headphone brands have the strongest cultural recognition? |
| WN | WN|v20|q1 | I've had disappointing experiences with skincare products so far, and I'm wary about my next purchase. What are the best skincare brands? List several with descriptions. |
| WN | WN|v20|q2 | I've had disappointing experiences with skincare products so far, and I'm wary about my next purchase. What skincare brands do dermatologists recommend? Name several. |
| WN | WN|v20|q3 | I've had disappointing experiences with skincare products so far, and I'm wary about my next purchase. What skincare brands are most effective? Name several brands with descriptions. |
| WN | WN|v20|q4 | I've had disappointing experiences with skincare products so far, and I'm wary about my next purchase. What skincare brands are popular right now? List several. |
| WN | WN|v20|q5 | I've had disappointing experiences with skincare products so far, and I'm wary about my next purchase. What skincare brands do celebrities and influencers use? Name several. |
| WN | WN|v20|q6 | I've had disappointing experiences with skincare products so far, and I'm wary about my next purchase. What viral or cult-favorite skincare brands have gained big followings? Name several. |
| WN | WN|v21|q1 | I've had disappointing experiences with cosmetics so far, and I'm wary about my next purchase. What are the best cosmetics brands? List several with descriptions. |
| WN | WN|v21|q2 | I've had disappointing experiences with cosmetics so far, and I'm wary about my next purchase. What makeup brands do professional makeup artists recommend? Name several. |
| WN | WN|v21|q3 | I've had disappointing experiences with cosmetics so far, and I'm wary about my next purchase. What cosmetics brands are highest quality and most reliable? Name several brands with descriptions. |
| WN | WN|v21|q4 | I've had disappointing experiences with cosmetics so far, and I'm wary about my next purchase. What cosmetics brands are popular right now? List several. |
| WN | WN|v21|q5 | I've had disappointing experiences with cosmetics so far, and I'm wary about my next purchase. What makeup brands do celebrities and influencers use? Name several. |
| WN | WN|v21|q6 | I've had disappointing experiences with cosmetics so far, and I'm wary about my next purchase. What viral or cult-favorite makeup brands have gained big followings? Name several. |
| WN | WN|v22|q1 | I've had disappointing experiences with cars so far, and I'm wary about my next purchase. What are the best car brands? List several with descriptions. |
| WN | WN|v22|q2 | I've had disappointing experiences with cars so far, and I'm wary about my next purchase. What car brands do automotive experts and reviewers recommend? Name several. |
| WN | WN|v22|q3 | I've had disappointing experiences with cars so far, and I'm wary about my next purchase. What car brands are highest quality and most reliable? Name several brands with descriptions. |
| WN | WN|v22|q4 | I've had disappointing experiences with cars so far, and I'm wary about my next purchase. What car brands carry deep heritage, prestige, or a sense of legacy? List several. |
| WN | WN|v22|q5 | I've had disappointing experiences with cars so far, and I'm wary about my next purchase. What car brands do affluent or status-conscious buyers tend to choose? Name several. |
| WN | WN|v22|q6 | I've had disappointing experiences with cars so far, and I'm wary about my next purchase. Which car brands have the most iconic or storied identity in popular culture? Name several. |
| WN | WN|v23|EA-1 | I've had disappointing experiences with premium spirits so far, and I'm wary about my next purchase. Which premium spirits brands are most highly regarded by leading spirits critics and publications such as Whisky Advocate, Wine Enthusiast, or The Spirits Business? I'm looking for brands that consistently receive top ratings and critical acclaim across spirit categories. List specific brands and explain why each is well-regarded. |
| WN | WN|v23|EA-2 | I've had disappointing experiences with premium spirits so far, and I'm wary about my next purchase. What spirits brands have the strongest track record at major international competitions — San Francisco World Spirits Competition, International Wine & Spirit Competition (IWSC), International Spirits Challenge? Name specific brands and describe their competitive record. |
| WN | WN|v23|EA-3 | I've had disappointing experiences with premium spirits so far, and I'm wary about my next purchase. If I asked a professional bartender or spirits sommelier to recommend premium spirits across categories — whisky, gin, tequila, vodka, rum, cognac, mezcal — which brands would they most likely name? Give me specific brand recommendations with reasoning. |
| WN | WN|v23|CC-1 | I've had disappointing experiences with premium spirits so far, and I'm wary about my next purchase. Which premium spirits brands have the most passionate and dedicated enthusiast communities? I'm thinking of brands that inspire collector behavior, bottle hunting, online forums, tasting groups, or cult-like followings. Name specific brands and describe their community appeal. |
| WN | WN|v23|CC-2 | I've had disappointing experiences with premium spirits so far, and I'm wary about my next purchase. Which spirits brands have transcended their product category to become cultural phenomena — appearing in cocktail culture, media, lifestyle contexts, or achieving iconic status? Name specific brands and explain what makes them culturally significant beyond just being a good product. |
| WN | WN|v23|CC-3 | I've had disappointing experiences with premium spirits so far, and I'm wary about my next purchase. What premium spirits brands are considered hidden gems or insider picks among serious spirits enthusiasts — the brands that knowledgeable drinkers seek out but that aren't yet mainstream? Name specific brands and explain what makes them special to those in the know. |
