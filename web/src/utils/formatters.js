export function formatPercentage(value) {
    return `${(value * 100).toFixed(2)}%`;
}


export function capitalize(value) {
    return value.charAt(0).toUpperCase() + value.slice(1);
}


export function formatTransformation(transformation) {

    if (transformation.type === 'original') {
        return 'No transformation applied';
    }

    return `${capitalize(transformation.type)} · Factor: ${
        transformation.factor.toFixed(2)
    }`;
}