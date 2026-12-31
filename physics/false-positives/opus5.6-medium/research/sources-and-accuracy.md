# False Positives: sources and accuracy

The film (3:50) explains why most positive results from a 99% accurate test for a rare disease can be wrong, and what Bayes' rule does about it.

## The model used in the film
A made-up test and a made-up disease, stated on screen:
- 1 person in 1,000 has the disease.
- The test finds 99 of every 100 sick people (sensitivity 99%) and clears 99 of every 100 healthy people (specificity 99%).

"99% accurate" is not one fixed thing in real life. The film says which two numbers it means before it uses them.

## Numbers worked out (check.py, which also runs a 4 million person random simulation)
| In the film | Exact value |
|---|---|
| 10 sick, 9,990 healthy in 10,000 | exact averages |
| 10 true positives | 9.9 on average |
| 100 false alarms | 99.9 on average |
| "About 9 percent", "one in eleven" | 9.02%, 1 in 11.09 |
| "Your risk went up ninety times" | 90.2 times |
| "One in a hundred thousand" after a negative | 1 in 98,902 |
| 91% after a second positive | 90.75% (10 of 11 people is 90.9%) |
| 990 and 90 when 1 in 10 is sick; 92% | exact averages; 91.67% |
| Every positive is the same step on the line | the odds are multiplied by 99 each time; the line is drawn to scale in log odds |

Any real group of 10,000 would vary around these averages. The film shows the average case and says so.

## Sources
- The 1978 puzzle: W. Casscells, A. Schoenberger, T. B. Graboys, "Interpretation by physicians of clinical laboratory results", New England Journal of Medicine 299, 999 (1978). 60 people asked (20 students, 20 junior doctors and 20 senior doctors at four Harvard teaching hospitals); 11 right; 27 said 95%. The figures were read in the 2014 repeat of the study: A. K. Manrai and colleagues, JAMA Internal Medicine 174, 991 (2014), https://pmc.ncbi.nlm.nih.gov/articles/PMC4955674 (61 people, 14 right, most common answer again 95%). The 1978 question gives a 5% false alarm rate and does not state how many sick people the test finds; the answer of about 2% assumes it finds them all.
- Mammograms: C. D. Lehman and colleagues, "National performance benchmarks for modern screening digital mammography", Radiology 283, 49 (2017), https://pmc.ncbi.nlm.nih.gov/articles/PMC5375631. 1,682,504 US screening mammograms, 2007 to 2013: 11.6% called back, 5.1 cancers found per 1,000, so 4.4% of call backs were cancer. The film rounds to 116, 5 and 111 per 1,000. A call back is a request for more pictures, not a diagnosis, and the film says so and tells viewers to go back (see also the American Cancer Society, https://www.cancer.org/cancer/types/breast-cancer/screening-tests-and-early-detection/mammograms/getting-called-back-after-a-mammogram.html). About 0.8 cancers per 1,000 were missed; the film says that mammograms also miss some cancers.
- Smoke alarms: M. Ahrens, "Smoke Alarms in U.S. Home Fires", National Fire Protection Association (2019), https://www1.maine.gov/dps/fmo/sites/maine.gov.dps.fmo/files/inline-files/nfpa_smoke_alarms_in_u.s._home_fires.pdf. In a 2010 Harris Poll, people whose alarm had sounded in the past year were asked about the last time. 63% said it went off because of normal cooking, smoking or steam, and 5% said it alerted them to a real fire (yes or no to each, so the answers add up to more than 100%). Asked for one main cause, 73% said cooking and none said a fire. The film shows the 63% and the 5%. Alarms can fail in real fires, mostly because batteries are missing or dead, so the film says "if it's working".
- Counting people instead of percentages helps: U. Hoffrage, S. Lindsey, R. Hertwig, G. Gigerenzer, "Communicating statistical information", Science 290, 2261 (2000), https://pubmed.ncbi.nlm.nih.gov/11188724/.

## Simplifications
- The second test is assumed to make mistakes independently of the first. The film says it must be a different kind of test and shows this limit on screen. Repeating the same test can repeat the same mistake.
- In the symptoms scene the test is assumed to work equally well on people with symptoms.
- The ten sick people light up as found. On average 9.9 of them would be, so about one crowd in ten has a missed case.
- The walk out of the crowd is shortened: ten walkers stand for 110. In the symptoms scene the ten sick people whom the test misses go dark.
- Lanterns seen from far away are drawn larger than life so that each one can be counted.
- The home test, the kitchen, the square and the people are computer pictures. Nobody shown is a real person.

## After the independent fact-check (31 December 2026)
Every number was confirmed. Added: the captions "A call back means more pictures, not a diagnosis. Go back for them.", "Mammograms also miss some cancers" and "A positive is a reason to check again, not to ignore it.", and "If it's working" in the smoke alarm line.
