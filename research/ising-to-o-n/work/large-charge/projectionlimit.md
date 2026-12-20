# 磁谱平坦时荷二三点的消失与两枚双荷的背景比较

三维零场最近邻铁磁 XY，$\beta=\beta_\chi$。固定各格点和有限磁窗，先取自由盒的全空间极限。记 $z_x=e^{i\theta_x}$，点名在 $C(P)=\langle z^P\rangle$ 中表示一单位荷。置
$$
 G(x)=\langle z_x\bar z_0\rangle,\qquad K(x)=\langle z_x^2\bar z_0^2\rangle,\qquad
 H_{ab}(x)=\langle z_a z_b\bar z_x^2\rangle .
$$
用 $g(r),k(r)$ 表示 $G,K$ 在 $re_1$ 的值，$X_R,Y_R$ 是它们各自在 $Q_R=[-R,R]^3\cap\mathbb Z^3$ 的和，$a_R=X_R/|Q_R|$。格点距离取最大范数，欧氏长度另写 $|\cdot|_2$。

本页研究磁场极限为无质量高斯自由场的情形。关键是给荷二端一种围绕**当前距离壳**的定标。即使按这个量放大后没有荷二随机分布的紧性，下文的混合三点仍可取极限，并且必须为零。

## 结论

令 $S(R)$ 为[磁谱单步降幅](exponent.md)中记作 $H(R)$ 的正函数，即 $S(R)=2(1-\cos(1/R))F(1/R)$，其中 $F$ 是高温侧极限的轴向点积谱。$S$ 不增且 $S(R)\asymp X_R/R^2$。取
$$
 R=2^j,\quad j\le n,\quad
 w_i=2^{3i} k(2^i),\qquad
 W_{j,n}=\sum_{i=0}^{n}2^{-|i-j|/2}w_i,\qquad b_{j,n}=R^{-3/2}\sqrt{W_{j,n}} .
$$
设 $j\to\infty$，$n-j\to\infty$，且
$$
 S(2R)/S(R)\longrightarrow1 .                                       \tag{1}
$$
则对于任意固定 $0<c<D<\infty$，
$$
 \boxed{\displaystyle
 \sup_{cR\le |a-x|_\infty,|b-x|_\infty\le DR}
 \frac{H_{ab}(x)}{a_R b_{j,n}}\longrightarrow 0 .}                   \tag{2}
$$
上确界中两个距离都在 $[cR,DR]$。允许两普通腿重合。这是[逐腿反射界](pointmirror.md)在平坦磁谱尺度上的定性加强。

给定 $U=x-y$ 和 $A=\sum_{l=1}^p(i_l-j_l)$，其中 $p$ 固定，所有带标签的点两两相距在 $[cR,DR]$。则一致地
$$
 \boxed{\displaystyle
 C(2U+A)=\frac{K(x-y)}{G(x-y)} C(U+A)
                    + o\big(b_{j,n}^{\,2} a_R^p\big).}              \tag{3}
$$
若另有 $K(x-y)\gtrsim b_{j,n}^2$，则两边按各自的背景二点函数归一后，相差 $o(a_R^p)$。

若 (1) 沿全部二进半径成立，得到
$$
 \boxed{\qquad \frac{Y_L}{\log(2+L)}\longrightarrow\infty .\qquad}   \tag{4}
$$
特别地，这适用于 $X_L/L^2$ 有正下极限的分支，因为此时 $S$ 的极限为正。(4) 比[壳代价下界](shellcost.md)多出发散因子，排除了 $k(r)=O(r^{-3})$，但仍允许 $Y_L$ 次幂增长。

## 壳定标与局部紧性

下文简记 $b_*=b_{j,n}$。由 $k$ 的轴向单调性及 $W_{j,n}$ 中的单项，对 $1\le d\le 2^n$，
$$
 \frac{\sqrt{k(d)}}{b_*}\le C
 \begin{cases}
 (R/d)^{7/4},& d\le R,\\
 (R/d)^{5/4},& d\ge R .
 \end{cases}                                                        \tag{5}
$$
取 $2^i\le d<2^{i+1}$ 即得，$d=0$ 也可用 $d=1$ 的上界乘固定常数。由[单步磁谱的比较与自由场极限](exponent.md)中式 (4) 及其后证明，(1) 给出任意固定 $u>0$ 下 $S(uR)/S(R)\to1$，并且
$$
 Z_R(f)=\frac1{R^3\sqrt{a_R}}\sum_{v\in\mathbb Z^3} f(v/R) z_v
