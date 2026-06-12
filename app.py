import streamlit as st
from markitdown import MarkItDown
from pathlib import Path

st.title("Conversor a MarkDown para IA")

st.subheader("Cargar documento pdf,txt,word")

file=st.file_uploader("Agregue archivo",type=["txt","pdf","docx", "xlsx"])

def ValidateFile(archivo):
    if archivo is None:  return False
    else: return True
    

def ConvertirArchivo(archivo):
    fileName=Path(archivo.name).stem
    md = MarkItDown()
    
    res=md.convert(archivo).text_content
    st.text_area(
        "Resultado Markdown",
        value=res,
        height=500
    )

    st.download_button(
        "Descargar Markdown",
        res,
        file_name=f"{fileName}.md",
        mime="text/markdown"
    )

    
btn_Convertir=st.button("Convertir",type="primary")

if(btn_Convertir):
    if(ValidateFile(file)):
        ConvertirArchivo(file)
    else: st.error("Se debe de ingresar un archivo")