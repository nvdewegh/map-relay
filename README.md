# Map relay

**[Open the workshop](https://nvdewegh.github.io/map-relay/)** · [Start with the US population map](https://nvdewegh.github.io/map-relay/?map=population)

No GitHub account is required to participate. The two example maps are embedded in `index.html`. Use the source map on the left, write in the centre and add your AI reconstruction on the right.

Describe a source map, reconstruct it with a chosen AI tool and compare both maps alongside the original text. The workshop uses a schematic plan of Dagstuhl castle and a map of US population change. Participants may also choose a local image.

## Open the app

Open index.html in a modern browser for standalone use. To run Streamlit locally, install the packages with `python -m pip install -r requirements.txt`, then run `python -m streamlit run streamlit_app.py`.

To use Streamlit Community Cloud, put the three application files in the same directory in a GitHub repository. Select the repository and branch on https://share.streamlit.io and choose streamlit_app.py as the entry point. Choose the audience in the app settings. The default map is Dagstuhl castle. Add ?map=population to the published URL to start with the US map.

## Run a round

1. Write a description without AI assistance. Choose a tool that can generate or render an image.
2. Copy the prompt. Send it in a new chat without the source map. If automatic copying is unavailable, use View AI prompt and copy manually.
3. Paste or drop the resulting image into the right panel. A screenshot of the map also works.
4. Record what changed. Select Use same text again to compare a second tool with identical wording.
5. Export the JSON to keep both images and the text. A facilitator can combine several JSON files in Export and open the results under Rounds.

Responses remain in the participant's browser. Large images can exceed tab storage, so export before closing or reloading. The app has no AI credentials, external API calls or response database. Participants decide which text they send to their own AI provider. The provider may require a separate account. Do not include sensitive information.
