
import { useState } from 'react';
import {
  ActivityIndicator,
  Pressable,
  StyleSheet,
  Switch,
  Text,
  TextInput,
  View,
} from 'react-native';

import { API } from './src/config';
import { predire } from './src/service';

export default function App() {
  const [champs, setChamps] = useState({
    montant: '1800',
    anciennete: '30',
    freq_24h: '4',
  });

  const [nuit, setNuit] = useState(true);
  const [enCours, setEnCours] = useState(false);
  const [resultat, setResultat] = useState(null);
  const [erreur, setErreur] = useState(null);

  async function verifier() {
    setEnCours(true);
    setResultat(null);
    setErreur(null);

    try {
      const prediction = await predire(API, {
        montant: Number(champs.montant),
        anciennete: Number(champs.anciennete),
        freq_24h: Number(champs.freq_24h),
        nuit: nuit ? 1 : 0,
      });

      setResultat(prediction);
    } catch (e) {
      setErreur(e.message);
    } finally {
      setEnCours(false);
    }
  }

  const champ = (nom, libelle) => (
    <View key={nom}>
      <Text style={styles.libelle}>{libelle}</Text>
      <TextInput
        style={styles.saisie}
        keyboardType="numeric"
        value={champs[nom]}
        onChangeText={(v) =>
          setChamps({ ...champs, [nom]: v })
        }
      />
    </View>
  );

  return (
    <View style={styles.ecran}>
      <Text style={styles.titre}>Controle de fraude</Text>

      <View style={styles.corps}>
        {champ('montant', 'Montant (MAD)')}
        {champ('anciennete', 'Anciennete du compte (mois)')}
        {champ('freq_24h', 'Operations sur 24 h')}

        <View style={styles.ligne}>
          <Text style={styles.libelle}>Operation de nuit</Text>
          <Switch value={nuit} onValueChange={setNuit} />
        </View>

        <Pressable
          style={[styles.bouton, enCours && styles.inactif]}
          disabled={enCours}
          onPress={verifier}
        >
          {enCours ? (
            <ActivityIndicator color="#fff" />
          ) : (
            <Text style={styles.texteBouton}>Verifier</Text>
          )}
        </Pressable>

        {resultat && (
          <View style={[
            styles.carte,
            resultat.fraude ? styles.rouge : styles.vert
          ]}>
            <Text style={styles.verdict}>
              {resultat.fraude
                ? 'Fraude probable'
                : 'Transaction normale'}
            </Text>

            <Text>
              Probabilite : {resultat.probabilite}
            </Text>

            <Text style={styles.petit}>
              Modele {resultat.version_modele}
              {' - ref. '}{resultat.id_requete}
            </Text>
          </View>
        )}

        {erreur && (
          <View style={[styles.carte, styles.rouge]}>
            <Text style={styles.verdict}>{erreur}</Text>
          </View>
        )}
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  ecran: {
    flex: 1,
    backgroundColor: '#F2F5FB',
  },
  titre: {
    backgroundColor: '#1B2A5B',
    color: '#fff',
    fontSize: 20,
    fontWeight: 'bold',
    paddingTop: 54,
    paddingBottom: 14,
    paddingHorizontal: 20,
  },
  corps: {
    padding: 20,
  },
  libelle: {
    fontWeight: 'bold',
    color: '#22304F',
    marginTop: 12,
    marginBottom: 4,
  },
  saisie: {
    backgroundColor: '#fff',
    borderWidth: 1,
    borderColor: '#C9D4EC',
    borderRadius: 6,
    padding: 10,
    fontSize: 17,
  },
  ligne: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginTop: 8,
  },
  bouton: {
    backgroundColor: '#00B396',
    borderRadius: 8,
    padding: 14,
    alignItems: 'center',
    marginTop: 22,
  },
  inactif: {
    backgroundColor: '#7FC9BB',
  },
  texteBouton: {
    color: '#fff',
    fontSize: 17,
    fontWeight: 'bold',
  },
  carte: {
    marginTop: 20,
    padding: 14,
    borderRadius: 8,
  },
  vert: {
    backgroundColor: '#D6F1EA',
  },
  rouge: {
    backgroundColor: '#FDF1F0',
  },
  verdict: {
    fontWeight: 'bold',
    fontSize: 17,
    marginBottom: 4,
    color: '#22304F',
  },
  petit: {
    color: '#6B7791',
    marginTop: 4,
    fontSize: 13,
  },
});
