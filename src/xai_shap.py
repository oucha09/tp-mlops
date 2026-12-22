import matplotlib
matplotlib.use('Agg')
import shap
import matplotlib.pyplot as plt
from xai_commun import m, X, CAS

# Explication globale
explainer = shap.TreeExplainer(m)
sv = explainer(X)

shap.plots.bar(sv, show=False)
plt.tight_layout()
plt.savefig('reports/shap_global.png', dpi=120)
plt.close()

# Explication locale de Mme Benali
shap.plots.waterfall(sv[0], show=False)
plt.tight_layout()
plt.savefig('reports/shap_local.png', dpi=120)
plt.close()

# Explication locale du dossier de Mme Benali
sv_cas = explainer(CAS)
shap.plots.waterfall(sv_cas[0], show=False)
plt.tight_layout()
plt.savefig('reports/shap_benali.png', dpi=120)
plt.close()

print('SHAP global et local generes avec succes')
