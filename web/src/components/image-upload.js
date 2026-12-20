const MAX_FILE_SIZE = 5 * 1024 * 1024;

const ALLOWED_TYPES = [
    'image/jpeg',
    'image/png',
    'image/webp'
];

export function initializeImageUpload({ onImageSelected, onError }) {

    const imageInput = document.getElementById('image-input');
    const uploadArea = document.getElementById('upload-area');
    const browseButton = document.getElementById('browse-button');
    const uploadPlaceholder = document.getElementById('upload-placeholder');
    const uploadPreview = document.getElementById('upload-preview');
    const fileInfo = document.getElementById('file-info');

    let selectedFile = null;
    let previewUrl = null;

   
    function validateFile(file) {
        if (!ALLOWED_TYPES.includes(file.type)) {
            throw new Error(
                'Invalid file format. Please select a JPG, PNG or WEBP image.'
            );
        }

        if (file.size === 0) {
            throw new Error('The selected file is empty.');
        }

        if (file.size > MAX_FILE_SIZE) {
            throw new Error('Image size must not exceed 5 MB.');
        }
    }


    function releasePreview() {
        if (previewUrl) {
            URL.revokeObjectURL(previewUrl);
            previewUrl = null;
        }
    }

    // Process and preview the selected image
    function handleFile(file) {
        if (!file || imageInput.disabled) return;

        try {
            validateFile(file);

            releasePreview();

            selectedFile = file;
            previewUrl = URL.createObjectURL(file);

            uploadPreview.src = previewUrl;
            uploadPreview.hidden = false;
            uploadPlaceholder.hidden = true;

            const sizeInMB = (file.size / (1024 * 1024)).toFixed(2);

            fileInfo.textContent = `${file.name} · ${sizeInMB} MB`;

            onImageSelected(selectedFile);

        } catch (error) {
            onError(error.message);
        }
    }


    browseButton.addEventListener('click', () => {
        imageInput.click();
    });

    
    uploadPreview.addEventListener('click', () => {
        imageInput.click();
    });


    imageInput.addEventListener('change', () => {
        handleFile(imageInput.files[0]);

       
        imageInput.value = '';
    });

    // Handle drag and drop
  uploadArea.addEventListener('dragover', (event) => {

    event.preventDefault();

    if (imageInput.disabled) return;

    uploadArea.classList.add('drag-over');
});

    uploadArea.addEventListener('dragleave', () => {
        uploadArea.classList.remove('drag-over');
    });

    uploadArea.addEventListener('drop', (event) => {
        event.preventDefault();
        uploadArea.classList.remove('drag-over');

        handleFile(event.dataTransfer.files[0]);
    });


    function reset() {
        releasePreview();

        selectedFile = null;

        imageInput.value = '';
        uploadPreview.removeAttribute('src');

        uploadPreview.hidden = true;
        uploadPlaceholder.hidden = false;

        fileInfo.textContent = 'JPG, PNG or WEBP · Maximum 5 MB';
    }

    return {
        getSelectedFile: () => selectedFile,
        reset
    };
}