$$
的任意收敛子列均按全部磁矩趋于中心圆对称复无质量高斯自由场，协方差为正常数乘 $|x-y|_2^{-1}$。这里 $a_R\asymp S(R)/R$，可再抽取定标比值收敛的子列。这个磁场输入在 $\beta_\chi$ 使用了高温可和逼近、反射正性、轴向频率比较与连续场旋转定理。一般有序相不具备这些前提。

由位置上界 $g(l)\le C X_l/l^3$，对每个固定 $u>0$ 有
$$
 \limsup g(\lfloor uR\rfloor)/a_R\le C/u ,
$$
常数独立于 $u$。也有 $g(\lfloor uR\rfloor)\ge c_u a_R$ 对充分大的 $R$ 成立。事实上对于固定且充分大的 $v>u$，$X_{\lfloor vR\rfloor}\gtrsim v^2 X_R$，$X_{\lfloor uR\rfloor}\lesssim u^2 X_R$。外壳至少含固定倍数的 $X_R$，各项至多 $g(\lfloor uR\rfloor)$，给出下界。因 $G(p)\ge g(|p|_1)$，这也给固定宏观距离内的普通点值下界。

以 $x=0$，在 $(\mathbb R^3\setminus\{0\})^2$ 考虑小立方格上常值的函数
$$
 T_R(u,v)=H_{\lfloor Ru\rfloor,\lfloor Rv\rfloor}(0)/(a_R b_*).
$$
由[逐腿反射式 (1)](pointmirror.md)和 (5)，它们在任意紧子集有一致上界。先不要求在原点附近有界。取任意局部弱星收敛子列，极限函数 $T$ 非负、对称。在几乎处处有
$$
 T(u,v)\le C (|u|_2 |v|_2)^{-1/2}
 \begin{cases}
 d^{-7/4},& d\le1,\\
 d^{-5/4},& d>1 ,
 \end{cases}
 \qquad d=\min(|u|_2,|v|_2).                                         \tag{6}
$$
这是在可数个二进壳上使用上述 $g$ 的上界得到的，故一个绝对常数适用全部壳。任意固定壳终将满足 (5) 的截断条件，这里用到 $n-j\to\infty$。

## 在两个普通变量中分别调和

要证 $\Delta_u T=0$，固定 $u,v\ne0$，选一根有符号坐标轴，使该坐标下 $u_1=|u|_\infty>0$。对支撑在两点充分小邻域里的光滑实测试 $f,h$，要证明
$$
 \frac1{b_*}\langle\bar z_0^2 Z_R(\Delta f) Z_R(h)\rangle\longrightarrow0 . \tag{7}
$$
这是 $T_R$ 对 $\Delta f\otimes h$ 的积分加一个趋零误差，因为紧集上有统一上界。反射面选最接近指定宏观坐标的整格点面。若需要，取子列固定前述自由场的协方差系数。移动镜像造成的 $O(R^{-1})$ 测试变化不影响磁矩，因紧支撑窗的绝对值矩一致有界。

* 若 $v_1\ge u_1/2$，在 $u_1/4$ 处反射，荷二端与两磁窗分在两侧。荷二端反射平方范数为 $k(2\lfloor Ru_1/4\rfloor)\le C_u b_*^2$。另一侧 $Z_R(\Delta f)Z_R(h)$ 的反射平方范数趋于零。事实上由自由场 Wick 分解，同号两腿只能配到镜像侧。每个配对中 $\Delta f$ 都作用在调和核上，因支撑与镜像分离而给零。这里允许 $u=v$。
* 若 $v_1<u_1/2$，在 $3u_1/4$ 处反射，单独隔出 $Z_R(\Delta f)$，它的反射范数由自由场二点趋于零。另一侧 $\bar z_0^2 Z_R(h)$ 的反射范数至多 $C_{u,v,h} b_*$。为见此，对支撑中的格点 $w$ 先考虑 $\bar z_0^2 z_w$。其反射平方范数是两个双荷和两个普通腿的六点函数。因 $v\ne0$，这四点彼此至少相距 $c_{u,v}R$。由[逐腿反射式 (2)](pointmirror.md)及 (5)，平方范数至多 $C_{u,v} b_*^2 a_R$。对 $Z_R(h)$ 中各项用反射范数三角不等式即得所需上界。

