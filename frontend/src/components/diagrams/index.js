// 30 个原创图示/互动组件的注册表
// key = lesson.diagram 字段值
import DiagramDikm from './DiagramDikm.vue'
import DiagramCrispDm from './DiagramCrispDm.vue'
import DiagramKdd from './DiagramKdd.vue'
import DiagramDataTypeTree from './DiagramDataTypeTree.vue'
import DiagramBoxPlot from './DiagramBoxPlot.vue'
import DiagramDistances from './DiagramDistances.vue'
import DiagramMissing from './DiagramMissing.vue'
import DiagramBinning from './DiagramBinning.vue'
import DiagramStandardize from './DiagramStandardize.vue'
import DiagramPca from './DiagramPca.vue'
import DiagramWarehouse from './DiagramWarehouse.vue'
import DiagramStarSnow from './DiagramStarSnow.vue'
import DiagramConfusion from './DiagramConfusion.vue'
import DiagramRoc from './DiagramRoc.vue'
import DiagramPr from './DiagramPr.vue'
import DiagramDecisionTree from './DiagramDecisionTree.vue'
import DiagramKnn from './DiagramKnn.vue'
import DiagramSvm from './DiagramSvm.vue'
import DiagramLinRegResid from './DiagramLinRegResid.vue'
import DiagramRandomForest from './DiagramRandomForest.vue'
import DiagramNeuron from './DiagramNeuron.vue'
import DiagramBp from './DiagramBp.vue'
import DiagramApriori from './DiagramApriori.vue'
import DiagramFPTree from './DiagramFPTree.vue'
import DiagramKmeans from './DiagramKmeans.vue'
import DiagramDendrogram from './DiagramDendrogram.vue'
import DiagramDbscan from './DiagramDbscan.vue'
import DiagramLof from './DiagramLof.vue'
import DiagramIForest from './DiagramIForest.vue'
import DiagramTfidf from './DiagramTfidf.vue'

export const DIAGRAMS = {
  dikm: DiagramDikm,
  crisp_dm: DiagramCrispDm,
  kdd: DiagramKdd,
  data_type_tree: DiagramDataTypeTree,
  box_plot: DiagramBoxPlot,
  distances: DiagramDistances,
  missing: DiagramMissing,
  binning: DiagramBinning,
  standardize: DiagramStandardize,
  pca: DiagramPca,
  warehouse: DiagramWarehouse,
  star_snow: DiagramStarSnow,
  confusion: DiagramConfusion,
  roc: DiagramRoc,
  pr: DiagramPr,
  decision_tree: DiagramDecisionTree,
  knn: DiagramKnn,
  svm: DiagramSvm,
  linreg_resid: DiagramLinRegResid,
  random_forest: DiagramRandomForest,
  neuron: DiagramNeuron,
  bp: DiagramBp,
  apriori: DiagramApriori,
  fp_tree: DiagramFPTree,
  kmeans: DiagramKmeans,
  dendrogram: DiagramDendrogram,
  dbscan: DiagramDbscan,
  lof: DiagramLof,
  iforest: DiagramIForest,
  tfidf: DiagramTfidf,
}

export const DIAGRAM_LIST = Object.keys(DIAGRAMS)
export const DIAGRAM_TOTAL = Object.keys(DIAGRAMS).length
