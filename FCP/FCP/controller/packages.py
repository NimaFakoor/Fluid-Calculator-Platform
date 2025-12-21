
from flask import render_template

import os
import logging
import random
import json
import pandas as pd
from datetime import datetime
from sqlalchemy.inspection import inspect
from collections import defaultdict
from venv import create
import pandas as pd
import datetime as dt
from functools import wraps
from flask import (
    Flask,
    render_template,
    request,
    session,
    flash,
    redirect,
    url_for,
    jsonify,
    abort,
)
from werkzeug.utils import secure_filename
from werkzeug.datastructures import FileStorage
from flask_sqlalchemy import SQLAlchemy

from FCP import app, db
from FCP.database import *