/* Node de práctica en el navegador (DDS).
   Corre un backend de Node escrito por el alumno (Express + Sequelize, en CommonJS o con import/export) adentro de un
   Worker, con un Express y un Sequelize chicos hechos acá: la base es en memoria y se crea en cada corrida. Después le
   hace los pedidos HTTP de las pruebas del ejercicio y devuelve lo que respondió cada uno (status y cuerpo), lo que se
   mostró con console.log y el error, si lo hubo (con archivo y línea).
   Uso: MiniNode.correr({ "server.js": "...", "app/db.js": "..." }, "server.js", [{ metodo: "GET", url: "/api/x" }])
        -> Promise<{ log, error, escucha, respuestas: [{ metodo, url, status, cuerpo, texto, error }] }>
   Es para practicar: alcanza para lo que se toma en el 1º parcial (rutas, Router, req.params, req.query, req.body,
   status, findAll con where y Op, findByPk, create, update, destroy), no para todo Node. */
(function(){
  "use strict";

  function motor(){
    /* ================= Utilidades ================= */
    const ES_NUM = v => typeof v === "number" || (typeof v === "string" && v.trim() !== "" && !isNaN(Number(v)));
    const fmt = v => {
      if(typeof v === "string") return v;
      if(v instanceof Error) return `${v.name}: ${v.message}`;
      try { return JSON.stringify(v, null, 2) ?? String(v); } catch(e){ return String(v); }
    };

    /* ================= Sequelize chico ================= */
    const Op = {};
    ["eq", "ne", "is", "not", "gt", "gte", "lt", "lte", "between", "notBetween", "in", "notIn", "like", "notLike", "iLike", "notILike",
      "startsWith", "endsWith", "substring", "or", "and", "regexp"].forEach(k => { Op[k] = Symbol.for("op." + k); });
    const NOMBRE_OP = new Map(Object.entries(Op).map(([k, s]) => [s, k]));

    class ValidationError extends Error {
      constructor(errores){ super(errores.map(e => e.message).join(",\n")); this.name = "SequelizeValidationError"; this.errors = errores; }
    }
    class UniqueConstraintError extends Error {
      constructor(campo){ super("Validation error"); this.name = "SequelizeUniqueConstraintError"; this.errors = [{ message: `${campo} must be unique`, path: campo }]; }
    }
    class DatabaseError extends Error { constructor(m){ super(m); this.name = "SequelizeDatabaseError"; } }

    const tipo = clave => { const f = (...args) => ({ key: clave, args }); f.key = clave; return f; };
    const DataTypes = {};
    ["INTEGER", "BIGINT", "SMALLINT", "TINYINT", "STRING", "TEXT", "CHAR", "DATE", "DATEONLY", "TIME", "BOOLEAN", "DECIMAL", "FLOAT", "REAL", "DOUBLE",
      "NUMBER", "UUID", "UUIDV4", "JSON", "ENUM", "BLOB", "NOW"].forEach(k => { DataTypes[k] = tipo(k); });
    const claveTipo = t => t && (t.key || (typeof t === "function" && t.key)) || "STRING";
    const ENTEROS = new Set(["INTEGER", "BIGINT", "SMALLINT", "TINYINT"]), REALES = new Set(["DECIMAL", "FLOAT", "REAL", "DOUBLE", "NUMBER"]);

    // Un valor como lo devuelve SQLite según el tipo de la columna
    function convertir(t, v){
      if(v === null || v === undefined) return v;
      const k = claveTipo(t);
      if(ENTEROS.has(k) || REALES.has(k)) return ES_NUM(v) ? Number(v) : v;
      if(k === "BOOLEAN"){ if(v === "true" || v === "1" || v === 1) return true; if(v === "false" || v === "0" || v === 0) return false; return !!v; }
      if(k === "DATE"){ const d = v instanceof Date ? v : new Date(typeof v === "string" && /^\d{4}-\d\d-\d\d \d/.test(v) ? v.replace(" ", "T") + "Z" : v); return isNaN(d) ? v : d; }
      if(k === "DATEONLY"){ const d = v instanceof Date ? v : new Date(v); return isNaN(d) ? v : d.toISOString().slice(0, 10); }
      if(["STRING", "TEXT", "CHAR", "UUID", "ENUM"].includes(k)) return typeof v === "object" ? JSON.stringify(v) : String(v);
      return v;
    }
    // LIKE de SQLite: % es cualquier cosa, _ un carácter; no distingue mayúsculas
    const likeRe = p => new RegExp("^" + String(p).replace(/[.*+?^${}()|[\]\\]/g, "\\$&").replace(/%/g, "[\\s\\S]*").replace(/_/g, "[\\s\\S]") + "$", "i");
    const igual = (a, b) => {
      if(a === null || a === undefined || b === null || b === undefined) return a == null && b == null;
      if(typeof a === "boolean" || typeof b === "boolean") return (a === true || a === 1 || a === "1" || a === "true") === (b === true || b === 1 || b === "1" || b === "true");
      if(a instanceof Date || b instanceof Date) return new Date(a).getTime() === new Date(b).getTime();
      if(ES_NUM(a) && ES_NUM(b) && (typeof a === "number" || typeof b === "number")) return Number(a) === Number(b);
      return a === b;
    };
    const comparar = (a, b) => {
      if(a == null && b == null) return 0;
      if(a == null) return -1;
      if(b == null) return 1;
      if(a instanceof Date || b instanceof Date) return new Date(a) - new Date(b);
      if(typeof a === "number" && typeof b === "number") return a - b;
      if(typeof a === "boolean" || typeof b === "boolean") return Number(a) - Number(b);
      return String(a) < String(b) ? -1 : String(a) > String(b) ? 1 : 0;
    };
    function condicion(x, v, campo){
      if(v === null) return x == null;
      if(Array.isArray(v)) return v.some(y => igual(x, y));
      if(v instanceof Date || typeof v !== "object") return igual(x, v);
      return Reflect.ownKeys(v).every(k => {
        const y = v[k], op = NOMBRE_OP.get(k);
        switch(op){
          case "eq": case "is": return y === null ? x == null : igual(x, y);
          case "ne": return y === null ? x != null : x != null && !igual(x, y);
          case "not": return y === null ? x != null : !igual(x, y);
          case "gt": return x != null && comparar(x, y) > 0;
          case "gte": return x != null && comparar(x, y) >= 0;
          case "lt": return x != null && comparar(x, y) < 0;
          case "lte": return x != null && comparar(x, y) <= 0;
          case "between": return x != null && comparar(x, y[0]) >= 0 && comparar(x, y[1]) <= 0;
          case "notBetween": return x != null && !(comparar(x, y[0]) >= 0 && comparar(x, y[1]) <= 0);
          case "in": return (y || []).some(z => igual(x, z));
          case "notIn": return x != null && !(y || []).some(z => igual(x, z));
          case "like": case "iLike": return x != null && likeRe(y).test(String(x));
          case "notLike": case "notILike": return x != null && !likeRe(y).test(String(x));
          case "startsWith": return x != null && String(x).toLowerCase().startsWith(String(y).toLowerCase());
          case "endsWith": return x != null && String(x).toLowerCase().endsWith(String(y).toLowerCase());
          case "substring": return x != null && String(x).toLowerCase().includes(String(y).toLowerCase());
          case "regexp": return x != null && new RegExp(y).test(String(x));
          case "or": return (Array.isArray(y) ? y : [y]).some(z => condicion(x, z, campo));
          case "and": return (Array.isArray(y) ? y : [y]).every(z => condicion(x, z, campo));
          default: throw new DatabaseError(`El operador de "${campo}" no se conoce: usá Op.like, Op.eq, Op.gt… (importá Op de 'sequelize')`);
        }
      });
    }

    function crearSequelize(){
      class Model {
        constructor(valores = {}, interno){
          const M = this.constructor;
          Object.defineProperty(this, "dataValues", { value: {}, writable: true, enumerable: false });
          Object.defineProperty(this, "_previo", { value: null, writable: true, enumerable: false });
          Object.defineProperty(this, "isNewRecord", { value: !interno, writable: true, enumerable: false });
          for(const k of Object.keys(M._attrs)) Object.defineProperty(this, k, { get: () => this.dataValues[k], set: v => { this.dataValues[k] = v; }, enumerable: true, configurable: true });
          Object.assign(this.dataValues, valores);
        }
        static init(attrs, opciones = {}){
          const M = this;
          let defs = {}, pk = null;
          for(const [k, d] of Object.entries(attrs || {})){
            // { type: DataTypes.X, allowNull… } o directamente DataTypes.X / DataTypes.STRING(30)
            const def = d && typeof d === "object" && "type" in d ? { ...d } : { type: d };
            defs[k] = def;
            if(def.primaryKey) pk = k;
          }
          // Sin clave primaria, Sequelize agrega id autoincremental
          if(!pk){ defs = { id: { type: DataTypes.INTEGER, primaryKey: true, autoIncrement: true }, ...defs }; pk = "id"; }
          const ts = opciones.timestamps !== false;
          if(ts){
            if(opciones.createdAt !== false) defs[typeof opciones.createdAt === "string" ? opciones.createdAt : "createdAt"] = { type: DataTypes.DATE, auto: true };
            if(opciones.updatedAt !== false) defs[typeof opciones.updatedAt === "string" ? opciones.updatedAt : "updatedAt"] = { type: DataTypes.DATE, auto: true };
          }
          M._attrs = defs;
          M._pk = pk;
          M._ts = ts;
          M._filas = [];
          M._sig = 1;
          M.modelName = opciones.modelName || M.name;
          M.tableName = opciones.tableName || M.modelName + "s";
          M.sequelize = opciones.sequelize;
          M.rawAttributes = defs;
          if(opciones.sequelize) opciones.sequelize.models[M.modelName] = M;
          return M;
        }
        static getTableName(){ return this.tableName; }
        static _revisar(){ if(!this._attrs) throw new Error(`El modelo ${this.name} no está inicializado: usá sequelize.define(...) o ${this.name}.init(...)`); }
        static _cumple(fila, where){
          if(!where) return true;
          if(typeof where !== "object") throw new DatabaseError("where tiene que ser un objeto: { campo: valor }");
          return Reflect.ownKeys(where).every(k => {
            const v = where[k];
            if(typeof k === "symbol"){
              const op = NOMBRE_OP.get(k);
              const lista = Array.isArray(v) ? v : Object.entries(v || {}).map(([a, b]) => ({ [a]: b }));
              if(op === "or") return lista.some(w => this._cumple(fila, w));
              if(op === "and") return lista.every(w => this._cumple(fila, w));
              if(op === "not") return !this._cumple(fila, v);
              return true;
            }
            if(!(k in this._attrs)) throw new DatabaseError(`SQLITE_ERROR: no such column: ${this.tableName}.${k} (el modelo ${this.modelName} no tiene "${k}")`);
            return condicion(fila[k], v, k);
          });
        }
        static _validar(valores, solo){
          const errores = [];
          for(const [k, d] of Object.entries(this._attrs)){
            if(solo && !(k in solo)) continue;
            const v = valores[k];
            if(v === null || v === undefined){
              if(d.allowNull === false && !d.autoIncrement && !d.auto) errores.push({ message: `notNull Violation: ${this.modelName}.${k} cannot be null`, path: k, type: "notNull Violation" });
              continue;
            }
            const t = claveTipo(d.type);
            if(ENTEROS.has(t) && !(ES_NUM(v) && Number.isInteger(Number(v)))) errores.push({ message: `"${v}" is not a valid integer (${this.modelName}.${k})`, path: k });
            if(REALES.has(t) && !ES_NUM(v)) errores.push({ message: `"${v}" is not a valid number (${this.modelName}.${k})`, path: k });
            if(t === "STRING" && d.type && d.type.args && d.type.args[0] && String(v).length > d.type.args[0]) errores.push({ message: `${this.modelName}.${k}: el texto supera los ${d.type.args[0]} caracteres`, path: k });
            const val = d.validate || {};
            const largo = String(v).length;
            if(val.len){ const [a, b] = Array.isArray(val.len) ? val.len : val.len.args || [0, Infinity]; if(largo < a || largo > (b ?? Infinity)) errores.push({ message: val.len.msg || `Validation len on ${k} failed`, path: k }); }
            if(val.notEmpty && String(v).trim() === "") errores.push({ message: val.notEmpty.msg || `Validation notEmpty on ${k} failed`, path: k });
            const lim = x => typeof x === "object" ? x.args : x;
            if(val.min !== undefined && Number(v) < lim(val.min)) errores.push({ message: val.min.msg || `Validation min on ${k} failed`, path: k });
            if(val.max !== undefined && Number(v) > lim(val.max)) errores.push({ message: val.max.msg || `Validation max on ${k} failed`, path: k });
            if(val.isIn){ const ops = (Array.isArray(val.isIn) ? val.isIn : val.isIn.args || [])[0] || []; if(!ops.map(String).includes(String(v))) errores.push({ message: val.isIn.msg || `Validation isIn on ${k} failed`, path: k }); }
            if(val.isEmail && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(String(v))) errores.push({ message: val.isEmail.msg || `Validation isEmail on ${k} failed`, path: k });
            if(d.unique && this._filas.some(f => igual(f[k], v) && (!valores[this._pk] || !igual(f[this._pk], valores[this._pk])))) throw new UniqueConstraintError(k);
          }
          if(errores.length) throw new ValidationError(errores);
        }
        static _armar(fila, opciones = {}){
          let datos = { ...fila };
          const at = opciones.attributes;
          if(Array.isArray(at)) datos = Object.fromEntries(at.map(a => Array.isArray(a) ? [a[1], fila[a[0]]] : [a, fila[a]]));
          else if(at && at.exclude) at.exclude.forEach(k => delete datos[k]);
          if(opciones.raw) return datos;
          const ins = new this(datos, true);
          ins._previo = fila;
          return ins;
        }
        static _ordenar(filas, order){
          if(!order) return filas;
          const crit = (Array.isArray(order) ? order : [order]).map(o => Array.isArray(o) ? [o[0], String(o[1] || "ASC").toUpperCase()] : typeof o === "string" ? [o, "ASC"] : null).filter(Boolean);
          crit.forEach(([c]) => { if(typeof c !== "string" || !(c in this._attrs)) throw new DatabaseError(`SQLITE_ERROR: no such column: ${c} (en order)`); });
          return filas.slice().sort((a, b) => { for(const [c, d] of crit){ const r = comparar(a[c], b[c]); if(r) return d === "DESC" ? -r : r; } return 0; });
        }
        static async findAll(opciones = {}){
          this._revisar();
          let filas = this._filas.filter(f => this._cumple(f, opciones.where));
          filas = this._ordenar(filas, opciones.order);
          if(opciones.offset) filas = filas.slice(Number(opciones.offset));
          if(opciones.limit != null) filas = filas.slice(0, Number(opciones.limit));
          return filas.map(f => this._armar(f, opciones));
        }
        static async findOne(opciones = {}){ return (await this.findAll({ ...opciones, limit: 1 }))[0] || null; }
        static async findByPk(id, opciones = {}){ this._revisar(); if(id === undefined || id === null) return null; return this.findOne({ ...opciones, where: { [this._pk]: id } }); }
        static async findAndCountAll(opciones = {}){ const todas = await this.findAll({ ...opciones, limit: undefined, offset: undefined }); return { count: todas.length, rows: await this.findAll(opciones) }; }
        static async count(opciones = {}){ this._revisar(); return this._filas.filter(f => this._cumple(f, opciones.where)).length; }
        static async max(c, o = {}){ const v = this._filas.filter(f => this._cumple(f, o.where)).map(f => f[c]).filter(x => x != null); return v.length ? v.reduce((a, b) => comparar(a, b) >= 0 ? a : b) : null; }
        static async min(c, o = {}){ const v = this._filas.filter(f => this._cumple(f, o.where)).map(f => f[c]).filter(x => x != null); return v.length ? v.reduce((a, b) => comparar(a, b) <= 0 ? a : b) : null; }
        static async sum(c, o = {}){ return this._filas.filter(f => this._cumple(f, o.where)).reduce((s, f) => s + (Number(f[c]) || 0), 0); }
        static _insertar(valores){
          this._revisar();
          const fila = {};
          for(const [k, d] of Object.entries(this._attrs)){
            let v = valores[k];
            if(v === undefined && d.defaultValue !== undefined) v = typeof d.defaultValue === "function" && !d.defaultValue.key ? d.defaultValue() : d.defaultValue && d.defaultValue.key === "NOW" ? new Date() : d.defaultValue;
            fila[k] = v === undefined ? null : convertir(d.type, v);
          }
          if(fila[this._pk] == null && this._attrs[this._pk].autoIncrement !== false && ENTEROS.has(claveTipo(this._attrs[this._pk].type))) fila[this._pk] = this._sig;
          this._validar(fila);
          if(fila[this._pk] != null && this._filas.some(f => igual(f[this._pk], fila[this._pk]))) throw new UniqueConstraintError(this._pk);
          if(this._ts){ const ahora = new Date(); for(const [k, d] of Object.entries(this._attrs)) if(d.auto) fila[k] = ahora; }
          if(ES_NUM(fila[this._pk])) this._sig = Math.max(this._sig, Number(fila[this._pk]) + 1);
          this._filas.push(fila);
          return fila;
        }
        static async create(valores = {}, opciones = {}){
          const ok = opciones.fields ? Object.fromEntries(opciones.fields.map(f => [f, valores[f]])) : valores;
          return this._armar(this._insertar(ok || {}));
        }
        static async bulkCreate(lista = []){ this._revisar(); return lista.map(v => this._armar(this._insertar(v))); }
        static async update(valores = {}, opciones = {}){
          this._revisar();
          if(!opciones.where) throw new Error("Missing where attribute in the options parameter (Model.update necesita { where: {...} })");
          const filas = this._filas.filter(f => this._cumple(f, opciones.where));
          const cambios = {};
          for(const [k, v] of Object.entries(valores || {})) if(k in this._attrs && k !== this._pk && v !== undefined) cambios[k] = convertir(this._attrs[k].type, v);
          filas.forEach(f => { this._validar({ ...f, ...cambios }, cambios); });
          filas.forEach(f => { Object.assign(f, cambios); if(this._ts && "updatedAt" in this._attrs) f.updatedAt = new Date(); });
          return [filas.length];
        }
        static async destroy(opciones = {}){
          this._revisar();
          if(!opciones.where && !opciones.truncate) throw new Error("Missing where or truncate attribute in the options parameter of model.destroy.");
          const antes = this._filas.length;
          this._filas = opciones.truncate ? [] : this._filas.filter(f => !this._cumple(f, opciones.where));
          return antes - this._filas.length;
        }
        static async truncate(){ this._revisar(); this._filas = []; this._sig = 1; }
        static async sync(o = {}){ this._revisar(); if(o.force){ this._filas = []; this._sig = 1; } return this; }
        static async drop(){ this._filas = []; this._sig = 1; }
        static hasMany(){ return this; } static belongsTo(){ return this; } static hasOne(){ return this; } static belongsToMany(){ return this; }
        get(k, o){ if(typeof k === "string") return this.dataValues[k]; return { ...this.dataValues }; }
        set(k, v){ if(typeof k === "object") Object.assign(this.dataValues, k); else this.dataValues[k] = v; return this; }
        toJSON(){ return { ...this.dataValues }; }
        async save(){
          const M = this.constructor;
          if(this.isNewRecord || !this._previo){
            const fila = M._insertar(this.dataValues);
            this._previo = fila; this.isNewRecord = false; Object.assign(this.dataValues, fila);
            return this;
          }
          const cambios = {};
          for(const k of Object.keys(M._attrs)) if(k in this.dataValues && k !== M._pk) cambios[k] = convertir(M._attrs[k].type, this.dataValues[k]);
          M._validar({ ...this._previo, ...cambios }, cambios);
          Object.assign(this._previo, cambios);
          if(M._ts && "updatedAt" in M._attrs) this._previo.updatedAt = new Date();
          Object.assign(this.dataValues, this._previo);
          return this;
        }
        async update(valores = {}){
          const M = this.constructor;
          for(const [k, v] of Object.entries(valores || {})) if(k in M._attrs && v !== undefined) this.dataValues[k] = v;
          return this.save();
        }
        async destroy(){ const M = this.constructor; M._filas = M._filas.filter(f => f !== this._previo); return this; }
        async reload(){ if(this._previo) Object.assign(this.dataValues, this._previo); return this; }
      }

      class Sequelize {
        constructor(...args){
          this.models = {};
          this.options = (args.find(a => a && typeof a === "object") || {});
        }
        define(nombre, attrs, opciones = {}){
          const M = { [nombre]: class extends Model {} }[nombre];
          return M.init(attrs, { ...opciones, modelName: nombre, sequelize: this });
        }
        model(n){ return this.models[n]; }
        isDefined(n){ return !!this.models[n]; }
        async authenticate(){ return true; }
        async sync(o = {}){ for(const M of Object.values(this.models)) await M.sync(o); return this; }
        async close(){ return true; }
        async drop(){ for(const M of Object.values(this.models)) await M.drop(); }
        async query(){ throw new DatabaseError("sequelize.query (SQL a mano) no está en la práctica del navegador: usá los métodos del modelo (findAll, create, update…)"); }
        async transaction(fn){ const t = { commit: async () => {}, rollback: async () => {} }; return fn ? fn(t) : t; }
        getDialect(){ return "sqlite"; }
      }
      Object.assign(Sequelize, DataTypes, { Sequelize, DataTypes, Op, Model, ValidationError, UniqueConstraintError, DatabaseError,
        fn: (...a) => ({ fn: a }), col: c => ({ col: c }), literal: l => ({ literal: l }), where: (a, b) => ({ [a]: b }) });
      Sequelize.prototype.Op = Op;
      return Sequelize;
    }

    /* ================= Express chico ================= */
    const TEXTO_STATUS = { 200: "OK", 201: "Created", 204: "No Content", 400: "Bad Request", 401: "Unauthorized", 403: "Forbidden", 404: "Not Found", 409: "Conflict", 500: "Internal Server Error" };
    function patron(ruta){
      if(ruta instanceof RegExp) return { re: ruta, claves: [] };
      const claves = [];
      const re = String(ruta).replace(/\/+$/, "").replace(/[.+?^${}()|[\]\\]/g, "\\$&").replace(/\\\?/g, "?")
        .replace(/\/:(\w+)(\\\?)?/g, (_, k, opc) => { claves.push(k); return opc ? "(?:/([^/]+))?" : "/([^/]+)"; })
        .replace(/\*/g, ".*");
      return { re: new RegExp("^" + re + "/?$", "i"), claves };
    }
    function crearExpress(apps){
      function crearRouter(){
        const capas = [];
        const router = (req, res, next) => despachar(req, res, next);
        router.__router = true;
        router.use = (...args) => {
          let ruta = "/";
          if(typeof args[0] === "string" || args[0] instanceof RegExp) ruta = args.shift();
          const fns = args.flat();
          if(!fns.length) throw new TypeError("app.use() requires a middleware function");
          fns.forEach(fn => {
            if(typeof fn !== "function") throw new TypeError(`app.use() requires a middleware function but got a ${fn === null ? "null" : typeof fn}${fn && typeof fn === "object" ? " (¿exportaste el router con module.exports = router?)" : ""}`);
            capas.push({ uso: true, pre: ruta === "/" ? "" : String(ruta).replace(/\/+$/, ""), fn });
          });
          return router;
        };
        ["get", "post", "put", "delete", "patch", "all"].forEach(m => {
          router[m] = (ruta, ...fns) => {
            if(m === "get" && fns.length === 0 && typeof ruta === "string" && router.__ajustes) return router.__ajustes[ruta];
            fns = fns.flat();
            if(typeof ruta !== "string" && !(ruta instanceof RegExp)) throw new TypeError(`router.${m}(): la ruta tiene que ser un texto como '/api/autos/:id'`);
            fns.forEach(fn => { if(typeof fn !== "function") throw new TypeError(`Route.${m}() requires a callback function but got a [object ${fn === undefined ? "Undefined" : typeof fn}]${fn === undefined ? " (¿la función del controlador está bien exportada e importada?)" : ""}`); });
            const { re, claves } = patron(ruta);
            fns.forEach(fn => capas.push({ metodo: m.toUpperCase(), re, claves, fn, ruta }));
            return router;
          };
        });
        router.route = ruta => { const o = {}; ["get", "post", "put", "delete", "patch", "all"].forEach(m => { o[m] = (...f) => { router[m](ruta, ...f); return o; }; }); return o; };
        router.param = () => router;
        function despachar(req, res, salir){
          let i = 0;
          const next = err => {
            if(err === "route" || err === "router") err = undefined;
            while(i < capas.length){
              if(res.headersSent) return;
              const c = capas[i++];
              if(c.uso){
                if(c.pre && !(req.path.toLowerCase() === c.pre.toLowerCase() || req.path.toLowerCase().startsWith(c.pre.toLowerCase() + "/"))) continue;
                if(c.fn.__router){
                  if(err) continue;
                  const p0 = req.path, b0 = req.baseUrl;
                  req.path = req.path.slice(c.pre.length) || "/"; req.baseUrl = b0 + c.pre;
                  return c.fn(req, res, e => { req.path = p0; req.baseUrl = b0; next(e); });
                }
                const deError = c.fn.length === 4;
                if(!!err !== deError) continue;
                return llamar(c.fn, err);
              }
              if(err) continue;
              if(c.metodo !== "ALL" && c.metodo !== req.method) continue;
              const m = c.re.exec(req.path);
              if(!m) continue;
              req.params = Object.fromEntries(c.claves.map((k, j) => [k, m[j + 1] === undefined ? undefined : decodeURIComponent(m[j + 1])]));
              req.route = { path: c.ruta };
              return llamar(c.fn);
            }
            salir(err);
          };
          const llamar = (fn, err) => {
            try {
              const r = err ? fn(err, req, res, next) : fn(req, res, next);
              if(r && typeof r.then === "function") r.then(null, e => next(e || new Error("Promesa rechazada")));
            } catch(e){ next(e); }
          };
          next();
        }
        return router;
      }
      function express(){
        const app = crearRouter();
        app.__ajustes = {};
        app.locals = {};
        app.set = (k, v) => { app.__ajustes[k] = v; return app; };
        app.enable = k => app.set(k, true); app.disable = k => app.set(k, false);
        app.listen = (...args) => {
          const puerto = args.find(a => typeof a === "number" || (typeof a === "string" && ES_NUM(a)));
          const cb = args.find(a => typeof a === "function");
          app.__escucha = puerto ?? 3000;
          apps.escuchando = app;
          if(cb) setTimeout(() => { try { cb(); } catch(e){ apps.error(e); } }, 0);
          return { close: f => f && f(), address: () => ({ port: app.__escucha }), on: () => {} };
        };
        apps.push(app);
        return app;
      }
      express.Router = () => crearRouter();
      express.json = () => function jsonParser(req, res, next){
        if(req.__crudo !== undefined && /json/i.test(req.headers["content-type"] || "")){
          try { req.body = req.__crudo === "" ? {} : JSON.parse(req.__crudo); }
          catch(e){ const err = new SyntaxError(`Unexpected token in JSON: ${e.message}`); err.status = 400; return next(err); }
        } else if(req.body === undefined) req.body = {};
        next();
      };
      express.urlencoded = () => (req, res, next) => { if(req.body === undefined) req.body = {}; next(); };
      express.static = () => (req, res, next) => next();
      express.text = () => (req, res, next) => { if(req.__crudo !== undefined) req.body = req.__crudo; next(); };
      return express;
    }
    const cors = () => function corsMiddleware(req, res, next){ res.setHeader("Access-Control-Allow-Origin", "*"); next(); };

    function crearReq(p){
      const u = new URL(p.url, "http://localhost");
      const query = {};
      u.searchParams.forEach((v, k) => { query[k] = k in query ? [].concat(query[k], v) : v; });
      const headers = Object.fromEntries(Object.entries(p.headers || {}).map(([k, v]) => [k.toLowerCase(), v]));
      const tieneCuerpo = p.body !== undefined;
      if(tieneCuerpo && !headers["content-type"]) headers["content-type"] = "application/json";
      return {
        method: (p.metodo || "GET").toUpperCase(), url: u.pathname + u.search, originalUrl: u.pathname + u.search, path: decodeURI(u.pathname), baseUrl: "",
        query, params: {}, headers, body: undefined, __crudo: tieneCuerpo ? (typeof p.body === "string" ? p.body : JSON.stringify(p.body)) : undefined,
        get: h => headers[String(h).toLowerCase()], header: h => headers[String(h).toLowerCase()], ip: "127.0.0.1", protocol: "http", hostname: "localhost", cookies: {}
      };
    }
    function crearRes(alTerminar){
      const res = { statusCode: 200, headersSent: false, locals: {}, _headers: {} };
      const terminar = cuerpo => {
        if(res.headersSent){ const e = new Error("Cannot set headers after they are sent to the client (se respondió dos veces: ¿falta un return después de res.status(...).json(...)?)"); e.code = "ERR_HTTP_HEADERS_SENT"; throw e; }
        res.headersSent = true; res.finished = true;
        alTerminar({ status: res.statusCode, texto: cuerpo, tipo: res._headers["content-type"] || "" });
      };
      res.status = c => { res.statusCode = Number(c); return res; };
      res.setHeader = (k, v) => { res._headers[String(k).toLowerCase()] = v; return res; };
      res.set = res.header = (k, v) => { if(typeof k === "object") Object.entries(k).forEach(([a, b]) => res.setHeader(a, b)); else res.setHeader(k, v); return res; };
      res.get = k => res._headers[String(k).toLowerCase()];
      res.type = t => res.setHeader("content-type", t);
      res.json = obj => { res.setHeader("content-type", "application/json"); terminar(obj === undefined ? "" : JSON.stringify(obj)); return res; };
      res.send = x => {
        if(x !== null && typeof x === "object" && !(x instanceof Uint8Array)) return res.json(x);
        if(typeof x === "number"){ res.statusCode = x; x = TEXTO_STATUS[x] || String(x); }
        if(!res._headers["content-type"]) res.setHeader("content-type", "text/html");
        terminar(x == null ? "" : String(x)); return res;
      };
      res.sendStatus = c => { res.statusCode = Number(c); res.setHeader("content-type", "text/plain"); terminar(c === 204 ? "" : TEXTO_STATUS[c] || String(c)); return res; };
      res.end = x => { terminar(x == null ? "" : String(x)); return res; };
      res.redirect = (a, b) => { res.statusCode = typeof a === "number" ? a : 302; res.setHeader("location", typeof a === "number" ? b : a); terminar(""); return res; };
      res.sendFile = () => { res.statusCode = 200; terminar(""); return res; };
      return res;
    }

    /* ================= Módulos (require / import) ================= */
    // import/export → require/module.exports, sin mover líneas (así los errores marcan la línea de verdad)
    function aCommonJS(codigo){
      if(!/^\s*(import|export)\b/m.test(codigo)) return codigo;
      const exportados = [];
      const lista = s => s.split(",").map(x => x.trim()).filter(Boolean).map(x => x.replace(/\s+as\s+/, ": ")).join(", ");
      let c = codigo
        .replace(/^(\s*)import\s+(\w+)\s*,\s*\{([^}]*)\}\s*from\s*(['"][^'"]+['"])\s*;?/gm, (_, s, d, l, m) => `${s}const ${d} = __def(require(${m})), { ${lista(l)} } = require(${m});`)
        .replace(/^(\s*)import\s+\*\s+as\s+(\w+)\s+from\s*(['"][^'"]+['"])\s*;?/gm, (_, s, n, m) => `${s}const ${n} = require(${m});`)
        .replace(/^(\s*)import\s+\{([^}]*)\}\s*from\s*(['"][^'"]+['"])\s*;?/gm, (_, s, l, m) => `${s}const { ${lista(l)} } = require(${m});`)
        .replace(/^(\s*)import\s+(\w+)\s+from\s*(['"][^'"]+['"])\s*;?/gm, (_, s, n, m) => `${s}const ${n} = __def(require(${m}));`)
        .replace(/^(\s*)import\s*(['"][^'"]+['"])\s*;?/gm, (_, s, m) => `${s}require(${m});`)
        .replace(/^(\s*)export\s+default\s+/gm, (_, s) => `${s}exports.default = `)
        .replace(/^(\s*)export\s+(async\s+function|function\*?|class|const|let|var)\s+(\w+)/gm, (_, s, k, n) => { exportados.push(n); return `${s}${k} ${n}`; })
        .replace(/^(\s*)export\s*\{([^}]*)\}\s*(from\s*(['"][^'"]+['"]))?\s*;?/gm, (_, s, l, f, m) => {
          const partes = l.split(",").map(x => x.trim()).filter(Boolean).map(x => { const [a, b] = x.split(/\s+as\s+/); return [a, b || a]; });
          return m ? `${s}Object.assign(exports, (r => ({ ${partes.map(([a, b]) => `${b}: r.${a}`).join(", ")} }))(require(${m})));` : `${s}Object.assign(exports, { ${partes.map(([a, b]) => `${b}: ${a}`).join(", ")} });`;
        });
      return `Object.defineProperty(exports, "__esModule", { value: true }); ${c}\n;${exportados.map(n => `exports.${n} = ${n};`).join(" ")}`;
    }

    /* ================= Correr ================= */
    async function correr(archivos, principal, pedidos, opciones = {}){
      const log = [], apps = [], respuestas = [];
      let error = null;
      const anotar = (tipoLog, args) => { if(log.length < 300) log.push({ tipo: tipoLog, texto: args.map(fmt).join(" ") }); };
      const consola = { log: (...a) => anotar("log", a), info: (...a) => anotar("log", a), warn: (...a) => anotar("warn", a), error: (...a) => anotar("error", a), table: (...a) => anotar("log", a), debug: () => {} };
      const ubicar = e => {
        const st = String(e && e.stack || "");
        const m = /(?:\(|at |@)([\w./-]+\.(?:js|cjs|mjs)):(\d+):(\d+)/.exec(st.split("\n").find(l => Object.keys(archivos).some(a => l.includes(a + ":"))) || "");
        if(m && m[1] in archivos) return { archivo: m[1], linea: Number(m[2]) - 2 };
        return e && e.archivo ? { archivo: e.archivo } : null;
      };
      apps.error = e => { if(!error) error = { msg: `${e && e.name || "Error"}: ${e && e.message || e}`, ...(ubicar(e) || {}) }; };
      const proceso = { env: { NODE_ENV: "development", ...(opciones.env || {}) }, argv: ["node", principal], exit: c => { const e = new Error(`process.exit(${c ?? 0})`); e.salida = true; throw e; }, on: () => {}, cwd: () => "/", platform: "linux", version: "v22.0.0" };
      const Sequelize = crearSequelize();
      const express = crearExpress(apps);
      const PAQUETES = {
        express, cors, sequelize: Sequelize, dotenv: { config: () => ({ parsed: {} }) }, "dotenv/config": {}, sqlite3: { verbose: () => ({}) },
        nodemon: {}, path: { join: (...a) => a.join("/").replace(/\/+/g, "/"), resolve: (...a) => a.join("/").replace(/\/+/g, "/"), dirname: p => p.split("/").slice(0, -1).join("/") || ".", basename: p => p.split("/").pop() },
        url: { fileURLToPath: u => String(u).replace(/^file:\/\//, "") }, morgan: () => (req, res, next) => next()
      };
      const cache = {};
      const resolver = (desde, pedido) => {
        const base = desde.split("/").slice(0, -1);
        for(const p of pedido.split("/")){ if(p === "..") base.pop(); else if(p && p !== ".") base.push(p); }
        const r = base.join("/");
        return [r, r + ".js", r + ".cjs", r + ".mjs", r + ".json", r + "/index.js"].find(x => x in archivos);
      };
      const requerir = (desde, pedido) => {
        if(Object.prototype.hasOwnProperty.call(PAQUETES, pedido)) return PAQUETES[pedido];
        if(pedido.startsWith("node:")) return PAQUETES[pedido.slice(5)] || {};
        if(!pedido.startsWith(".") && !pedido.startsWith("/")) throw new Error(`Cannot find module '${pedido}' (en la práctica del navegador están express, sequelize, cors y dotenv)`);
        const nombre = resolver(desde, pedido);
        if(!nombre) throw new Error(`Cannot find module '${pedido}' (pedido desde ${desde}): revisá la ruta relativa (./ o ../) y el nombre del archivo`);
        if(cache[nombre]) return cache[nombre].exports;
        const modulo = { exports: {} };
        cache[nombre] = modulo;
        if(nombre.endsWith(".json")){ modulo.exports = JSON.parse(archivos[nombre]); return modulo.exports; }
        let fn;
        try {
          fn = new Function("require", "module", "exports", "__filename", "__dirname", "console", "process", "__def", "setTimeout", "setInterval",
            aCommonJS(archivos[nombre]) + `\n//# sourceURL=${nombre}`);
        } catch(e){ if(e && typeof e === "object") e.archivo = nombre; throw e; }
        fn(p => requerir(nombre, p), modulo, modulo.exports, nombre, nombre.split("/").slice(0, -1).join("/") || ".", consola, proceso,
          m => m && m.__esModule ? m.default : m, (f, ms, ...a) => setTimeout(f, Math.min(ms || 0, 50), ...a), () => 0);
        return modulo.exports;
      };
      const esperar = ms => new Promise(r => setTimeout(r, ms));
      const fallo = e => { if(!(e && e.salida)) apps.error(e); };
      const rechazos = ev => { fallo(ev.reason); if(ev.preventDefault) ev.preventDefault(); };
      if(typeof self !== "undefined" && self.addEventListener) self.addEventListener("unhandledrejection", rechazos);
      try {
        if(!(principal in archivos)) throw new Error(`No está el archivo principal ${principal}`);
        requerir("", "./" + principal);
      } catch(e){ fallo(e); }
      // Espera a que el servidor quede escuchando (la base se crea antes, con promesas)
      for(let t = 0; t < 150 && !apps.escuchando && !error; t++) await esperar(10);
      for(let t = 0; t < 5; t++) await esperar(0);
      const app = apps.escuchando;
      if(!app && !error) error = { msg: apps.length ? "El servidor no quedó escuchando: falta app.listen(PUERTO, ...) (o no se llega a ejecutar)" : "No se creó ninguna app de Express: falta const app = express()" };
      if(app && !(error && opciones.cortarConError)){
        for(const p of pedidos || []){
          const req = crearReq(p);
          let fin;
          const listo = new Promise(r => { fin = r; });
          const res = crearRes(fin);
          const r = { metodo: req.method, url: p.url };
          try {
            app(req, res, err => {
              if(res.headersSent){ if(err){ consola.error(`${err.name || "Error"}: ${err.message}`); apps.error(err); } return; }
              if(err){
                consola.error(`${err.name || "Error"}: ${err.message}`);
                apps.error(err);
                res.status(err.status || err.statusCode || 500); res.setHeader("content-type", "text/html");
                try { res.send(`${err.name || "Error"}: ${err.message}`); } catch(e){}
              } else { res.status(404); try { res.send(`Cannot ${req.method} ${req.path}`); } catch(e){} }
            });
          } catch(e){ fallo(e); }
          const out = await Promise.race([listo, esperar(1500).then(() => null)]);
          if(!out){ r.error = "No respondió: ningún res.json / res.send / res.sendStatus llegó a ejecutarse (¿falta un await o una respuesta en algún camino?)"; respuestas.push(r); continue; }
          r.status = out.status; r.texto = out.texto;
          try { r.cuerpo = out.texto === "" ? undefined : JSON.parse(out.texto); } catch(e){ r.cuerpo = out.texto; }
          respuestas.push(r);
          await esperar(0);
        }
      }
      if(typeof self !== "undefined" && self.removeEventListener) self.removeEventListener("unhandledrejection", rechazos);
      return { log, error, escucha: app ? app.__escucha : null, respuestas };
    }
    return { correr, aCommonJS };
  }

  // En el navegador: cada corrida va en un Worker nuevo (si el código se cuelga, se corta a los 8 s)
  if(typeof window !== "undefined"){
    const fuente = `const MOTOR = (${motor.toString()})();
      self.onmessage = async e => { const { archivos, principal, pedidos, opciones } = e.data;
        try { self.postMessage(await MOTOR.correr(archivos, principal, pedidos, opciones)); }
        catch(err){ self.postMessage({ log: [], respuestas: [], error: { msg: String(err && err.message || err) } }); } };`;
    let url = null;
    const M = motor();
    const lineaSintaxis = codigo => new Promise(ok => {
      const u = URL.createObjectURL(new Blob([`(function(require, module, exports){\n${M.aCommonJS(codigo)}\n})`], { type: "text/javascript" }));
      const w = new Worker(u);
      const fin = l => { clearTimeout(c); w.terminate(); URL.revokeObjectURL(u); ok(l); };
      const c = setTimeout(() => fin(null), 3000);
      w.onerror = e => { e.preventDefault(); fin(e.lineno ? e.lineno - 1 : null); };
      w.onmessage = () => fin(null);
      w.postMessage(0);
      setTimeout(() => fin(null), 1500);
    });
    window.MiniNode = {
      correr(archivos, principal, pedidos, opciones = {}){
        url = url || URL.createObjectURL(new Blob([fuente], { type: "text/javascript" }));
        return new Promise(ok => {
          const w = new Worker(url);
          const corte = setTimeout(() => { w.terminate(); ok({ log: [], respuestas: [], error: { msg: "Tu código tardó demasiado (más de 8 segundos): ¿hay un bucle que no termina?" } }); }, 8000);
          w.onmessage = async e => {
            clearTimeout(corte); w.terminate();
            const r = e.data;
            if(r.error && /^SyntaxError/.test(r.error.msg) && r.error.archivo && !r.error.linea) r.error.linea = await lineaSintaxis(archivos[r.error.archivo] || "");
            ok(r);
          };
          w.onerror = e => { clearTimeout(corte); w.terminate(); ok({ log: [], respuestas: [], error: { msg: e.message || "Error al correr" } }); e.preventDefault(); };
          w.postMessage({ archivos, principal, pedidos, opciones });
        });
      }
    };
  } else if(typeof module !== "undefined"){
    module.exports = motor();
  }
})();