反射 Cauchy–Schwarz 在两种情形都给 (7)。同样可交换 $u,v$。局部张量积测试的稠密性给出 $\Delta_u T=\Delta_v T=0$，特别是六维 Laplace 算子也消灭 $T$。取光滑调和代表元后，(6) 的界可逐点使用。这里没有对混合三点函数假定旋转不变性或解析延拓。

对固定的 $v\ne0$，$T(\cdot,v)$ 是三维穿孔空间上的非负调和函数，且由 (6) 在无穷远处趋于零。故必为 $c(v)/|u|_2$。例如将它在每个球面上投到球谐函数，零阶球平均为 $A+B/r$，由远处衰减知 $A=0$。正性使每个固定阶的球谐系数都受 $C_l B/r$ 控制，正阶的径向解 $a r^l+b r^{-l-1}$ 在两端都满足该界只可能是零。再由对称性有
$$
 T(u,v)=\frac{c_0}{|u|_2 |v|_2}.
$$
取 $|u|_2=|v|_2=t\to\infty$，(6) 的右边为 $O(t^{-9/4})$，故 $c_0=0$。所有收敛子列的极限都是零，所以 $T_R$ 在任意远离两原点的紧集上的积分趋于零。

## 从平均到逐点，避开原点

仍取 $x=0$。这里不能直接对包含原点的整个格点盒应用弱收敛。对 (2) 中任意 $a,b$，取 $m=\lfloor cR/8\rfloor$。每个 $u\in Q_m\setminus Q_{\lfloor m/2\rfloor}$，可分别将 $a,b$ 移到 $u$。用[壳代价证明](shellcost.md)式 (5) 前的同侧比较，先作格点对称，通过两张坐标镜面把两条副坐标压到零，再把主坐标压到 $|u|_1$，用两张对角镜面分成三坐标，最后调整符号次序。每步普通端都移到原点同侧。若另一个普通端取非负有限权，则在反射前把权换成它与镜像之和，原三点求和只会增加。其理由是对称权下差的角积分含 $\sin(2b_0)\sin b_p$ 和对称权留下的 $\cos b_i$，镜像边逐项展开后非负，详见所引证明。

对每个给定的 $u$，这两套变换使另一普通端的权各扩展成至多 $32$ 个格点等距像，平移量均为 $O_D(R)$。在 $Q_m$ 内删掉这两份列表中所有将点映到 $Q_{\lfloor\epsilon R\rfloor}$ 内的原像，得到 $I_u$。因至多删去 $64 |Q_{\lfloor\epsilon R\rfloor}|$ 个点，可固定足够小的 $\epsilon>0$ 使 $|I_u|\ge c' R^3$，并令 $u$ 也在被避开的小盒之外。记 $D_*=Q_{\lceil C_D R\rceil}\setminus Q_{\lfloor\epsilon R\rfloor}$。两次移动分别给
$$
 \sum_{i\in I_u}H_{ai}(0)\le32\sum_{i\in D_*}H_{ui}(0),\qquad
 \sum_{i\in I_u}H_{bi}(0)\le32\sum_{i\in D_*}H_{ui}(0).
$$
[背景矩阵两步链](radialcharge.md)给 $G(i) H_{ab}(0)\le 2G(b)H_{ai}(0)+2G(a)H_{bi}(0)$。因 $G(i)\ge c''a_R$，$G(a),G(b)\le C a_R$，在 $i\in I_u$ 上求和再对 $u$ 平均，有
$$
 H_{ab}(0)\le C R^{-6}\sum_{u,i\in D_*}H_{ui}(0)=o(a_R b_*),
$$
这证明 (2)。特别地，结论没有使用两普通点之间的分离，也不需对 $R$ 内所有普通二点的相邻尺度比作假设。

## 加入任意多对分离磁腿

用[开迹交换式 (4)](isolation.md)处理以下两个乘积。对 $C(2U+A)G(x-y)$，差方向为 $U+A$，从 $x$ 出发。若至 $y$，输出乘积为 $K(x-y)C(U+A)$。若至 $j_l$，输出为
$$
 H_{y j_l}(x)\, C(x-2y+j_l+A).
