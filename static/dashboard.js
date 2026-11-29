const input = document.querySelector('#code-file');
const zone = document.querySelector('#drop-zone');
const label = document.querySelector('#file-label');
function showFile(){ label.textContent = input.files.length ? input.files[0].name : 'Choose a source file'; }
input.addEventListener('change', showFile);
for(const event of ['dragover','dragleave','drop']) zone.addEventListener(event,e=>{
 e.preventDefault(); zone.classList.toggle('dragging',event==='dragover');
 if(event==='drop' && e.dataTransfer.files.length===1){input.files=e.dataTransfer.files;showFile();}
});
const exportButton=document.querySelector('#export');
if(exportButton) exportButton.addEventListener('click',()=>{
 const blob=new Blob([document.querySelector('#report-data').textContent],{type:'application/json'});
 const url=URL.createObjectURL(blob); const a=document.createElement('a');
 a.href=url;a.download='secretshield-report.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
});
