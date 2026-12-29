from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from xml.etree.ElementTree import Element, ElementTree, SubElement

from GPXTweaker import WGS84Track


class GPXLoadingTests(TestCase):

  def test_load_and_save_with_or_without_xml_declaration(self):
    gpx = Element('gpx', xmlns='http://www.topografix.com/GPX/1/1', version='1.1', creator='Test exporter')
    track = SubElement(gpx, 'trk')
    SubElement(track, 'name').text = 'Café walk'
    segment = SubElement(track, 'trkseg')
    SubElement(segment, 'trkpt', lat='45.0', lon='1.0')
    SubElement(segment, 'trkpt', lat='45.001', lon='1.0')

    for declaration in (False, True):
      with self.subTest(xml_declaration=declaration), TemporaryDirectory() as directory:
        original = Path(directory) / 'walk.gpx'
        saved = Path(directory) / 'saved.gpx'
        ElementTree(gpx).write(original, encoding='utf-8', xml_declaration=declaration)

        loaded = WGS84Track()
        self.assertTrue(loaded.LoadGPX(str(original)))
        self.assertEqual(loaded.Name, 'Café walk')
        self.assertEqual([len(points) for points in loaded.Pts], [2])
        self.assertTrue(loaded.SaveGPX(str(saved)))

        reloaded = WGS84Track()
        self.assertTrue(reloaded.LoadGPX(str(saved)))
        self.assertEqual(reloaded.Name, loaded.Name)
        self.assertEqual(reloaded.Pts, loaded.Pts)
