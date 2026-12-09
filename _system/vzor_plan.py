import sys; sys.path.insert(0,'CESTA_K/_system')
from styl import *
strih([('0111',3.2,10.0),('0121',2.16,8.2,'svih')])
D=strihy()[0]
# hook: 1-2 slova za hlavou uz na prvnim snimku (Luxe Shine)
titulky([('Kdybych dnes',-.2),('kupoval',t('kupoval'))],t('byt'))
hook('investiční byt',2.55,150,t('investiční'))
hrud('v Brně',t('v'),2.55,214,ven='flicker')
spolu('zajímaly by mě',t('zajímaly'),'3 věci',t('tři'),4.2,240)  # odpocet cisel jen na vyzadani
karty(t('výnos')-.02,('spendlik',t('lokalita')),('pudorys',t('dispozice')))
hrud('lokalita',t('lokalita'),t('dispozice')-.04,214,sablona='follower')
hrud('dispozice',t('dispozice'),t('výnos')-.04,190,sablona='follower')
hrud('výnos',t('výnos'),D,256,sablona='flicker',in_s=.5,ven='strih',zare=1,zvuk='duraz')
# byt (orbit jen na vyzadani: orbit(7.3,10.3))
titulky([('A právě',D+.06),('proto',t('proto')),('vám dnes',t('vám')),('představím',t('představím')),('prostorný',t('prostorný')),('byt',t('byt',po=D))],t('na',po=10))
nad('2+1',9.32,10.18,350,vys=.04,proklad=0,ven='flicker',zare=1,zvuk='dopad')
spolu('na ulici',t('na',po=10),'Bratislavská',t('Bratislavská'),11.3,150,mv=78,barva='bila',sablona='write')
spolu('nedaleko centra',t('nedaleko'),'Brna',t('Brna'),konec(),290,barva='sklo',sablona='flicker',in_s=.6,ven='strih',zvuk='duraz')
uloz(svihy=[10.96])
