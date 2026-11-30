const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const read=p=>fs.readFileSync(p,'utf8');
test('audited docs and demo surfaces use current destinations',()=>{
 for(const p of ['README.md','ROADMAP.md','CONTRIBUTING.md','lab-engine/index.html','quiz-engine/index.html','quiz-engine/quiz-engine.js']){
  const s=read(p);
  assert.doesNotMatch(s,/https:\/\/terraformacademy\.com/);
 }
 assert.match(read('lab-engine/index.html'),/This lab ran in simulation mode/);
 assert.doesNotMatch(read('lab-engine/index.html'),/Run on Real Infrastructure|real AWS, Azure, or GCP infrastructure/);
 assert.match(read('README.md'),/a successful simulation is not evidence of a live Terraform deployment/);
 assert.match(read('quiz-engine/index.html'),/not a vendor certification/);
});
test('demo scripts parse and expose their documented interfaces',()=>{
 for(const [path,name,methods] of [
 ['lab-engine/lab-engine.js','LabEngine',['init','check','restart']],
 ['quiz-engine/quiz-engine.js','QuizEngine',['init','toggleMenu']]
 ]){
  const api=vm.runInNewContext(read(path)+'\n'+name);
  for(const method of methods)assert.equal(typeof api[method],'function');
 }
 for(const p of ['lab-engine/sample-lab.js','quiz-engine/sample-questions.js'])new vm.Script(read(p));
});
test('local guide links and demo entry files exist',()=>{
 for(const p of ['examples/module-contracts/main.tf','examples/module-contracts/tests/contracts.tftest.hcl','examples/module-contracts/README.md','lab-engine/index.html','quiz-engine/index.html','LICENSE','NOTICE'])assert.ok(fs.existsSync(p),p);
 assert.match(read('README.md'),/examples\/module-contracts\//);
});
test('standalone module example has no remote execution primitives',()=>{
 const s=read('examples/module-contracts/main.tf');
 assert.doesNotMatch(s,/\b(?:provider|required_providers|backend|resource|data|provisioner)\s+["{]/);
 assert.equal([...read('examples/module-contracts/tests/contracts.tftest.hcl').matchAll(/\brun "/g)].length,4);
});
