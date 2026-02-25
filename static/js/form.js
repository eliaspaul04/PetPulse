document.addEventListener("DOMContentLoaded", () => {
  const animalSelect = document.querySelector("select[name='Animal_Type']");
  const breedSelect = document.querySelector("select[name='Breed']");

  const breedOptions = {
    "Dog": ["Akita", "Beagle", "Border Collie", "Boxer", "Bulldog", "Chihuahua", "Cocker Spaniel", "Corgi", "Dachshund", "Dalmatian", "Doberman Pinscher", "German Shepherd", "Golden Retriever", "Husky", "Labrador", "Labrador Retriever", "Pit Bull", "Poodle", "Rottweiler", "Shih Tzu", "Siberian Husky", "Yorkshire Terrier"],
    "Cat": ["Abyssinian", "American Curl", "Bengal", "Bombay", "British Shorthair", "Burmese", "Devon Rex", "Maine Coon", "Manx", "Persian", "Ragdoll", "Russian Blue", "Scottish Fold", "Siamese", "Siberian", "Sphynx"],
    "Cow": ["Aberdeen Angus", "Angus", "Ayrshire", "Belted Galloway", "Brahman", "Brown Swiss", "Charolais", "Dexter", "Guernsey", "Hereford", "Holstein", "Jersey", "Limousin", "Red Angus", "Red Poll", "Shorthorn", "Simmental"],
    "Goat": ["Alpine", "Angora", "Boer", "Kiko", "LaMancha", "Nigerian Dwarf", "Nubian", "Saanen", "Toggenburg"],
    "Horse": ["American Quarter", "Andalusian", "Appaloosa", "Arabian", "Belgian", "Clydesdale", "Morgan", "Mustang", "Paint", "Percheron", "Pinto", "Quarter Horse", "Shetland Pony", "Shire", "Standardbred", "Tennessee Walker", "Tennessee Walking Horse", "Thoroughbred", "Welsh Pony"],
    "Pig": ["Berkshire", "Chester White", "Duroc", "Hampshire", "Landrace", "Large White", "Pietrain", "Poland China", "Tamworth", "Wessex Saddleback", "Yorkshire"],
    "Rabbit": ["Dutch", "English Angora", "English Lop", "English Spot", "Flemish Giant", "Himalayan", "Holland Lop", "Mini Lop", "Mini Rex"],
    "Sheep": ["Blackface", "Border Leicester", "Cheviot", "Corriedale", "Dorper", "Dorset", "Finnsheep", "Hampshire", "Karakul", "Leicester Longwool", "Lincoln", "Merino", "Rambouillet", "Romney", "Southdown", "Suffolk", "Texel", "Tunis"]
  };

  function updateBreedOptions() {
    const selectedAnimal = animalSelect.value;
    const options = breedOptions[selectedAnimal] || [];
    breedSelect.innerHTML = options.map(breed => `<option value="${breed}">${breed}</option>`).join('');
  }

  animalSelect.addEventListener("change", updateBreedOptions);
  updateBreedOptions(); // populate on load
});
