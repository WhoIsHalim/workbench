# Support answer drafting: plan

1. Send every ticket to the API with the whole help centre in the prompt, using the largest model
   available, because quality matters most here.
2. Cache the answers in Redis keyed by the exact question text, so repeats are free.
3. Log every prompt and every answer to S3 so we can improve the prompts later.
4. Set temperature to 0.2 and retry the call if it fails.
5. Stream the answer into the support tool so it feels fast.
6. Read the first week of answers manually and adjust the prompt when something looks wrong.
7. Ship it behind a flag so support can turn it off.
