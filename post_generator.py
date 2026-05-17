from llm import llm_model
from few_shot import FewShotPosts

few_shot =  FewShotPosts()

def get_length(length_type:str):
     if length_type == 'Short':
          return "1 to 5 lines"
     
     elif length_type == 'Medium':
          return "6 to 10 lines"
     
     elif length_type == 'long':
          return "11 to 15 lines"
          

def generate_post(topic,length,language):
    length_str = get_length(length)

    prompt = f''' 
              Genrate a Linkedin Post using the below information,No preamble.

              1) Topic : {topic}
              2) Length : {length_str}
              3) Language : {language}

              if language is Hinglish then it means it is mix of "Hindi" and "English".
              The script of the generated post should always be English.
              '''
    
    examples = few_shot.get_filtered_posts(length,language,topic)
    
    if len(examples) >= 0:
         prompt += "4) use writing skill as per the following examples. "
         for i ,post in enumerate(examples):
              post_text = post['text']
              prompt += f"\n\n Example {i+1} \n\n {post_text}"

              if i==1 :
                   break
    
    response = llm_model.invoke(prompt)
    return response.content


if __name__ == "__main__":
     
     post = generate_post("Job seeker","Medium","English")
     print(post)