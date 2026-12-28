"""Public contact channels, cited feedback and selected business videos."""
from pathlib import Path
import json


PHONES=json.loads(Path(__file__).with_name('phones.json').read_text())
# Review excerpts are kept separate from salon-produced work samples.
COMMENTS={
'566969507124864':('https://salondiscover.com/rgv-nails-spa-78539/',[
 ('Heidy C.','Amazing nail art.','Diseños de uñas increíbles.'),
 ('Iris Q.','Great atmosphere, great music and great service!','¡Gran ambiente, muy buena música y excelente servicio!'),
 ('Stephanie T.','my nails always come out better than I expect','mis uñas siempre quedan mejor de lo que espero')]),
'106070049213773':('https://www.bestprosintown.com/tx/longview/natural-nails-/',[
 ('','Visitors highlight the relaxing atmosphere and the technicians’ attention to detail.','Los clientes destacan el ambiente tranquilo y la atención al detalle del equipo.')]),
'1910684105867397':('https://reviews.birdeye.com/jens-nails-170102255022995',[
 ('','A reviewer appreciated the warm welcome and the creative way the salon interpreted a design idea.','Una reseña destaca la cálida bienvenida y la creatividad con que el equipo interpretó una idea de diseño.')]),
'236042656483907':('https://www.bestprosintown.com/tx/brownsville/barbers/',[
 ('','A customer praised Orlando’s service and said they planned to return.','Un cliente elogió la atención de Orlando y dijo que pensaba volver.')]),
'355706421933639':('https://reviews.birdeye.com/classic-cuts-barbershop-170200890050470',[
 ('','A grandfather praised Daniel Vasquez and was happy with his grandson’s haircut too.','Un abuelo elogió a Daniel Vasquez y también quedó contento con el corte de su nieto.')]),
'106803551573093':('https://reviews.birdeye.com/dinos-peluquera-y-barbera-hispana-171335240274069',[
 ('','A customer recommended Brayan and gave the experience a ten out of ten.','Un cliente recomendó a Brayan y le dio un diez de diez a la experiencia.')])}
REELS={
 '566969507124864':('1094036466792559','Peppermint swirl pedicure, step by step','Pedicura de menta paso a paso'),
 '106070049213773':('2097085177575928','Spooky season at Natural Nails','Halloween en Natural Nails')}
