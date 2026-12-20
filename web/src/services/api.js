const API_BASE_URL = import.meta.env.VITE_API_BASE_URL?.replace(/\/+$/, '');

async function request(endpoint, options = {}) {
    if (!API_BASE_URL) {
        throw new Error('API base URL is not configured.');
    }

    let response;

    try {
        response = await fetch(`${API_BASE_URL}${endpoint}`, {
            ...options,
            signal: AbortSignal.timeout(30000)
        });
    } catch (error) {
        if (error.name === 'TimeoutError') {
            throw new Error('The server took too long to respond.');
        }

        throw new Error('Unable to connect to the API.');
    }

    if (!response.ok) {
        let message = `Request failed (${response.status}).`;

    
        if (response.status === 429) {
            throw new Error(
                'Too many requests. Please wait a few seconds and try again.'
            );
        }

        if (response.status === 413) {
            throw new Error('The uploaded image is too large.');
        }

     
        try {
            const errorData = await response.json();

            if (typeof errorData.detail === 'string') {
                message = errorData.detail;
            }
        } catch {
           
        }

        throw new Error(message);
    }

    return response.json();
}


export async function checkHealth() {
    return request('/api/health');
}

export async function getModels() {
    return request('/api/models');
}


export async function predictImage(file, shiftType, factor) {
    const formData = new FormData();

    formData.append('file', file);
    formData.append('shift_type', shiftType);
    formData.append('factor', String(factor));

    return request('/api/predict', {
        method: 'POST',
        body: formData
    });
}