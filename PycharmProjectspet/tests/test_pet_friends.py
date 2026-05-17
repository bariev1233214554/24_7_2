from api import PetFriends
from settings import valid_email, valid_password
from requests_toolbelt.multipart.encoder import MultipartEncoder
import os

pf = PetFriends()


def test_get_api_key_for_valid_user(email=valid_email, password=valid_password):
    """ Проверяем что запрос api ключа возвращает статус 200 и в тезультате содержится слово key"""
    status, result = pf.get_api_key(email, password)
    assert status == 200
    assert 'key' in result

def test_get_all_pets_with_valid_key(filter=''):
    """ Проверяем что запрос всех питомцев возвращает не пустой список.
        Для этого сначала получаем api ключ и сохраняем в переменную auth_key. Далее используя этого ключ
        запрашиваем список всех питомцев и проверяем что список не пустой.
        Доступное значение параметра filter - 'my_pets' либо '' """
    _, auth_key = pf.get_api_key(valid_email, valid_password)
    status, result = pf.get_list_of_pets(auth_key, filter)
    assert status == 200
    assert len(result['pets']) > 0

def test_add_new_pet_with_valid_data(name='wer', animal_type='cat',age='2', pet_photo='images/pet.jpg'):
    """Проверяем что можно добавить питомца с корректными данными"""
    pet_photo = os.path.join(os.path.dirname(__file__), pet_photo)
    _, auth_key = pf.get_api_key(valid_email, valid_password)
    status, result = pf.add_new_pet(auth_key, name, animal_type, age, pet_photo)
    assert status == 200
    assert result['name'] == name

def test_successful_delete_self_pet():
    """Проверяем возможность удаления питомца"""
    _, auth_key = pf.get_api_key(valid_email, valid_password)
    _, my_pets = pf.get_list_of_pets(auth_key, "my_pets")
    if len(my_pets['pets']) == 0:
        pf.add_new_pet(auth_key, "лис", "animal ", "2", "images/cat1.jpg")
        _, my_pets = pf.get_list_of_pets(auth_key, "my_pets")
    pet_id = my_pets['pets'][0]['id']
    status, _ = pf.delete_pet(auth_key, pet_id)
    _, my_pets = pf.get_list_of_pets(auth_key, "my_pets")
    assert status == 200
    assert pet_id not in my_pets.values()

def test_successful_update_self_pet_info(name='Мурзик', animal_type='Котэ', age=5):
    """Проверяем возможность обновления информации о питомце"""
    _, auth_key = pf.get_api_key(valid_email, valid_password)
    _, my_pets = pf.get_list_of_pets(auth_key, "my_pets")
    if len(my_pets['pets']) > 0:
        status, result = pf.update_pet_info(auth_key, my_pets['pets'][0]['id'], name, animal_type, age)
        assert status == 200
        assert result['name'] == name
    else:
        raise Exception("There is no my pets")
# ------------------ 2 Метода ------------------------------------------
#1
def test_create_new_pet_valid_data(name='лис', animal_type='animal',
                                     age='2'):
    """Проверяем что можно добавить питомца без фото с корректными данными"""
    _, auth_key = pf.get_api_key(valid_email, valid_password)
    status, result = pf.create_new_pet(auth_key, name, animal_type, age)
    assert status == 200
    assert result['name'] == name
#2
def test_add_pet_photo_with_valid_data(pet_photo='images/pet.jpg'):
    """Проверяем что можно добавить фото питомца с корректными данными"""
    pet_photo = os.path.join(os.path.dirname(__file__), pet_photo)
    _, auth_key = pf.get_api_key(valid_email, valid_password)
    _, my_pets = pf.get_list_of_pets(auth_key, "my_pets")
    status, result = pf.add_pet_photo(auth_key, my_pets['pets'][0]['id'], pet_photo)
    assert status == 200
    assert result['pet_photo'] != 0

#------------------10 дополнительных тестов--------------------------------
#1
def test_get_api_key_for_NO_valid_password(email=valid_email, password='1'):

    """Провряем что запрос API ключа для неправильного пароля не возвращает статус 200"""
    status, result = pf.get_api_key(email, password)
    assert status != 200
    print(status)
#2
def test_get_api_key_for_NO_valid_user(email='q', password=valid_password):

    """Провряем что запрос API ключа для неправильного логина не возвращает статус 200"""
    status, result = pf.get_api_key(email, password)
    assert status != 200
    print(status)
