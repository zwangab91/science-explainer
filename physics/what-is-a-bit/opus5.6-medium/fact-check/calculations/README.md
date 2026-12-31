# What Is a Bit?: check scripts

Python 3. `numbers.py` needs only the standard library; the other two need numpy. Written for this fact-check, without using the film's code.

| File | What it checks | Run | Result |
|---|---|---|---|
| `numbers.py` | Every spoken or written number: the halvings, the count in the square, the Pope question, the table of chances, "hello" and "m" as ones and zeros, the forks, the atoms from the measured density of the universe, random letters, real zip programs on the short sentence, the size of the film, and Shannon's 1951 limits from his own table | `python3 -I numbers.py` | 8.3 billion is 32.95 bits; 989 people need 10 more questions; "No" is 1.7 x 10^-10 bits; 7 x 10^79 atoms, so about 266 forks; Shannon's unsmoothed table gives 0.58 to 1.22 bits |
| `medians.py` | Whether the first two map lines cut humanity in half, with two population sources | `python3 -I medians.py kontur_population_20231101_r6.gpkg ne_10m_populated_places_simple.geojson ne_50m_admin_0_countries.geojson` | 50.0% and 50.0% with Kontur; 49.2% and 50.1% with rough country totals shared over towns |
| `gpt2_letters.py` | The surprise of each letter in "The cat sat on the moon", with GPT-2 written again from its published design | `python3 -I gpt2_letters.py <folder with the GPT-2 files>` | 41.5 bits in all, 1.8 a letter; after "the m", A 56% and O 21% |
| `*.results.txt` | Output of each script | | |

**Downloads, not included:**

- Kontur population, 36 square km hexagons (185 MB, unpack with gunzip): https://geodata-eu-central-1-kontur-public.s3.amazonaws.com/kontur_datasets/kontur_population_20231101_r6.gpkg.gz
- Natural Earth towns and countries: https://github.com/nvkelso/natural-earth-vector/tree/v5.1.2/geojson
- GPT-2, 124M (548 MB) and its vocabulary: https://s3.amazonaws.com/models.huggingface.co/bert/gpt2-pytorch_model.bin and https://s3.amazonaws.com/models.huggingface.co/bert/gpt2-vocab.json

**Notes:** the town source is too coarse to test the small boxes after seven and ten answers, so ignore its last two lines. The 36 square km hexagons also blur the edges of the ten-answer box, which is why it reads 1.04 and not 1.00.
