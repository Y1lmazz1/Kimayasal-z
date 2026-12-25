function predict(model, sample) {
  const z = model.ids.map((j,i)=>(sample[j]-model.mean[i])/model.sd[i]);
  const logits = model.weights.map((row,c)=>row.reduce((s,w,i)=>s+w*z[i],model.bias[c]));
  const e = logits.map(v=>Math.exp(v-Math.max(...logits)));
  return e.map(v=>v/e.reduce((a,b)=>a+b));
}
