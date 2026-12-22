
export async function predire(API, transaction) {
  let reponse;

  try {
    reponse = await fetch(`${API.url}/v1/predict`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-API-Key': API.cle,
      },
      body: JSON.stringify(transaction),
      signal: AbortSignal.timeout(8000),
    });
  } catch (e) {
    if (e.name === 'TimeoutError') {
      throw new Error('Le service ne repond pas, reessayez.');
    }
    throw new Error('Pas de connexion au service.');
  }

  switch (reponse.status) {
    case 200:
      return await reponse.json();
    case 401:
      throw new Error('Application non autorisee.');
    case 422:
      throw new Error('Donnees saisies invalides.');
    case 429:
      throw new Error('Trop de demandes, patientez une minute.');
    default:
      throw new Error(`Erreur du service (${reponse.status}).`);
  }
}