$$
反过来，对 $K(x-y)C(U+A)$，差方向为 $U-A$，若从 $x$ 到 $y$ 则输出第一个乘积，若到 $i_l$ 则输出
$$
 H_{x i_l}(y)\, C(2x-y-i_l+A).
$$
舍去输出的接线限制，得到两个方向的上界。每个误差项的第二因子都有一个双荷与 $2p$ 个普通端。在与真空的交换中同时抽取双荷的两条伙伴，所得三点至多 $o(a_R b_*)$，剩余普通配对至多 $C_p a_R^{p-1}$。第一因子也由 (2) 控制，故所有误差之和是 $o(a_R^{p+1} b_*^2)$。除以 $G(x-y)\ge c_{c,D} a_R$ 即 (3)。当 $p=0$ 时为恒等式。以上交换先在有限自由盒实施，取自由极限后再用宏观估计。

## 磁谱全列平坦时的荷二和

现在假设 (1) 对全部二进半径成立。则对每个 $\epsilon>0$ 有 $S(r)/S(R)\le C_\epsilon(R/r)^\epsilon$（$1\le r\le R$），这是从足够大处的逐步比值与单调性直接迭代得到的。因此 $X_r/X_R\le C_\epsilon (r/R)^{2-\epsilon}$。以下取 $\epsilon=1/8$。置
$$
 M_R=\frac{\sum_{x\in Q_R} z_x}{\langle |\sum_{x\in Q_R}z_x|^2\rangle^{1/2}},\qquad
 P_R=\sum_{x\in Q_R}\langle M_R^2\bar z_x^2\rangle^2.
$$
先证
$$
 P_{2^j}=o(W_{j,n})\qquad (j\to\infty,\ n-j\to\infty).                \tag{8}
$$
此处需允许两普通点均接近荷二点。对 $x,a,b\in Q_R$，记 $r=1+|a-x|_\infty,\ s=1+|b-x|_\infty$，先取 $r\le s$。由[逐腿反射](pointmirror.md)式 (1)、(5) 和 $G(a-x)\le C a_R(R/r)^{1+\epsilon}$，有
$$
 \frac{H_{ab}(x)}{a_R b_*}
 \le C (R/r)^{7/4+(1+\epsilon)/2}(R/s)^{(1+\epsilon)/2}.
$$
$r=1$ 时用 $H_{xb}(x)=G(b-x)\le\sqrt{G(b-x)}$ 并用 $W_{j,n}$ 中的第零项将 $\sqrt{k(0)}/b_*$ 控制为 $C R^{7/4}$。两指数均小于三，故两点平均中 $r\le\delta R$ 的贡献一致为 $O(\delta^{3-7/4-(1+\epsilon)/2})$。$s<r$ 时交换两腿。剩余部分由 (2) 趋零，故先定 $\delta$ 后令其趋零，得到
$$
 \sup_{x\in Q_R}\langle M_R^2\bar z_x^2\rangle=o(b_*).
$$
这里用了 $\langle |\sum_{x\in Q_R}z_x|^2\rangle\asymp R^6a_R$，可直接对位移求和。由此即得 (8)。

[壳代价下界 (2)](shellcost.md)的条件以 $p=1+\epsilon$ 成立，故有 $\sum_{j=5}^{\lfloor n/2\rfloor} P_{2^j}\ge c n$ 对充分大的 $n$ 成立。另一方面，
$$
 \sum_{j=0}^n W_{j,n}\le C\sum_{i=0}^n 2^{3i} k(2^i)\le C' Y_{2^n},
$$
末步在一范数互不相交环带上用 $K(v)\ge k(|v|_1)$。给定 $\eta>0$，取 $j_0$ 足够大，则 $j_0\le j\le n/2$ 时由 (8) 有 $P_{2^j}\le\eta W_{j,n}$。故
$$
 c n\le C_{j_0}+C'\eta Y_{2^n}.
$$
令 $n\to\infty$ 再令 $\eta\downarrow0$，由单调性即得 (4)。

本页在全列平坦的分支排除了有界对数倍的荷二和，尚未排除例如对数平方的增长。两枚双荷按自身二点函数归一后的背景比较还容许在磁场中不可见的附加自由度。这里没有证明[向内次幂判据](inward.md)的条件，也没有把一般广义高斯场的无质量以外谱排除。
