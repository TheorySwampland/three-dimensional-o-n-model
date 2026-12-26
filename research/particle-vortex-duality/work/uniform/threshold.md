# 冻结端的质量线与恒源平台

**研究推导，待复核。** 使用[严格冻结的 Villain 角场](../lattice/villain.md#结论)，沿自由盒耗尽。这里把[小电荷质量和周期估计](../mass/frozen.md)中全荷质量的一部分推到整个无序区，并给恒源压强的平台宽度。无需假设余弦与 Villain 的临界极限相等。

## 结论

正参数 $c$，边权和二点记作
$$
     V_c(t)=\sum_{j\in\mathbb Z} a_j e^{ijt},\qquad
     a_j=e^{-j^2/(2c)},\qquad
     G_c(x)=\langle e^{i(\theta_0-\theta_x)}\rangle_c .
$$
令 $c_\chi=\inf\{c:\sum_xG_c(x)=\infty\}$，轴向格步率记作 $M(c)$，同处 $b$ 荷的率记作 $M_b(c)$。取时间轴为 $2$。则
$$
 \begin{gathered}
       0<c_\chi<\infty,\qquad
       M(c)>0\ \Longleftrightarrow\ c<c_\chi,\\
       M:(0,\infty)\longrightarrow[0,\infty)
       \text{ 连续不增},\qquad M(0+)=\infty .
 \end{gathered}                                                     \tag{1}
$$
在 $0<c<c_\chi$，全部周期聚点与自由极限有相同的局部带荷整数流读数，而且
$$
                         M_b(c)=|b|M(c)
                      \qquad (b\in\mathbb Z).                      \tag{2}
$$
以 $n$ 为周期边长，$N$ 为整数净流，置
$$
    p_c(h)=\lim_{n\to\infty} n^{-3}
         \log E_{c,n}^{\rm V}
                  \exp\left(h\sum_x N_2(x)\right).
$$
此极限存在，对每个 $c>0$ 都有
$$
         \boxed{\quad p_c(h)=0\ \Longleftrightarrow\ |h|\le M(c).\quad}
                                                               \tag{3}
$$
(3) 不断言固定周期荷的自由能在所有 $c$ 都有定长修正。

## 直接以整数穿面系数截断

[把每条边换成余弦串联](../lattice/villain.md#从余弦串联传递配对)传递有限图上全部角角色的 Ginibre 比较、[指定一端优先配对](../../../ising-to-o-n/work/large-charge/feedback.md#一个指定端头的配对)、跨组配对和[正场磁化的次可加性](../../../ising-to-o-n/work/lee/response.md#正场与分离源)。这些结论在原顶点取任意固定有限的真角读数与非负场后先在有限图上取串长极限。比较中让两份串联长度相同，强度分别为 $Nc,Nc'$。有全格自由耗尽、坐标两类与面对角反射正性。特别由正转移，
$$
 G_c(x)\le e^{-M(c)|x|_\infty},\qquad
 M(c)=\inf_{r\ge1} -r^{-1}\log G_c(r e_2).
                                                               \tag{4}
$$
第一式用横向平移酉性及 Cauchy–Schwarz 先投向任一坐标轴。保留一条直路给 $M(c)\le1/(2c)$。

在任意有限图上，对 $x\in D,y\notin D$ 有
$$
   G(x,y)\le B_c\!
        \sum_{i\in D,l\notin D,\ i\sim l}
                        G_D(x,i) G(l,y),\qquad
   B_c=\sup_{k\ge1} k\,a_k/a_{k-1}<\infty .                       \tag{5}
$$
割边按重数计。这里不能把余弦串联的发散单边系数直接带入。按[同边净流分组](../../../ising-to-o-n/work/large-charge/schursimon.md#同边净流)展开全部割边，只在 $D$ 上对 $z_x$ 用指定端配对。割边 $il$ 的净因子为 $(\bar z_i z_l)^k$ 时只有 $k\ge1$ 能配上，选一条支付 $k a_k G_D(x,i)$。改用 $B_c a_{k-1}$，其余 $k-1$ 及其它割边求回，只需非负性加入所缺的负流量，所得为整图的 $G(l,y)$。这证明 (5)。$B_c$ 在正紧段上连续，$c\downarrow0$ 时趋零。

若 $6B_c<1$，以单点 $D$ 迭代 (5) 即得 $M(c)\ge-\log(6B_c)$。若自由磁化率有限，取大 $D=Q_L$，则
$$
       \Phi_c(L)= B_c\sum_{i\in Q_L,l\notin Q_L,\ i\sim l}
                                         G_{c,Q_L}(0,i)
$$
趋零。反之只要 $\Phi_c(L)<1$，反复平移同盒截断给 $M(c)\ge-\log\Phi_c(L)/(L+1)>0$。此条件在有限盒连续，故磁化率阈值处磁化率发散。若所有 $c$ 均有限，按[可和区的频率比较和 Fejér 核](../../../ising-to-o-n/work/infrared/scale.md#频率比较)有 $\sum_{x\in Q_L} G_c(x)\le C L^2$，常数与 $c$ 无关。所引证明只需归一、非负、坐标及面对角反射正性。令 $c\to\infty$ 后每个固定 $x$ 由单路径下界趋一，矛盾。

$M(c)$ 随 $c$ 不增。$G_c(x)$ 是连续不减的有限盒函数的上确界，故左连续。以 (4) 得 $M(c)$ 左连续。在 $M(c)>0$ 时，$\Phi_c(L)\le C_c L^2 e^{-M(c)L}$。固定大 $L$ 再使 $c'$ 趋近 $c$，由有限盒截断给 $M(c')$ 的下极限至少为 $-\log\Phi_c(L)/(L+1)$。送 $L\to\infty$ 得右连续，证明 (1)。

## 正外权与完整整数窗

在正紧段 $c\in[c_1,c_2]$ 且 $M=M(c)>0$。取 $S\subset Q_{L/2}$，内部允许删边。对跨出 $Q_L$ 的边，各自接到任意外角，外部另有非负、Fourier 系数非负、反号对称的权。每个穿出方向至多保留一条 $V_c$。记 $\mu$ 为这份角律，$\mu_f$ 是内部自由角律。则有
$$
       \sup \frac{d\mu|_S}{d\mu_f|_S}
            \le\exp\{ C|S|(1+L)^2 e^{-M L/10}\} .               \tag{6}
$$
证明给出同一估计在 $c\uparrow c_\chi$ 时的适用范围。

由[整窗钉角](../lattice/spin.md#把一个角窗全部钉住)，密度比在全零角取最大，因为新增乘子的 Fourier 系数对角权的非负性保留。所引余弦证明可直接按串联传入，先用有限 Fourier 钉角近似，再以密度连续取极限。任意外角下的角色期望模至多为正边界值，亦由[任意角比较](../../../ising-to-o-n/work/continuity/order.md#正边界的极端性与四单位电荷)经串联得到。故 $\mu|_S$ 的全零角密度至多为固定全零边界的 $\mu_+|_S$ 在该处的密度。

为避免在强度 $Nc$ 的串联上直接固定 $S$，改用 $A_H=\exp(H\sum_{x\in S}\cos\theta_x)$，$H\ge1$。正场次可加性给
$$
   \log\frac{\mu_+ A_H}{\mu_f A_H}
      \le H\sum_{x\in S}\mu_+(\cos\theta_x)
      \le C H |S|(1+L)^2 e^{-M(L/2-2)}.
$$
第一步沿 $S$ 上的场从零积分。把外边界先当有限公共图上的正场，再送至无穷，断开穿出边与保留到公共外点的区别需留意。明确地，在每条出边的最外端先各取一个独立叶点。零场时消去这些叶点恰还原 $\mu_f$，在叶点上加无穷场给 $\mu_+$。第二步把所有叶点合成一个自由公共点，以此点作 $y$ 在 $x$ 居中的 $Q_{\lfloor L/2\rfloor-1}$ 上用 (5)、(4)，允许先补齐内边。

另一方面，$\mu_f|_S,\mu_+|_S$ 的对数密度逐坐标 Lipschitz 常数至多 $6\max |V_c'/V_c|$，在正紧段有界。以 $A_H$ 的独立归一角律积分代替取全零角值时，对数误差至多 $C|S|/\sqrt H$。这是因单角在该律下 $E e^{C|\theta|}\le1+C'/\sqrt H$，由余弦二次界。取 $H=e^{ML/4}$ 即得 (6)。

对支在 $S$ 的外荷表及两端在 $S$ 内的一批边，先删边再按非负系数补回，照[正外权下的自由边比较](../lattice/subdivision.md#正外权下的自由边比较)，带荷整数窗的总变差至多 $3(e^\epsilon-1)$，$\epsilon$ 为 (6) 右端指数。这里所需角色下界来自 Ginibre 对非负傅里叶展开的外权逐项应用。该估计也适用于自由全格、正方周期和不同补边方式之间的比较，至多再付常数倍。令 $L\to\infty$ 确定所述共同局部极限。

## 全部点荷质量

[余弦串联的 Wick 界](../lattice/villain.md#从余弦串联传递配对)给
$$
       G_{c,b}(r e_2)\le b! G_c(r e_2)^b,\qquad b\ge1 .
$$
故 $M_b\ge bM$。反向按[点源见到扇区底](../lattice/spectrum.md#点源看见整扇区的底)，不同同层端点表在两端各有总荷 $b,-b$ 时，用有限整数路径和 Hölder 互比，间隔率相同。这里用冻结高斯的同一个移位公式及高斯支配。将同一层的 $b$ 个不同点记为 $x_1,\ldots,x_b$，同形两层的角色配对因而是 $[0,e^{-M_b}]$ 上质量一的矩，至多 $e^{-M_b r}$。固定 $r$ 把 $x_i$ 两两分开至无穷，由跨组配对和 $G_c(x)\to0$ 得 $G_c(r e_2)^b\le e^{-M_b r}$。这给 (2)，负荷取反号。

## 用自由横截面计算恒源压强

取任意有限矩形横截面 $D$，先使时间周期增长。角空间上一层横边的权记为乘子 $B_D$，沿时间的卷积 $C_h$ 在 Fourier 基 $k\in\mathbb Z^D$ 上的特征值是
$$
           \prod_{x\in D}\exp[-k_x^2/(2c)+h k_x].
$$
正算子 $T_h=B_D^{1/2} C_h B_D^{1/2}$ 的周期配分为 $\operatorname{tr}T_h^n$。$B_D$ 有严格正上下界，$C_h$ 是迹类。零源核逐点严格正，最大本征值单重且本征函数严格正，因共同旋转对称落在总荷零。以 $E_b(D)$ 表零源荷 $b$ 块范数相对最大本征值的负对数，则
$$
        \log\frac{\|T_h\|}{\|T_0\|}
                     =\sup_b\big(hb-E_b(D)\big).                  \tag{7}
$$
$E_b(D)$ 等于该自由横截面、无限时间柱上的点荷率。首向量严格正，乘有限角词后张成相应扇区的稠密集，有限路径互比同上。自由时间端与周期时间端都由首本征向量给出。用 Wick 界和 Ginibre 体积序有 $E_b(D)\ge |b|M(c)$。且沿横截面耗尽 $E_1(D)\downarrow M(c)$，因固定时间差的两点趋于全格自由值，再对时间取下确界即可。

对任意 $D$，$|\log\|T_h\||\le C_{c,h}|D|$，$\log\operatorname{tr} T_h\le C_{c,h}|D|$，由 $B_D$ 两边界和高斯数列。切去或恢复 $k$ 条横边时，$\log\|T_h\|$ 的变化至多 $C_c k$，因为可改用 $C_h^{1/2}B_D C_h^{1/2}$ 的范数比较。由平铺得自由正方横截面的单位面积对数范数有极限，周期横截面相同。再用
$$
        \|T_h\|^n\le\operatorname{tr} T_h^n
                  \le \|T_h\|^{n-1}\operatorname{tr}T_h
$$
可知此极限的零源差正是 (3) 中的正方环面压强。若 $|h|\le M(c)$，(7) 逐截面为零。

若 $|h|>M(c)$，选一固定自由截面 $D$ 使 $E_1(D)<|h|$。在大环面并排放这些柱，去掉柱间横边。归一的实母函数只会减小，由[冻结矩阵的序](bracket.md#冻结矩阵的序)将相应横边的方差降到零即得。这一步免除每柱的边界费用。时间增长后有
$$
                 p_c(h)\ge\frac{|h|-E_1(D)}{|D|}>0 ,
$$
剩余未覆盖的格点取独立退化柱或忽略其非负增压。证毕。
