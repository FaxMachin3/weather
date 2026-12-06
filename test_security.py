import ast
import os
from pathlib import Path
import unittest
from unittest.mock import Mock, patch

class ApiKeyTests(unittest.TestCase):
    def setUp(self):
        tree=ast.parse(Path(__file__).with_name('App.py').read_text())
        weather=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='GetWeather')
        self.scope={'os':os,'requests':Mock(),'label':{},'PLACEHOLDER':'enter the city...','FormatWeather':lambda data:'ok'}
        exec(compile(ast.Module(body=[weather],type_ignores=[]),'App.py','exec'),self.scope)

    def test_missing_key_never_sends_request(self):
        with patch.dict(os.environ,{'OPENWEATHER_API_KEY':''}):self.scope['GetWeather']('Pune')
        self.scope['requests'].get.assert_not_called()
        self.assertIn('OPENWEATHER_API_KEY',self.scope['label']['text'])

    def test_uses_environment_key_and_bounded_request(self):
        with patch.dict(os.environ,{'OPENWEATHER_API_KEY':'unit-test-key'}):self.scope['GetWeather']('Pune')
        kwargs=self.scope['requests'].get.call_args.kwargs
        self.assertEqual(kwargs['params']['APPID'],'unit-test-key')
        self.assertEqual(kwargs['timeout'],10)
        self.scope['requests'].get.return_value.raise_for_status.assert_called_once()

if __name__=='__main__':unittest.main()
