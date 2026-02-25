document.addEventListener('DOMContentLoaded', () => {
    // Get loggedIn status from the body data attribute.
    var loggedIn = document.body.getAttribute('data-loggedin') === "true";
  
    // Profile image modal functionality
    const profileImageModal = document.getElementById('profileImageModal');
    const cameraIcon = document.querySelector('.camera-icon');
    if (cameraIcon && profileImageModal) {
      cameraIcon.addEventListener('click', () => {
        profileImageModal.classList.remove('hidden');
      });
    }
  
    const closeModalBtn = document.getElementById('closeProfileImageModal');
    if (closeModalBtn && profileImageModal) {
      closeModalBtn.addEventListener('click', () => {
        profileImageModal.classList.add('hidden');
      });
    }
  
    document.querySelectorAll('.select-profile').forEach((img) => {
        img.addEventListener('click', () => {
          const newSrc = img.getAttribute('data-image-src');
          const fileName = newSrc.split('/').pop();
          
          const profileImage = document.getElementById('profileImage');
          if (profileImage) {
            profileImage.src = newSrc;
          }
          profileImageModal.classList.add('hidden');
      
          // Sending AJAX request to update the profile image in the session.
          fetch('/update-profile-image', {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json'
            },
            body: JSON.stringify({ profile_image: fileName })
          })
          .then(response => response.json())
          .then(data => {
            if (data.status !== 'success') {
              console.error('Profile image update failed:', data.message);
            }
          })
          .catch(err => {
            console.error('Error updating profile image:', err);
          });
        });
      });
  
      function filterTable() {
        const searchValue = document.getElementById('diagnosisSearch').value.toLowerCase();
        const selectedDisease = document.getElementById('diseaseFilter').value.toLowerCase();
        const selectedSymptom = document.getElementById('symptomFilter').value.toLowerCase();
        const selectedAnimal = document.getElementById('animalTypeFilter').value.toLowerCase();
        
        const rows = document.querySelectorAll('#diagnosisTable tbody tr');
        rows.forEach(row => {
          const petName = row.cells[0].textContent.toLowerCase();
          const animalType = row.cells[1].textContent.toLowerCase();
          const predictedDisease = row.cells[2].textContent.toLowerCase();
          const symptoms = row.cells[3].textContent.toLowerCase();
          
          const matchesSearch = petName.includes(searchValue) || predictedDisease.includes(searchValue) || symptoms.includes(searchValue);
          const matchesDisease = (selectedDisease === "all diseases") || (predictedDisease === selectedDisease);
          const matchesSymptom = (selectedSymptom === "all symptoms") || (symptoms.includes(selectedSymptom));
          const matchesAnimal = (selectedAnimal === "all animal types") || (animalType === selectedAnimal);
          
          row.style.display = (matchesSearch && matchesDisease && matchesSymptom && matchesAnimal) ? "" : "none";
        });
      }

      const diagnosisSearch = document.getElementById('diagnosisSearch');
      if (diagnosisSearch) {
        diagnosisSearch.addEventListener('keyup', filterTable);
      }
      const diseaseFilter = document.getElementById('diseaseFilter');
      if (diseaseFilter) {
        diseaseFilter.addEventListener('change', filterTable);
      }
      const symptomFilter = document.getElementById('symptomFilter');
      if (symptomFilter) {
        symptomFilter.addEventListener('change', filterTable);
      }
      const animalTypeFilter = document.getElementById('animalTypeFilter');
      if (animalTypeFilter) {
        animalTypeFilter.addEventListener('change', filterTable);
      }
      
      const diseaseFilterSelect = document.getElementById('diseaseFilter');
      if (diseaseFilterSelect) {
        const rows = document.querySelectorAll('#diagnosisTable tbody tr');
        const diseaseSet = new Set();
        rows.forEach(row => {
          const diseaseText = row.cells[2].textContent.trim();
          if (diseaseText) {
            diseaseSet.add(diseaseText.toLowerCase());
          }
        });
        diseaseFilterSelect.innerHTML = '<option>All Diseases</option>';
        diseaseSet.forEach(disease => {
          const option = document.createElement('option');
          option.value = disease;
          option.textContent = disease.charAt(0).toUpperCase() + disease.slice(1);
          diseaseFilterSelect.appendChild(option);
        });
      }
      
      const symptomFilterSelect = document.getElementById('symptomFilter');
      if (symptomFilterSelect) {
        const rows = document.querySelectorAll('#diagnosisTable tbody tr');
        const symptomSet = new Set();
        rows.forEach(row => {
          const cellSymptom = row.cells[3].textContent;
          cellSymptom.split(',').forEach(sym => {
            const trimmed = sym.trim().toLowerCase();
            if (trimmed) {
              symptomSet.add(trimmed);
            }
          });
        });
        symptomFilterSelect.innerHTML = '<option>All Symptoms</option>';
        symptomSet.forEach(sym => {
          const option = document.createElement('option');
          option.value = sym;
          option.textContent = sym.charAt(0).toUpperCase() + sym.slice(1);
          symptomFilterSelect.appendChild(option);
        });
      }
      
      // Dynamically populate the animal type filter dropdown.
      const animalTypeFilterSelect = document.getElementById('animalTypeFilter');
      if (animalTypeFilterSelect) {
        const rows = document.querySelectorAll('#diagnosisTable tbody tr');
        const animalSet = new Set();
        rows.forEach(row => {
          const animalText = row.cells[1].textContent.trim();
          if (animalText) {
            animalSet.add(animalText.toLowerCase());
          }
        });
        animalTypeFilterSelect.innerHTML = '<option>All Animal Types</option>';
        animalSet.forEach(animal => {
          const option = document.createElement('option');
          option.value = animal;
          option.textContent = animal.charAt(0).toUpperCase() + animal.slice(1);
          animalTypeFilterSelect.appendChild(option);
        });
      }
    });    