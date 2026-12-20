import './styles/main.scss';

import { checkHealth, predictImage } from './services/api.js';

import { initializeImageUpload } from './components/image-upload.js';
import { initializeTransformations } from './components/transformations.js';
import { initializePredictions } from './components/predictions.js';

// API status elements
const apiStatus = document.getElementById('api-status');
const apiStatusText = document.getElementById('api-status-text');

// Application controls
const compareButton = document.getElementById('compare-button');
const resetButton = document.getElementById('reset-button');
const feedbackMessage = document.getElementById('feedback-message');

const shiftType = document.getElementById('shift-type');
const shiftFactor = document.getElementById('shift-factor');
const uploadArea = document.getElementById('upload-area');
const imageInput = document.getElementById('image-input');
const browseButton = document.getElementById('browse-button');

// Application state
let isLoading = false;
let requestVersion = 0;

// Verify backend availability
async function initializeAPI() {

    apiStatus.classList.remove('online', 'offline');
    apiStatusText.textContent = 'Connecting...';

    try {

        const health = await checkHealth();

        const modelsReady =
            health.models_loaded?.includes('model_a') &&
            health.models_loaded?.includes('model_b');

        if (health.status !== 'ok' || !modelsReady) {
            throw new Error('Models are not available.');
        }

        apiStatus.classList.add('online');
        apiStatusText.textContent = 'API Online';

    } catch (error) {

        apiStatus.classList.add('offline');
        apiStatusText.textContent = 'API Offline';

        console.error('API connection failed:', error);
    }
}

// Display application feedback
function showFeedback(message, type) {

    feedbackMessage.textContent = message;
    feedbackMessage.className = `feedback-message ${type}`;
    feedbackMessage.hidden = false;
}

// Clear application feedback
function clearFeedback() {

    feedbackMessage.textContent = '';
    feedbackMessage.className = 'feedback-message';
    feedbackMessage.hidden = true;
}

// Invalidate results when transformation settings change
function handleTransformationChange() {

    predictions.reset();
    clearFeedback();
}

shiftType.addEventListener(
    'change',
    handleTransformationChange
);

shiftFactor.addEventListener(
    'input',
    handleTransformationChange
);

function updateCompareButton() {

  compareButton.classList.toggle('loading', isLoading);

    compareButton.disabled =
        isLoading || !imageUpload.getSelectedFile();

    compareButton.textContent = isLoading
        ? 'Comparing...'
        : 'Compare Models';

    shiftType.disabled = isLoading;
    shiftFactor.disabled = isLoading;

    imageInput.disabled = isLoading;
    browseButton.disabled = isLoading;

    uploadArea.classList.toggle('disabled', isLoading);
}

// Initialize components
const predictions = initializePredictions();
const transformations = initializeTransformations();

const imageUpload = initializeImageUpload({

    onImageSelected() {

        // Invalidate previous results
        requestVersion++;

        predictions.reset();
        clearFeedback();
        updateCompareButton();
    },

    onError(message) {
        showFeedback(message, 'error');
    }

});

// Execute model comparison
compareButton.addEventListener('click', async () => {

    const file = imageUpload.getSelectedFile();

    if (!file || isLoading) return;

    const transformation = transformations.getTransformation();

    const currentRequest = ++requestVersion;

    isLoading = true;

    predictions.reset();
    updateCompareButton();

    showFeedback('Running model inference...', 'loading');

    try {

        const response = await predictImage(
            file,
            transformation.type,
            transformation.factor
        );

        // Ignore outdated responses
        if (currentRequest !== requestVersion) return;

        predictions.render(response);

        showFeedback(
            'Model comparison completed successfully.',
            'success'
        );

    } catch (error) {

        if (currentRequest !== requestVersion) return;

        showFeedback(error.message, 'error');

        console.error('Prediction failed:', error);

    } finally {

        isLoading = false;

        updateCompareButton();
    }

});

// Reset application state
resetButton.addEventListener('click', () => {

    requestVersion++;

    imageUpload.reset();
    transformations.reset();
    predictions.reset();

    clearFeedback();
    updateCompareButton();
});

// Initialize application
initializeAPI();