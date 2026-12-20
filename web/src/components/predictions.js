import {
    formatPercentage,
    formatTransformation
} from '../utils/formatters.js';

// HAM10000 class names
const CLASS_NAMES = {
    akiec: 'Actinic keratoses',
    bcc: 'Basal cell carcinoma',
    bkl: 'Benign keratosis-like lesions',
    df: 'Dermatofibroma',
    mel: 'Melanoma',
    nv: 'Melanocytic nevi',
    vasc: 'Vascular lesions'
};

// Create a DOM element
function createElement(tag, className, text) {

    const element = document.createElement(tag);

    if (className) {
        element.className = className;
    }

    if (text !== undefined) {
        element.textContent = text;
    }

    return element;
}

// Create an individual prediction block
function createPredictionBlock(title, prediction) {

    const block = createElement('div', 'prediction-block');

    const label = createElement(
        'p',
        'prediction-label',
        title
    );

    const predictedClass = createElement(
        'p',
        'prediction-class',
        prediction.class_name
    );

    const confidence = createElement(
        'p',
        'confidence-value',
        `Confidence: ${formatPercentage(prediction.confidence)}`
    );

    block.append(label, predictedClass, confidence);

    return block;
}


function createPredictionStatus(original, transformed) {

    const changed = original.prediction !== transformed.prediction;

    return createElement(
        'div',
        `prediction-status ${changed ? 'changed' : 'stable'}`,
        changed ? 'Prediction changed' : 'Prediction unchanged'
    );
}

function createProbabilitySection(title, probabilities) {

    const section = createElement('div', 'probability-section');

    section.appendChild(
        createElement('h4', null, title)
    );

    for (const [classCode, className] of Object.entries(CLASS_NAMES)) {

        const probability = probabilities[classCode] ?? 0;

        const row = createElement('div', 'probability-row');
        const label = createElement('div', 'probability-label');

        const name = createElement('span', null, className);

        const value = createElement(
            'span',
            null,
            formatPercentage(probability)
        );

        label.append(name, value);

        const track = createElement('div', 'probability-track');
        const fill = createElement('div', 'probability-fill');

        fill.style.width = `${Math.max(0, Math.min(1, probability)) * 100}%`;

        track.appendChild(fill);

        row.append(label, track);
        section.appendChild(row);
    }

    return section;
}

function renderModel(container, original, transformed, transformation) {

    container.replaceChildren();

    container.appendChild(
        createPredictionBlock('Original Prediction', original)
    );

    container.appendChild(
        createPredictionBlock('Transformed Prediction', transformed)
    );

    if (transformation.type !== 'original') {
        container.appendChild(
            createPredictionStatus(original, transformed)
        );
    }

    container.appendChild(
        createProbabilitySection(
            'Original Class Probabilities',
            original.probabilities
        )
    );

    container.appendChild(
        createProbabilitySection(
            'Transformed Class Probabilities',
            transformed.probabilities
        )
    );
}

// Initialize prediction results component
export function initializePredictions() {
const resultsPanel = document.getElementById('results-panel');
    const originalImage = document.getElementById('original-image');
    const transformedImage = document.getElementById('transformed-image');

    const originalPlaceholder = document.getElementById('original-placeholder');
    const transformedPlaceholder = document.getElementById('transformed-placeholder');

    const transformationCaption = document.getElementById('transformation-caption');

    const modelAResults = document.getElementById('model-a-results');
    const modelBResults = document.getElementById('model-b-results');

    // Render API response
    function render(data) {

        originalImage.src = data.original_image;
        transformedImage.src = data.transformed_image;

        originalImage.hidden = false;
        transformedImage.hidden = false;

        originalPlaceholder.hidden = true;
        transformedPlaceholder.hidden = true;

        transformationCaption.textContent =
            formatTransformation(data.transformation);

        renderModel(
            modelAResults,
            data.original.model_a,
            data.transformed.model_a,
            data.transformation
        );

        renderModel(
            modelBResults,
            data.original.model_b,
            data.transformed.model_b,
            data.transformation
        );



resultsPanel.hidden = false;
resultsPanel.scrollIntoView({
    behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches
        ? 'instant'
        : 'smooth',
    block: 'start'
});
    }

    // Clear prediction results
    function reset() {

resultsPanel.hidden = true;
        originalImage.removeAttribute('src');
        transformedImage.removeAttribute('src');

        originalImage.hidden = true;
        transformedImage.hidden = true;

        originalPlaceholder.hidden = false;
        transformedPlaceholder.hidden = false;

        transformationCaption.textContent = 'No transformation applied';

        modelAResults.replaceChildren(
            createElement('p', 'empty-state', 'Waiting for prediction...')
        );

        modelBResults.replaceChildren(
            createElement('p', 'empty-state', 'Waiting for prediction...')
        );
    }

    return {
        render,
        reset
    };
}