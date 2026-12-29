const a=require('node:assert/strict'),W=require('./weighted-trem.js');
function x(no,scale,count=1){return {no,scale,count};}
function s(...f){return W.scoreFeatures(f);}
a.equal(W.DATA.n,42078);a.equal(W.DATA.threshold,25.01);
a.equal(Object.values(W.DATA.histogram).reduce((n,k)=>n+k,0),42078);
a.equal(s(x(26,'de11_13',10)).score,14.49);
a.equal(s(x(26,'de12_14',10)).score,22.68);
a.equal(s(x(5,'cv22')).score,19.2);
a.equal(s(x(26,'de11_13',10)).exceptional,false);
a.equal(s(x(26,'de12_14',10)).exceptional,false);
a.equal(s(x(5,'cv22'),x(6,'cv24'),x(32,'gr31'),x(27,'de15')).exceptional,true);
a.equal(s(x(25,'present')).partial,true);
a.equal(s(x(21,'in23',2),x(28,'in23_like',2)).parts[0].scoredCount,3);
a.equal(s(x(12,'small')).parts[0].class,'CV41_43');
a.equal(s(x(12,'large')).parts[0].class,'CV42_44');
a.equal(s(x(16,'in12_14')).parts[0].class,'IN12_14');
console.log('PASS: frozen reference calibration, scoring, aliases, deadwood and unmatched feature checks');
