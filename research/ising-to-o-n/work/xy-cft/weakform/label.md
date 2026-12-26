# 用时间平均恢复磁点

**条件定理，研究推导待复核。** 在三维临界自由 XY 的 [W](../normalization.md) 下，取[参照能量](tail.md)的 $H,Q,R,U_s,S_s,A,E,V,E_A,V_A,L,L_A$，$d=\Delta-1/2\in(0,1/4)$。本页只假定该处 (1)–(2)。结论是全阶磁共形。特别仅须对某一 $T>0$ 和 $E$ 图稠密的一组固定输入验
$$
 \boxed{\quad
   \frac1{4\pi}\int_{\mathbb R}
     \frac{\|(F_{ix}(T)-F_{-ix}(T))v\|^2}{x^2}\,dx
             \le \frac{e^{(1-2d)T}-1}{1-2d}\,H[v].
 \quad}                                                             \tag{1}
$$
也可验[正向热步 (2)](outward.md#端点与实时间积分)的范数损失下极限。没有压强前提。尚未从 W 证明 (1)。

核心是 $A\le C H$ 只给出 $E\subset E_A$，原来的磁点读数不一定先验连续于 $E_A$。先对磁点作时间平均，待平均后的磁点取满一次半径，才还原真实磁点。两份能量的差也只在一槽为高斯时搬移。

## 参照能量上的任一同维数标签

取非零连续线性读数 $\ell$ 于 $E_A$，满足
$$
         \ell(S_t v)=e^{-dt}\ell(v),\qquad
         \ell(e^{-qQ}v)=\ell(v)\qquad(q\ge0).
                                                                    \tag{2}
$$
仍以 $\ell$ 表示置于内积第一槽的广义向量。它消去 $\ker A$，因该子空间上 $E_A$ 范数是原空间范数，而 $S_t$ 为酉，(2) 在 $t\to-\infty$ 迫使读数为零。由伸缩齐性和谱定理，$\mathsf M_A=2\sqrt A$ 上的谱测度为 $c_\ell^2 m^{2d-1}dm$，$c_\ell>0$，见[同一枚标签的质量谱](../modulus/rebuild.md#同一枚标签的质量谱)。特别
$$
             |\ell(v)|\le C_\ell\|v\|^{1-d} A[v]^{d/2}.             \tag{3}
$$
确实在 $m=M$ 切分，低端代价 $C M^d\|v\|$，高端代价 $C M^{d-1}\sqrt{A[v]}$，再优化 $M$。由 (2) 的第二式，$\ell$ 在有正半径下界的 $E_A$ 测试上为零，先对有界支撑将 $1-e^{-Q}$ 光滑局部求逆，再按图范数截断。

由[参照能量的曲率 (8)](tail.md#参照能量的一次项就是弱导数)及[低谱卸权估计 (2)](../copy/harmonic.md#结论)，对 $0<\lambda<d$ 及 $\eta=\mathbf1_{[0,\lambda]}(A+Q)\eta$，有
$$
      \|e^{rQ}\eta\|^2=O_\eta((1-r)^{-\lambda}),\qquad
        A[e^{rQ}\eta]=O_\eta((1-r)^{1-\lambda})
                                     \quad(r\uparrow1).
$$
该估计只用 $A$ 的切开公式、相位、有限传播及曲率，都由[参照能量](tail.md)给出。于是
$$
      |\ell(\eta)|=|\ell(e^{rQ}\eta)|
                 \le C_\eta (1-r)^{(d-\lambda)/2}\longrightarrow0.
$$
因此 $\mathbf1_{[0,d)}(A+Q)\ell=0$。没有使用 $H\le C A$。

以 $I_\ell f=c_\ell^{-1} f(\mathsf M_A)\ell$ 作等距嵌入，$J_\ell=I_\ell\mathcal H_{2d}$ 为一次 Hankel 对合后的嵌入。由[有限传播与同阈值谱序](../modulus/rebuild.md#有限传播给整个一次半径谱序)及[参照高斯取等](../modulus/rebuild.md#参照高斯必须取等)得
$$
                         R J_\ell=J_\ell R_1                       \tag{4}
$$
按谱演算成立。这里引用的两步只用 $A$ 自己的余弦传播宽度 $|t|/2$、标签的零端支撑与上述齐性谱、伸缩交织和低谱消失，允许 $R$ 在一次空间外有零投影。

## 参照一次空间上的流

在 $J_\ell$ 的像上，
$$
                         U_s J_\ell=S_s J_\ell\qquad(s\ge0).         \tag{5}
$$
确实该像同时约化 $A,Q$。在 $r^{2d-1}dr$ 的一次表示，
$$
        A=-\tfrac14(\partial_r^2+(2d-1)r^{-1}\partial_r),\quad
        Q=r^2,\quad L_A=i(r\partial_r+d)
$$
于 $C_c^\infty(0,\infty)$ 上成立。首项可用[一次 Hankel 核](../atlas/causal.md#标量的一次坐标)分部积分得到，末项由交换子。$S_s f(r)=e^{-ds}f(e^{-s}r)$，故 $S_s J_\ell f$ 满足[导数 (7)](tail.md#参照能量的一次项就是弱导数)，第一槽可为任意 $V_A$ 向量。$U_s J_\ell f$ 也满足同一式。取两条轨道之差，按 $V_A,V_A^*$ 的乘法法则，范数平方导数为零。由初值相同和稠密性得 (5)。

$U_s$ 等距且把该子空间映上自身，故它的伴随在其中也等于 $S_{-s}$。以 $e^{-tA}\ell$ 在 $E_A^*$ 逼近 $\ell$，由 $U_s,S_s$ 在 $E_A$ 有界得
$$
                  \ell(U_s v)=e^{-ds}\ell(v)
                             \qquad(v\in E_A,\ s\ge0).              \tag{6}
$$

## 一段时间上的平均标签

记 $\gamma(v)=\langle\gamma,v\rangle$ 为实际第一实磁分量的点标签。它在 $E$ 有界，满足 (2) 和 (3) 的 $H$ 版本，见[磁迹伸缩](beta.md#标签的两个范数)及[热步上的磁点](../copy/drift.md#在整步上读取磁点)。这里只取真实一次谱给出的性质。

选 $a>0$ 足够小，使[参照权重 (4)](tail.md#收缩估计)的 $m(t)$ 在 $[0,a]$ 有正下界。对实 $f\in C_c^\infty(0,a)$ 定义
$$
                 \gamma_f(v)=\int_0^a f(t)\gamma(U_t v)\,dt
                                              \qquad(v\in E_A).
$$
这是 $E_A$ 的连续读数，由 $E$ 图范数在该段平方可积及 (4) 的权下界。它由伸缩交换和半径交织满足 (2)。于是 $\gamma_f$ 为零或适用 (6)，两种情形都有
$$
          \int_0^a f(t)\gamma(U_{t+s}v)\,dt
                     =e^{-ds}\int_0^a f(t)\gamma(U_t v)\,dt .
$$
对每个固定 $v\in E_A$，$t\mapsto\gamma(U_t v)$ 局部可积。将上式在 $s=0+$ 取分布导数，得此函数等于 $c(v)e^{-dt}$，几乎处处于 $(0,a)$。

对 $v\in V$，按[热极限的弱导数](outward.md#端点与实时间积分)，
$$
       \|U_t v-v\|^2
             \le 2\int_0^t |L(v,U_s v)|\,ds=O_v(\sqrt t).
$$
这里 $U_\cdot v\in L^2([0,T];V)$。由实际磁点的插值 (3) 及 Hölder，
$$
     \frac1t\int_0^t |\gamma(U_s v-v)|\,ds
       \le C_v\, t^{(1-d)/4}
          \left(\frac1t\int_0^t H[U_s v-v]\,ds\right)^{d/2}
       =O_v(t^{(1-3d)/4}) .
$$
因 $d<1/4$，得到 $c(v)=\gamma(v)$。于是取任一 $f$ 满足 $\int_0^a f(t)e^{-dt}dt=1$，令 $\widetilde\gamma=\gamma_f$。它在 $V$ 等于真实磁点，由 $V$ 在 $E$ 图稠密和 $A\le C H$，在整个 $E$ 都相等。特别 $\widetilde\gamma\ne0$，可用 (4)–(5)。

## 只搬移高斯所在的一槽

令 $w_t=e^{-tA}\widetilde\gamma$，$t>0$。由 (4) 和一次高斯，
$$
                 w_s=(t/s)^d e^{-(1/s-1/t)Q}w_t\quad(0<s<t).
                                                                    \tag{7}
$$
由 (5) 有 $U_r w_t=S_r w_t$。因 $w_t\in E_A$，几乎每个小 $r>0$ 有 $U_r w_t\in E$，故 $w_t\in E$，且
$$
 H[U_r w_t]=e^{-2r}H[w_t],\qquad A[w_t]=H[w_t].
$$
末式取[参照能量 (4)](tail.md#收缩估计)。又 $w_t\in V$，$Q w_t\in E$，由 (7) 取更高温度参数的向量作输入即可。$U_r w_t=S_r w_t$ 在 $V$ 强连续，故对 $v\in V$，用真实 $L$ 的弱导数积分式也能在 $r=0$ 取右导数。与 $L_A$ 的导数比较，得
$$
                           L_A(v,w_t)=L(v,w_t).
$$
写 $D=A-H$ 于 $E$。对有界半径支撑的 $v\in E$，以两份相位的一次项表达上式，即
$$
                          D(Qv,w_t)=D(v,Qw_t).
$$
第二槽无界支撑可按 (7) 先切断，其本身和乘 $Q$ 后均在 $E$ 图收敛。于是对任意 $b>0$，$D(e^{-rQ}v,e^{-(b-r)Q}w_t)$ 在 $0<r<b$ 的导数为零。第二槽由 (7) 仍为同一高斯族的常数倍。由图连续和稠密性，
$$
                 D(v,e^{-bQ}w_t)=D(e^{-bQ}v,w_t)\qquad(v\in E).
$$
并未声称 $D$ 在两槽任意时与 $Q$ 交换。

现在固定 $s>0$，取 $b=1/s-1/t$，$t>s$。由 $A\le C H$、$H[w_t]=A[w_t]$ 和高斯乘子的 $E$ 图界，
$$
       |D(v,w_s)|=(t/s)^d |D(e^{-bQ}v,w_t)|
          \le C_{v,s} t^d \sqrt{A[w_t]}
          =O_{v,s}(t^{(d-1)/2})\longrightarrow0 .
$$
最后一步用 $\|w_t\|^2=c' t^{-d}$ 的导数。故 $w_s\in\operatorname{Dom}H$ 且 $H w_s=A w_s$。又 $w_s\to\widetilde\gamma$ 于 $E_A^*$，限制到 $E$ 即在 $E^*$ 趋于 $\gamma$，因 $E\hookrightarrow E_A$ 连续。在 $H$ 的每个有界谱段上解热方程得 $w_s=e^{-sH}\gamma$。由[实际高斯轨道的还原](../modulus/rebuild.md#将精确轨道送回真实质量)，(7) 就给真实一次半径取满及全阶磁共形。
