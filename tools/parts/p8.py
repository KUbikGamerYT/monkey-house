rep("return _h+`<li class=\"mv\"><span","return _h+`<li class=\"mv${x.hasT?' hasT':''}\" data-id=\"${esc(x.id)}\"><span")
rep("if(d.classList.contains('sure')){del('movs',d.dataset.del)}","if(d.classList.contains('sure')){del('movs',d.dataset.del);if(!demo&&db)db.collection('tickets').doc(d.dataset.del).delete().catch(()=>{})}")
