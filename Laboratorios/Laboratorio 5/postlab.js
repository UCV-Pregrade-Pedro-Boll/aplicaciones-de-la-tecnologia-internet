$.getJSON("http://www.ciens.ucv.ve/ajaxati/api/pasties?page=1", function(result){
    $.each(result, function(i, field){
        $(".pastie").append("<b>Titulo: </b>"+field.title+"<br> <b>Due&ntilde;o: </b>"+field.owner+"<br><b>Contenido: </b>"+field.content+"<br><br>");
    });
});


$("#verMas").click(function(){
	var num= $("#verMas").val();
	$.getJSON("http://www.ciens.ucv.ve/ajaxati/api/pasties?page="+num, function(result){	        
		$.each(result, function(i, field){
            $(".pastie").append("<b>Titulo: </b>"+field.title+"<br> <b>Due&ntilde;o: </b>"+field.owner+"<br><b>Contenido: </b>"+field.content+"<br><br>");
        });
    });
    var nuevos = parseInt(num);
    ++nuevos;
    $("#verMas").val(nuevos.toString());
});


$("#verPastie").click(function(){
	var num= $("#numeroPastie").val();
	$.getJSON("http://www.ciens.ucv.ve/ajaxati/api/pasties/"+num, function(result){	        
        $(".pastie2").append("<b>Titulo: </b>"+result.title+"<br> <b>Due&ntilde;o: </b>"+result.owner+"<br><b>Contenido: </b>"+result.content+"<br><br>");
    });
});


$("#addPastie").click(function(){
    $.post("http://www.ciens.ucv.ve/ajaxati/api/pasties",{title: $("#titulo").val(),owner: $("#owner").val(),content: $("#contenido").val()},"json").done(function(resultado){alert(resultado);});
});


$.put = function(url, data, callback, type){
 
  if ( $.isFunction(data) ){
    type = type || callback,
    callback = data,
    data = {}
  }
 
  return $.ajax({
    url: url,
    type: 'PUT',
    success: callback,
    data: data,
    contentType: type
  });
}

$("#updatePastie").click(function(){
    var num = $("#numPastie").val(); 
    var myurl = "http://www.ciens.ucv.ve/ajaxati/api/pasties/"+num;
    $.put(myurl,{title: $("#tiup").val(),owner: $("#owup").val(),$("#contup").val()},"json").done(function(){alert("Pastie actualizado");});
});

/*$.delete = function(url, data, callback, type){
 
  if ( $.isFunction(data) ){
    type = type || callback,
        callback = data,
        data = {}
  }
 
  return $.ajax({
    url: url,
    type: 'DELETE',
    success: callback,
    data: data,
    contentType: type
  });
}
*/