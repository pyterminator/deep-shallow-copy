import copy

# Bir list yazırıq
my_list = [1, 2, ["A", "B"]]

# Burda copy prosesi getmir, sadəcə assign edir və my_listin dəyərini a-ya referans veririk.
# a üzərində emal prosesi apardıqda my_list üzərindən aparmış kimi oluruq
a = my_list 

# Bu isə shallow copy-dir. Başqa cür yazılışı da var -> shc = copy.copy(my_list)
# Shallow copy-nin bir digər yazılışı -> sch = list(my_list)
shc = my_list[:]

# Shallow copy prosesində immutable dəyərlər yenidən yaranır, mutable dəyərlər isə əvvəlki listdən referans götürülür.
# Bu zaman shc üzərindən my_list-in içərisindəki mutable dəyəri, yəni ["A", "B"] listini dəyişə bilirik.
shc[2].append("C")

# Lakin bu proses my_listə təsir etmir.
shc.append(3)

# Deep copy yaratmaq üçün
dc = copy.deepcopy(my_list)

# Artıq dc üzərindən nə dəyişsək, my_listə təsir etmir. Mutable və İmmutable dəyərlər yenidən yaranır.
dc[2].append("D")
