# 有限强度的中性端面增强与平板压强

取三维最近邻 XY 自旋，固定 $0<\beta<\infty$。沿用[平板的记号](../../large-charge/slab.md)，$n\ge3$ 是两固定端层的距离，$s_n$ 是单位面积扭转曲率，$d_n$ 是扣除首本征向量和体压强的剩余压强，$\Pi_n=d_n-d_{n+1}$。以下把指定端角的条件换成完全无场的有限强度铁磁增强。

## 端面图与结论

只保留第 $1,\ldots,n-1$ 层，所有边界自由。横向边长 $q l$，$l,q$ 为正整数，面积 $M=q^2l^2$。在层 $1$ 或 $n-1$ 作如下操作 $U$。

* 把层分成 $q\times q$ 个边长 $l$ 的方块。每行另加 $q+1$ 个圆自旋 $g_0,\ldots,g_q$，各行各端分别取新点。
* 第 $i$ 块的每个自旋分别与 $g_{i-1},g_i$ 加一条强度 $\beta/2$ 的边，$1\le i\le q$。新增自旋均按概率 Haar 测度积分。

若将所有新增自旋固定为零角，则记操作为 $P$。无操作记为 $f$。两端操作为 $A,B$ 时的配分函数记为 $Z_{AB}$，定义
$$
 D(A,B)=\log\frac{Z_{AB} Z_{ff}}{Z_{Af}Z_{fB}},\qquad
 b_{n,l}=\lim_{q\to\infty}\frac{D(U,U)}{M},\qquad
 c_n=\lim_{q\to\infty}\frac{D(P,P)}{M}.
$$
固定 $n,l$ 时极限存在。事实上按方块行列切分矩形，切口上每个方块只需删除 $O(n l)$ 条原边，并将一侧至多 $O(l^2)$ 条新增边移到独立的新点。这给出沿切口长度的对数代价界，平铺并令小矩形边长趋于无穷即得。$P$ 是端层每点加同一强度 $\beta$ 的纵场，故 $c_n$ 与 $l$ 无关。

有
$$
\boxed{\quad 0\le b_{n,l}\le c_n\le 2\log(2)s_n,\qquad
 d_n\le c_n\le b_{n,l}+C_\beta/l^2 .\quad}                         \tag{1}
$$
特别地，若 $\rho=0$，则
$$
 \sup_n n^3\Pi_n<\infty
 \quad\Longleftrightarrow\quad
 \sup_{n\ge3}n^2 b_{n,n}<\infty .
$$
这是因为 $d_n$ 非负且 $\Pi_n$ 非负递减，故 $d_n=O(n^{-2})$ 推出 $\Pi_n=O(n^{-3})$。反向用[平板判据](../../large-charge/slab.md)的 $\sup_n n^2s_n<\infty$ 及 (1)。[刚度起点](../../continuity/onset.md)给出适用的无磁化温区。更一般地，若 $n^2 d_n$ 沿某列发散，且 $l=l(n)$ 满足 $l^2 d_n\to\infty$，则这列上 $b_{n,l}\ge(1-o(1))d_n$。

## 自由端与首向量

在有限截面令 $K$ 为两端横边各计半权的转移核，$w(x)=\exp(U_0(x)/2)$，$U_0$ 为一层横向边指数。设 $\lambda,\psi$ 是首本征值与正单位首向量，$F_k=(K^k w)(\mathbf0)$，$a=\langle w,\psi\rangle$。分别补入固定端层的常数因子，得到
$$
 D(P,P)=\log\frac{K^n(\mathbf0,\mathbf0)\,\langle w,K^{n-2}w\rangle}{F_{n-1}^2}.
$$
正谱给出 $\langle w,K^{n-2} w\rangle\ge\lambda^{n-2}a^2$。还有
$$
 F_k\le \lambda^k\psi(\mathbf0)a\qquad(k\ge1).
$$
为证此式，$F_{k+1}/F_k$ 是左端固定、右端自由的柱中对末层函数 $L(x)=(Kw)(x)/w(x)$ 的期望。该函数把一整新层积分掉，故有绝对可和的非负 Fourier 系数，且是实偶函数。把左端向外延长任意有限长度并在远端固定，再将原左端层加纵场锁住，按 Ginibre 余弦正关联，$L$ 的期望不减。锁住后远端消去，故 $F_{k+1}/F_k$ 随 $k$ 不增。由首谱展开它趋于 $\lambda$，而 $F_k/\lambda^k$ 趋于 $\psi(\mathbf0)a$，即得所需上界。代回并取横向极限得到 $d_n\le c_n$。上界 $c_n\le 2\log(2)s_n$ 直接由[相对角估计](../../lee/phase/angle.md)应用于两端纵场得到。

## 逐个固定新增自旋

Ginibre 正关联给出 $D(U,U)\ge0$。先将左端从 $U$ 改为 $P$，再对右端作同样改变。每一端都逐行按 $g_0,g_1,\ldots,g_q$ 的顺序锁定。每一步对 $D$ 的改变量是两次锁定成本之差，一次有对端操作，另一次对端为 $f$。

记待锁点的角固定在 $\varphi$ 时配分函数与固定在零时之比为 $p(\varphi)$，令 $t=-(\log p)''(0)$。锁定成本为 $-\log\int p(\varphi)\,d\varphi/(2\pi)$。有对端操作时相对角代价逐角不减，这是[相位 Rayleigh 比较](../../lee/phase/rayleigh.md)对增加对端边的应用，未用的新增点可先作独立点。故每一步改变量非负。

同时锁定成本等于 $\tfrac12\log(1+t)+O(1)$，常数绝对。事实上[相对角乘积](../../lee/phase/angle.md)给出 $p(\varphi)\le\exp[-t(1-\cos\varphi)]$。反向在 $|\varphi|\le(1+t)^{-1/2}$ 上用 $p(\varphi)\ge 1-t\varphi^2/2$，它来自非负 Fourier 系数及二阶矩。合并积分即得估计。

两种背景下直接二阶微分都给 $t\le\beta l^2$，因为待锁点的总入射耦合至多为此数，得分方差被减去。对于 $i\ge1$，仅保留 $g_i$ 经第 $i$ 块各点到已锁 $g_{i-1}$ 的 $l^2$ 条二步链，由 Rayleigh 单调性得
$$
 t\ge l^2\frac{\beta I_1(\beta)}{4 I_0(\beta)}.
$$
一条链的角配分函数为 $I_0(\beta\cos(\varphi/2))$，这给出所写的常数。因此每个 $i\ge1$ 的锁定成本之差至多为 $C_\beta$。每行的 $g_0$ 只用上界，成本之差至多为 $C_\beta\log(2l)$。两端合计
$$
 0\le D(P,P)-D(U,U)\le C_\beta(q^2+q\log(2l)).
$$
除以 $M$，固定 $l$ 令 $q\to\infty$ 即得 (1)。

这里新增自旋的度数可达 $2l^2$。每块之间共享一个新增自旋，因而没有把相邻块的统计依赖去掉。尚未证明无场增强的交互压强 $b_{n,n}$ 在临界点是 $O(n^{-2})$。