#3
def test_add_new_pet_with_no_valid_data_photo(name='wer', animal_type='cat',age='2', pet_photo='images/pet.jpg'):
    """Проверяем что можно добавить питомца с корректными данными"""
    pet_photo = os.path.join(os.path.dirname(__file__), pet_photo)
    _, auth_key = pf.get_api_key(valid_email, valid_password)
    status, result = pf.add_new_pet(auth_key, name, animal_type, age, pet_photo)
    assert status != 200
    assert result['name'] == name
#4
def test_add_new_pet_with_No_valid_type(name='кот', animal_type='',age='2', pet_photo='images/pet.jpg'):
    """Проверяем что нельзя добавить питомца с без типа"""
    pet_photo = os.path.join(os.path.dirname(__file__), pet_photo)
    _, auth_key = pf.get_api_key(valid_email, valid_password)
    status, result = pf.add_new_pet(auth_key, name, animal_type, age, pet_photo)
    assert status != 200
    assert result['name'] == name
#5
def test_add_new_pet_with_No_valid_age(name='котярикус', animal_type='кот',age='', pet_photo='images/pet.jpg'):
    """Проверяем что нельзя добавить питомца с без возраста"""
    pet_photo = os.path.join(os.path.dirname(__file__), pet_photo)
    _, auth_key = pf.get_api_key(valid_email, valid_password)
    status, result = pf.add_new_pet(auth_key, name, animal_type, age, pet_photo)
    assert status != 200
    assert result['name'] == name
#6
def test_add_new_pet_with_age_negative(name='котярикус', animal_type='кот',age='-5', pet_photo='images/pet.jpg'):
    """Проверяем что нельзя добавить питомца с отрицательным возрастом"""
    pet_photo = os.path.join(os.path.dirname(__file__), pet_photo)
    _, auth_key = pf.get_api_key(valid_email, valid_password)
    status, result = pf.add_new_pet(auth_key, name, animal_type, age, pet_photo)
    assert status != 200
    assert result['name'] == name
#7
def test_successful_update_self_pet_info_No_Valid_name(name='', animal_type='Котэ', age=5):
    """Проверяем возможность обновления информации о питомце без указания имени"""
    _, auth_key = pf.get_api_key(valid_email, valid_password)
    _, my_pets = pf.get_list_of_pets(auth_key, "my_pets")
    if len(my_pets['pets']) > 0:
        status, result = pf.update_pet_info(auth_key, my_pets['pets'][0]['id'], name, animal_type, age)
        assert status != 200
        assert result['name'] == name
    else:
        raise Exception("There is no my pets")
#8
def test_successful_update_self_pet_info_No_Valid_name(name='кот', animal_type='', age=5):
    """Проверяем возможность обновления информации о питомце без указания типа"""
    _, auth_key = pf.get_api_key(valid_email, valid_password)
    _, my_pets = pf.get_list_of_pets(auth_key, "my_pets")
    if len(my_pets['pets']) > 0:
        status, result = pf.update_pet_info(auth_key, my_pets['pets'][0]['id'], name, animal_type, age)
        assert status != 200
        assert result['name'] == name
    else:
        raise Exception("There is no my pets")
#9
def test_successful_update_self_pet_info_negative_age(name='кот', animal_type='собака', age=-1):
    """Проверяем возможность обновления информации о питомце с отрицательным возрастом"""
    _, auth_key = pf.get_api_key(valid_email, valid_password)
    _, my_pets = pf.get_list_of_pets(auth_key, "my_pets")
    if len(my_pets['pets']) > 0:
        status, result = pf.update_pet_info(auth_key, my_pets['pets'][0]['id'], name, animal_type, age)
        assert status != 200
        assert result['name'] == name
    else:
        raise Exception("There is no my pets")
#10
def test_successful_update_self_pet_info_No_Valid_age(name='кот', animal_type='собака', age=''):
    """Проверяем возможность обновления информации о питомце без возраста"""
    _, auth_key = pf.get_api_key(valid_email, valid_password)
    _, my_pets = pf.get_list_of_pets(auth_key, "my_pets")
    if len(my_pets['pets']) > 0:
        status, result = pf.update_pet_info(auth_key, my_pets['pets'][0]['id'], name, animal_type, age)
        assert status != 200
        assert result['name'] == name
    else:
        raise Exception("There is no my pets")


