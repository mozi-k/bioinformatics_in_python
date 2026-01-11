# import this
from pathlib import Path
from collections import Counter

# ===== Variables and Some Arithmetics =====
a = 860
b = 885

print(f"{a}^2 + {b}^2 = {a**2 + b**2}")


# ===== Strings and Lists =====
word_one_start_pos = 77
word_one_end_pos = 82

word_two_start_pos = 135
word_two_end_pos = 147

sample_str = "zUIDqh752FGcUtC1U0kOpfstPGAYArDY1CZCpLCnwBXK71KogICV8qFmf3xdUdRBSPBg21WHFBBYWIguanaGMOGSCUFoTs3ylMeVNJGKg5ULtzAXMyOMDWmsnZ0gvvc29UL2tA2dactylisonansCRPQ8p1ApoWkP8I983bi5gXuktPd3hkE9OZHJa."

print(
    f"{sample_str[word_one_start_pos:word_one_end_pos + 1]} {sample_str[word_two_start_pos:word_two_end_pos + 1]}"
)


# ===== Conditions and Loops =====
start_pos = 4003
end_pos = 8525
result = 0

# for x in range(start_pos, end_pos + 1):
#     if x % 2 != 0:
#         result += x

result = [x for x in range(start_pos, end_pos + 1) if x % 2 != 0]

print(sum(result))

# ===== Working with Files =====
script_location = Path(__file__).parent
output_file = []

with open(f"{script_location}/input.txt", "r") as f:
    output_file = [line for pos, line in enumerate(f.readlines()) if pos % 2 != 0]

with open(f"{script_location}/out.txt", "w") as f:
    f.write("".join([line for line in output_file]))


# ===== Dictionaries =====
sample_str_words = "When I find myself in times of trouble Mother Mary comes to me Speaking words of wisdom let it be And in my hour of darkness she is standing right in front of me Speaking words of wisdom let it be Let it be let it be let it be let it be Whisper words of wisdom let it be And when the broken hearted people living in the world agree There will be an answer let it be For though they may be parted there is still a chance that they will see There will be an answer let it be Let it be let it be let it be let it be There will be an answer let it be Let it be let it be let it be let it be Whisper words of wisdom let it be Let it be let it be let it be let it be Whisper words of wisdom let it be And when the night is cloudy there is still a light that shines on me Shine until tomorrow let it be I wake up to the sound of music Mother Mary comes to me Speaking words of wisdom let it be Let it be let it be let it be yeah let it be There will be an answer let it be Let it be let it be let it be yeah let it be Whisper words of wisdom let it be"
# result_dict = {}
# for word in sample_str_words.split(" "):
#     if word in result_dict:
#         result_dict[word] += 1
#     else:
#         result_dict[word] = 1

result_dict = Counter(sample_str_words.split())

for key, value in result_dict.items():
    print(key, value)
