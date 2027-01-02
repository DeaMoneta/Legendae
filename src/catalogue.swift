import Foundation
import CoreGraphics
import CoreText
let cwd=URL(fileURLWithPath:FileManager.default.currentDirectoryPath)
func url(_ s:String)->URL{cwd.appendingPathComponent(s)}
let files=["Legendae","Legendae-Crawford","Legendae-Symbols","Legendae-Bold","Legendae-Crawford-Bold","Legendae-Symbols-Bold"]
let bases=files.map{CGFont(CGDataProvider(url:url("font/"+$0+".ttf") as CFURL)!)!}
func face(_ ix:Int,_ sz:CGFloat)->CTFont{CTFontCreateWithGraphicsFont(bases[ix],sz,nil,nil)}
func line(_ text:String,_ ft:CTFont)->CTLine {
 let attrs:[NSAttributedString.Key:Any]=[.init(kCTFontAttributeName as String):ft,.init(kCTForegroundColorFromContextAttributeName as String):true,.init(kCTLigatureAttributeName as String):1]
 return CTLineCreateWithAttributedString(NSAttributedString(string:text,attributes:attrs))
}
let seq=try String(contentsOf:url("nessi.txt"),encoding:.utf8).split(whereSeparator:{$0.isWhitespace})
for i in [0,1,3,4] {
 let font=face(i,20)
 let failures=seq.filter{CTLineGetGlyphCount(line(String($0),font)) != 1}
 print(CTFontCopyPostScriptName(font),seq.count-failures.count,"/",seq.count,"nessi",failures.prefix(5))
}
let reg=try JSONDecoder().decode([String:String].self,from:Data(contentsOf:url("registro.json")))
for ix in 0...5 {
 let font=face(ix,20)
 let chars=reg.values.map{UInt16($0.dropFirst(2),radix:16)!}
 var glyphs=[CGGlyph](repeating:0,count:chars.count)
 precondition(CTFontGetGlyphsForCharacters(font,chars,&glyphs,chars.count))
 precondition(Set(glyphs).count==chars.count)
 print(files[ix],glyphs.count,"codici privati")
}
var rect=CGRect(x:0,y:0,width:595,height:842)
let ctx=CGContext(url("Catalogo.pdf") as CFURL,mediaBox:&rect,[kCGPDFContextTitle:"Legendae 1.1 · Repertorio dei segni",kCGPDFContextAuthor:"Lorenzo Moretti · DeaMoneta"] as CFDictionary)!
let ink=CGColor(red:0.085,green:0.20,blue:0.18,alpha:1),rust=CGColor(red:0.53,green:0.27,blue:0.15,alpha:1)
func label(_ s:String,_ x:CGFloat,_ y:CGFloat,_ size:CGFloat,_ ix:Int=0,_ color:CGColor=ink,_ center:Bool=false,_ maxWidth:CGFloat=510){
 if s.isEmpty{return}
 var l=line(s,face(ix,size))
 var w=CGFloat(CTLineGetTypographicBounds(l,nil,nil,nil))
 if w>maxWidth{l=line(s,face(ix,size*maxWidth/w));w=maxWidth}
 ctx.setFillColor(color);ctx.textPosition=CGPoint(x:center ? x-w/2:x,y:y);CTLineDraw(l,ctx)
}
func rule(_ y:CGFloat){
 ctx.setLineWidth(0.4);ctx.setStrokeColor(gray:0.75,alpha:1);ctx.move(to:CGPoint(x:40,y:y));ctx.addLine(to:CGPoint(x:555,y:y));ctx.strokePath()
}
var page=0
func start(_ title:String,_ desc:String){
 page+=1;ctx.beginPDFPage(nil);ctx.textMatrix = .identity
 label("DEAMONETA    /    LEGENDÆ     1.1",40,799,9,1,rust)
 label(String(format:"%02d",page),529,799,10)
 rule(786);label(title,40,750,26);label(desc,40,728,10,1)
}
func end(_ caption:String){
 rule(52);label(caption,40,34,8,1);ctx.endPDFPage()
}
start("Legendae","Repertorio per legende monetali   /   Prova di stampa e indice dei caratteri")
label("ROMAN REPUBLIC     /     REGULAR",40,673,10,1,rust)
label("C · CV͡R · F   ROMA     [R]OMANO  |  3,92 g",40,632,23)
label("P · Q · R     Ↄ     Æ     𐆖   𐆗   𐆘",40,593,22)
label("ROMAN REPUBLIC     /     CRAWFORD",40,536,10,1,rust)
label("OPEI   P·BLAS   T͡A͡M͡P   R͡O͡M͡A   M͡A͡R",40,491,30,1)
label("HELLENISTIC     /     ALEXANDER  +  BAKTRIA",40,424,10,1,rust)
label("ΒΑΣΙΛΕΩΣ ΑΛΕΞΑΝΔΡΟΥ",40,386,26)
label("ΒΑΣΙΛΙΣΣΗΣ ΑΓΑΘΟΚΛΕΙΑΣ",40,350,22,1)
for (i,v) in [0xe900,0xe90a,0xe954,0xe960,0xe980,0xef00,0xef0a,0xef12,0xef25,0xef47].enumerated(){
 precondition(reg.values.contains(String(format:"U+%04X",v)))
 label(String(UnicodeScalar(v)!),65+CGFloat(i)*51,297,30,2,ink,true,45)
}
label("SCRITTURE",40,259,10,1,rust)
label("𐨨𐨱𐨪𐨗𐨯 𐨟𐨿𐨪𐨟𐨪𐨯 𐨢𐨿𐨪𐨨𐨁𐨐𐨯 𐨯𐨿𐨟𐨿𐨪𐨟𐨯",40,220,23)
label("𑀫𑀳𑀸𑀭𑀸𑀚𑀲     𐤗𐤖𐤖𐤖     Ϙ  Ϝ  Ϸ  Ϲ     𐆖  𐆗  𐆘",40,181,21)
label("La tastiera permette di copiare i segni e salvare la legenda con gli identificativi stabili.",40,114,11,1)
label("I codici privati richiedono Legendae. Per le associazioni complete consulta Simboli.csv.",40,93,11,1)
end("I campioni sono prove tipografiche. Per le attribuzioni consulta le schede di catalogo.")
let list=try JSONSerialization.jsonObject(with:Data(contentsOf:url("src/atlas.json"))) as! [[Any]]
for group in list {
 let title=group[0] as! String, rows=group[1] as! [[String]]
 let cols=title=="Unicode" ? 9:7, n=cols*10
 for j in stride(from:0,to:rows.count,by:n){
 let last=min(j+n,rows.count)
 start(title,"\(j+1)–\(last)   di   \(rows.count)      /      "+(title=="Hellenistic · Alexander" ? "I numeri identificano i monogrammi di Price.":(title=="Roman Republic" || title.hasSuffix("Legature")) ? "Inserire U+0361 fra le lettere e attivare le legature standard.":"Indice dei caratteri e dei codici"))
 if j==0{ctx.addDestination(title as CFString,at:CGPoint(x:40,y:800))}
 let step=515/CGFloat(cols)
 for idx in j..<last {
 let pos=idx-j,r=rows[idx],x=40+step*(CGFloat(pos%cols)+0.5),y=CGFloat(671-(pos/cols)*65)
 if pos%cols==0{rule(y+38)}
 label(r[0],x,y+6,title=="Unicode" ? 21:24,0,ink,true,step-9)
 label(r[1],x,y-7,8,1,ink,true,step-6)
 label(r[2],x,y-18,7,1,rust,true,step-6)
 }
 end(title=="Unicode" ? "Il cerchio tratteggiato segnala un carattere combinante. Gli spazi e i controlli sono indicati per nome.":"DeaMoneta Legendae    /    Per le varianti, i dati di fonte e le associazioni di catalogo vedi Simboli.csv.")
 }
}
start("Regular e Bold","Stesso testo nei due pesi   /   In ogni coppia il grassetto è sulla seconda riga")
for (i,title) in ["LEGENDÆ","CRAWFORD","SYMBOLS"].enumerated(){
 let y=CGFloat(678-i*206)
 label(title,40,y,11,1,rust)
 rule(y-13)
 for weight in 0...1 {
  let baseline=y-68-CGFloat(weight*65)
  label(weight==0 ? "Regular" : "Bold",40,baseline,11,1)
  if i<2 {
   label("P·BLAS   M͡A͡R   R͡O͡M͡A   T͡A͡M͡P   Α͡Ρ   Μ͡Η   Π͡Ρ",112,baseline,31,i+weight*3,ink,false,438)
  } else {
   for (j,v) in [0xe900,0xe90a,0xe954,0xec23,0xec29,0xef00,0xef12,0xef47].enumerated(){
    label(String(UnicodeScalar(v)!),136+CGFloat(j)*55,baseline,36,2+weight*3,ink,true,49)
   }
  }
 }
}
end("Installa entrambi i pesi della famiglia scelta. La codifica rimane identica passando da Regular a Bold.")
ctx.closePDF()
print(page,"pagine")
