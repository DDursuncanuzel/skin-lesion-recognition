const TRANSFORMATIONS = {
    original: {
        label: 'Original',
        default: 1
    },
    brightness: {
        label: 'Brightness',
        min: 0.6,
        max: 1.4,
        step: 0.01,
        default: 1
    },
    contrast: {
        label: 'Contrast',
        min: 0.6,
        max: 1.4,
        step: 0.01,
        default: 1
    },
    saturation: {
        label: 'Saturation',
        min: 0.6,
        max: 1.4,
        step: 0.01,
        default: 1
    },
    hue: {
        label: 'Hue',
        min: -0.05,
        max: 0.05,
        step: 0.01,
        default: 0
    }
};

export function initializeTransformations() {

    const shiftType = document.getElementById('shift-type');
    const shiftFactor = document.getElementById('shift-factor');
    const factorControl = document.getElementById('factor-control');
    const factorValue = document.getElementById('factor-value');
    const factorMin = document.getElementById('factor-min');
    const factorMax = document.getElementById('factor-max');

   
    function updateFactorValue() {
        factorValue.textContent = Number(shiftFactor.value).toFixed(2);
    }


    function updateControls() {

        const type = shiftType.value;
        const config = TRANSFORMATIONS[type];

        if (type === 'original') {
            factorControl.hidden = true;
            return;
        }

        factorControl.hidden = false;

        shiftFactor.min = config.min;
        shiftFactor.max = config.max;
        shiftFactor.step = config.step;
        shiftFactor.value = config.default;

        factorMin.textContent = config.min.toFixed(2);
        factorMax.textContent = config.max.toFixed(2);

        updateFactorValue();
    }

   
    shiftType.addEventListener('change', updateControls);

   
    shiftFactor.addEventListener('input', updateFactorValue);


    function getTransformation() {

        const type = shiftType.value;

        return {
            type,
            factor: type === 'original'
                ? 1
                : Number(shiftFactor.value)
        };
    }

    
    function reset() {
        shiftType.value = 'original';
        updateControls();
    }

    updateControls();

    return {
        getTransformation,
        reset
    };
}