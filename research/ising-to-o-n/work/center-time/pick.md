# 球面竖向核的正实部函数与两切面的有限差

沿用[半层对数的单点放大](dirac.md)。横层为有限正方格子图，$|J_e|\le b$，竖向耦合 $v>0$，单位球面分量数 $2\le N<\infty$。令
$$
 c=(N-1)/2,\qquad \kappa=\log\frac{I_{c-1/2}(v)}{I_{c+1/2}(v)} .
$$
则 $\kappa>0$。本页将前文的算子范数指数局域性条件扩大为
$$
 \boxed{\qquad
      \frac{b\kappa}{c}<\log(3/2)
          \quad\text{或}\quad
      \frac{4b}{c}\sinh(\kappa/2)<1 .
 \qquad}                                                           \tag{1}
$$
两项任一成立，前文式 (2)、(3) 均对原始无截断转移成立。常数只依赖 $N,v,b$。这是半层 $K=-\log(C^{1/2} e^B C^{1/2})$ 的横键变分与加和表示，未要求层内势正号。推导待复核。

核心是精确的谱函数常数。写 $D$ 为[单点 Dirac 算子](dirac.md#单点放大)，谱为 $\pm(c+l)$，$l\ge0$。记
$$
 k(x)=\log\frac{I_{x-1/2}(v)}{I_{x+1/2}(v)}\quad(x>0),\qquad k(-x)=-k(x).
$$
于是 $k(D)$ 是用点处 Clifford 乘子 $P$ 共轭 $\log C$ 后减去原值的竖向位移。下面将证
$$
 \boxed{\qquad
 \begin{aligned}
 \|[k(D),U]\|&\le\frac{\kappa}{c}\|[D,U]\|,\\
 \left\|\sinh\!\left(\tfrac{\delta}2\operatorname{ad}_{k(D)}\right)U\right\|
     &\le\frac{\sinh(\delta\kappa)}{2c}\|[D,U]\|,
                  \qquad 0<\delta\le1 .
 \end{aligned}
 \qquad}                                                            \tag{2}
$$
这里 $U$ 任意有界且 $[D,U]$ 有界，第二行先按有限谱向量之间的矩阵元定义。两个常数都精确，取由 $-c$ 到 $c$ 的秩一算子即达等号。任意附加张量因子不改变常数。

## Bessel 商的两个约束

在 $\Re z>0$ 中定义
$$
        r(z)=\frac{I_{z+1/2}(v)}{I_{z-1/2}(v)} .
$$
有
$$
                 |r(z)|<1,\qquad \Re r(z)>0 .                        \tag{3}
$$
第一式可直接从一阶系统看出。暂让 $v$ 变化，置 $u=\sqrt v I_{z-1/2}(v)$，$w=\sqrt v I_{z+1/2}(v)$。由 Bessel 级数微分有
$$
 u'=w+zu/v,\qquad w'=u-zw/v,\qquad
 (|u|^2-|w|^2)'=\frac{2\Re z}{v}(|u|^2+|w|^2).
$$
两者在 $v\downarrow0$ 都趋零，且 $u$ 非恒零，故 $|u|>|w|$，特别 $u$ 无零点。把 $z$ 换成 $z+1$ 可知 $w$ 也无零点。用同一级数的相邻阶递推有
$$
           r(z)^{-1}=2(z+1/2)/v+r(z+1).
$$
依第一式，对充分大的整数 $j$ 有 $\Re (1/r(z+j))>0$，递推至 $j=0$ 即得第二式。

故右半平面上 $k=-\log r$ 按主支全纯，$\Re k>0$ 且 $|\Im k|<\pi/2$。因此
$$
                 k(z),\qquad h_\delta(z)=\sinh(\delta k(z))
                           \quad(0<\delta\le1)                        \tag{4}
$$
均为右半平面上的正实部函数，在正实轴取正实值。对正实数 $x$，递推还给
$$
 \frac{2(x+1/2)}v < e^{k(x)} < \frac{2(x+1/2)}v+1 .                   \tag{5}
$$

## 正实部函数在双边谱上的差商

对任一如 (4) 性质的函数 $f$，规定负半轴上 $f(-x)=-f(x)$。存在 $a\ge0$ 及 $[0,\infty)$ 上非负测度 $\nu$，$\int(1+t^2)^{-1}\,d\nu<\infty$，使
$$
              f(x)=ax+\int_0^\infty \frac{x}{x^2+t^2}\,d\nu(t)
                        \qquad (x\in\mathbb R\setminus\{0\}).         \tag{6}
$$
为见此，将 $F(w)=f((1+w)/(1-w))$ 写到单位盘。取 $0<s<1$，$\xi=e^{i\theta}$，按 Taylor 系数直接有
$$
        F(sw)=\int\frac{\xi+w}{\xi-w}\Re F(s\xi)\frac{d\theta}{2\pi}
$$
因为 $F(0)$ 为实数。圆上这些正测度质量均为 $F(0)$，关于实轴反射对称。送 $s\uparrow1$ 取弱极限，并令 $w=(x-1)/(x+1)$，$x>0$。$\xi=1$ 的原子给 $ax$，其余将共轭点平均得到 $x(1+t^2)/(x^2+t^2)$，$t=|\cot(\theta/2)|$。将 $1+t^2$ 放入测度即得 (6)。

差商因此为
$$
 \frac{f(x)-f(y)}{x-y}
   =a+\int\frac{t^2-xy}{(x^2+t^2)(y^2+t^2)}\,d\nu(t).
$$
在 $\mathbb C\oplus L^2(\nu;\mathbb C^2)$ 内写成两向量的内积
$$
  p_x=\left(\sqrt a,\frac{(t,x)}{x^2+t^2}\right),\qquad
  q_y=\left(\sqrt a,\frac{(t,-y)}{y^2+t^2}\right).
$$
两者的范数平方均至多 $f(c)/c$，因 $f(x)/x$ 随 $|x|$ 递减。按 $D$ 的每个谱点 $x$ 给向量张上 $p_x$ 或 $q_x$，得到有界映射 $V_p,V_q$。则谱块差商作用于 $A$ 恰为 $V_p^*(A\otimes I)V_q$，故
$$
                   \|[f(D),U]\|\le\frac{f(c)}c\|[D,U]\| .             \tag{7}
$$
先在有限谱和上配对足够。取 $f=k$ 得 (2) 第一式。再用
$$
 \sinh\!\big(\delta(k(x)-k(y))/2\big)
   =\tfrac12\operatorname{sech}\!\big(\delta(k(x)+k(y))/2\big)
                              \big(h_\delta(x)-h_\delta(y)\big).
$$
其中双曲正割在算子上是收缩，因为它是
$A\mapsto e^{it\delta k(D)}A e^{it\delta k(D)}$
按概率密度 $\operatorname{sech}(\pi t)\,dt$ 的平均。对 $h_\delta$ 用 (7) 即得 (2)。

## 有限竖向差

先作有界逆截断，按[两切面记号](dirac.md#两个切面上的微分)取
$$
       C(t)=Ce^{t k(D_i)},\quad
       T_t=e^{B/2}C(t)e^{B/2},\quad
       e^{B/2} C(t)^{1/2}=T_t^{1/2}Q_t,\quad
       Y_t=M_{s,t}(W),\quad U_t=Q_t^*N_{s,t}(W)Q_t .
$$
$W=V_e$，$M_{s,t}=-\tanh((s+\operatorname{ad}\log T_t)/2)$，$N_{s,t}=\operatorname{sech}((s+\operatorname{ad}\log T_t)/2)$，$0\le t\le1$。这里 $k$ 也按截断后相邻球谐的对数本征值差定义。对 $t'=t+\delta\le1$ 有精确有限差式
$$
 Y_{t'}-Y_t=
  -N_{s,t'}\left(Q_{t'}
        \left[\sinh\!\left(\tfrac\delta2\operatorname{ad}_{k(D_i)}\right)
                                   U_t\right]Q_{t'}^*\right).        \tag{8}
$$
方括号仅为分组。事实上令 $F_t^\pm=\operatorname{Ad}_{C(t)^{\pm1/2} e^{\pm B/2}}$，则
$$
     U_t=e^{s/2}F_t^+(W+Y_t)=e^{-s/2}F_t^-(W-Y_t).
$$
将 $t'$ 处两表达式相减，再用 $F_{t'}^\pm=e^{\pm(\delta/2)\operatorname{ad}_{k(D_i)}}F_t^\pm$，得
$$
 (e^{s/2}F_{t'}^++e^{-s/2}F_{t'}^-)(Y_{t'}-Y_t)
      =-2\sinh\!\left(\tfrac\delta2\operatorname{ad}_{k(D_i)}\right)U_t .
$$
左边括号等于 $2\operatorname{Ad}_{Q_{t'}^*} N_{s,t'}^{-1}$，故有 (8)。

令 $a_i=\|[P_i,Y_0]\|$，$r_i=\|[D_i,U_0]\|$。$Y_{1/2}$ 与 $P_i$ 对易，因为 $P_i C(1/2)P_i=C(1/2)$。直接取 $t=0,\ \delta=1/2$，由 (2)、(8) 得
$$
                 a_i\le2\|Y_{1/2}-Y_0\|
                      \le \frac{\sinh(\kappa/2)}{c}\,r_i .           \tag{9}
$$
截断时右端系数要另加趋于零的误差，下节给出。结合[单点旋转微分](dirac.md#在单点转动竖向谱)的式 (10) 在 $t=0$ 的结果
$$
 r_i\le\mathbf1_{\{i\in e\}}+
      \tfrac12\sum_{j\sim i}|J_{ij}|(a_i+a_j)
$$
得 (1) 的第二个收缩条件。这里无须对 $0<t<1$ 的 $r_i(t)$ 用 Gronwall。若改用 (2) 的第一式，按前文式 (10)、(11) 沿整个路径积分，则有 (1) 第一项。余下按距离递推、横向逐边变分和去掉外层横边的论证同前文。

## 截断的常数

取光滑函数 $\eta$，在 $[0,1]$ 等于一，在 $[2,\infty)$ 等于零，值在 $[0,1]$。在 $\pm(c+l)$ 上用
$k_m(x)=\eta(|x|/m)k(x)$。从原始 $\lambda_0$ 开始，以 $-k_m(c+l)$ 作相邻对数本征值差，得到正下界依赖 $m$ 的单点核。它与原核共享越来越多的球谐，余下本征值都由最后一个未变的本征值控制。故对任一有限层在算子范数下趋于 $C$，并仍有 $P_i\log C_m P_i-\log C_m=k_m(D_i)$。

断言对 $k_m$ 及任意固定 $0<\delta<1$ 的 $h_{\delta,m}=\sinh(\delta k_m)$，(7) 中原常数只需另加 $o(1)$。由 (6) 在 $x\ge1$ 直接微分，$j=1,2$ 时有
$|k^{(j)}(x)|\le C_j k(x)x^{-j}$。由 (5)，对 $g=k-k_m$ 或 $h_\delta-h_{\delta,m}$，均有
$$
    |g^{(j)}(x)|\le C_{v,\delta}\,(1+\log|x|)^2 |x|^{\delta-j},
                      \qquad |x|\ge m,\quad j=0,1,2.
$$
对 $k-k_m$ 这里任选 $\delta\in(0,1)$。用
$\eta(|x|/(2R))-\eta(|x|/R)$ 的二进分解，$R=m/2,m,2m,\ldots$，将 $g$ 拆成支在 $R\le|x|\le4R$ 的 $g_R$。函数 $w_R(y)=g_R(Ry)$ 的 $L^2$ 范数和二阶导数的 $L^2$ 范数均至多 $C R^\delta(1+\log R)^2$。由 Cauchy–Schwarz 与 Plancherel，
$$
      \int |t|\,|\widehat w_R(t)|\,dt\le C' R^\delta(1+\log R)^2.
$$
用 $[e^{itD/R},U]$ 的范数上界 $|t|\,\|[D,U]\|/R$，逐块积分求和，得
$\|[g(D),U]\|\le o(1)\|[D,U]\|$。有限谱向量间的和逐点确定原式。于是 (9) 中所需的 $\delta=1/2$ 合法，第一项条件亦然。严格条件下指数局域估计对充分大 $m$ 一致，最后用[半层变分的强极限](dirac.md#去掉截断)回到原始转移。

## 尺度

若 $v=\tau N$ 且 $\tau>0$ 固定，则
$$
  \kappa\longrightarrow \operatorname{arsinh}(1/(2\tau)).
$$
事实上，由 (5) 得 $k(c)\le\log(1+\tau^{-1})$，再用 (6) 的导数界得 $k(c+1)-k(c)=O_\tau(1/N)$。相邻阶递推给出
$$
        e^{k(c)}-e^{-k(c+1)}=1/\tau ,
$$
故结论成立。令 $b=\alpha N$，若
$$
 2\alpha\operatorname{arsinh}(1/(2\tau))<\log(3/2)
 \quad\text{或}\quad
 8\alpha\sinh\!\big(\tfrac12\operatorname{arsinh}(1/(2\tau))\big)<1 ,
$$
则对充分大的 $N$ 有 (1)。例如 $\tau=1/4$ 时第二式允许 $\alpha=3/20$。这里不从 (1) 推出各向同性临界点的局域性，也没有消去[不对称半柱的振幅比](../ising-iii/plateau/overlap-cut.md#全转移的有界对易子)。
