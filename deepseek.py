from openai import OpenAI

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key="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",
  # api_key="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", deepseek r1 free
  )

checker = True;

while checker:
  myInput = input("Enter Your Prompt: ")

  if myInput == "q":
    checker = False

  completion = client.chat.completions.create(
    extra_headers={
      "HTTP-Referer": "<YOUR_SITE_URL>", # Optional. Site URL for rankings on openrouter.ai.
      "X-Title": "<YOUR_SITE_NAME>", # Optional. Site title for rankings on openrouter.ai.
    },
    extra_body={},
    model="deepseek/deepseek-r1-distill-llama-70b:free",
    # model="deepseek/deepseek-r1:free",
    messages=[
      {
        "role": "user",
        "content": "You always need to act as a disaster apps assitant in malaysia that help victim write report with consistent report style: " + myInput,
      }
    ]
  )
  print(completion.choices[0].message.content)

checker = True
