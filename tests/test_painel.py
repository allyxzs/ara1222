import json,os,sys,threading,unittest,urllib.request
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from painel_entregas.core import DEMO,grafico,panel
from painel_entregas.server import make_server
from painel_entregas.web import I18N,PAGINA
ROOT=os.path.join(os.path.dirname(__file__),"..")
class Core(unittest.TestCase):
    def test_demo_totals(self):
        m=panel(DEMO)["metrics"];self.assertEqual(m["days"],7)
        self.assertEqual(m["total_delivered"],863);self.assertEqual(m["total_goal"],875)
        self.assertEqual(m["failed"],25)
    def test_attainment_and_streak(self):
        m=panel(DEMO)["metrics"];self.assertAlmostEqual(m["attainment_pct"],98.63,places=2)
        self.assertEqual(m["goal_streak_max"],2);self.assertEqual(m["best_day"],"2026-12-15")
        self.assertEqual(m["worst_day"],"2026-12-13")
    def test_notes(self):
        notes=panel(DEMO)["notes"];self.assertIn("rec_below_goal",notes);self.assertIn("rec_failed",notes)
    def test_healthy(self):
        d=panel([{"date":"2026-01-01","delivered":10,"goal":10,"on_time":10,"failed":0,"distance_km":50}])
        self.assertIn("rec_ok",d["notes"])
    def test_invalid(self):
        with self.assertRaises(ValueError):panel([])
        with self.assertRaises(ValueError):panel([{"delivered":-1,"goal":1}])
    def test_grafico_deterministic(self):
        self.assertEqual(grafico(),grafico());self.assertIn("<svg",grafico())
class I18n(unittest.TestCase):
    def test_equivalent_keys(self):
        self.assertEqual(sorted(I18N),["en","es","pt"])
        base=sorted(I18N["en"]);self.assertGreaterEqual(len(base),25)
        for lang in ("pt","es"):self.assertEqual(sorted(I18N[lang]),base)
    def test_page_selector(self):
        for s in ('data-lang="en"','data-lang="pt"','data-lang="es"',"localStorage",'||"en"'):
            self.assertIn(s,PAGINA)
    def test_readmes(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            t=open(os.path.join(ROOT,f),encoding="utf-8").read()
            for link in ("README.pt-BR.md","README.es.md","assets/demo.gif","assets/print.png","assets/grafico.svg"):
                self.assertIn(link,t)
class Server(unittest.TestCase):
    def test_api(self):
        srv=make_server(0);port=srv.server_address[1]
        th=threading.Thread(target=srv.serve_forever,daemon=True);th.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                self.assertEqual(json.load(r),{"ok":True,"agente":"ara1222","porta":12220})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r)["metrics"]["days"],7)
            req=urllib.request.Request(f"http://127.0.0.1:{port}/api/panel",
                data=json.dumps(DEMO).encode(),headers={"Content-Type":"application/json"})
            with urllib.request.urlopen(req) as r:self.assertEqual(json.load(r)["metrics"]["total_delivered"],863)
        finally:srv.shutdown()
if __name__=="__main__":unittest.main()
