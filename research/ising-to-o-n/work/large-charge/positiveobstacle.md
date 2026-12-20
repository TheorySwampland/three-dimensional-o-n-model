# 一个固定正源检测全尺度平方泡图的障碍

在三维最近邻铁磁 XY 模型上，取 $\beta=\beta_\chi$ 的零场无限体积自由态，$G(x)=\langle s_0\cdot s_x\rangle$。这里给出一个无条件的二点判据。与 [Ising I 的帐篷障碍](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Energy/Obstacle.lean) 相比，只须测试**一个固定的非负源**，试探势也可非负。证明不使用 $X_{tR}\gtrsim t X_R$，也允许存在白噪声子列。

记 $Q_R=[-R,R]^3\cap\mathbb Z^3$，
$$
 X_R=\sum_{Q_R}G,\quad \mathcal B_R=\sum_{Q_R}G^2,\quad
 S_R=\sum_{x\in\mathbb Z^3}G(x)e^{-|x|_2^2/(2R^2)},\quad
 d_R=\frac{S_R^2}{R^3\mathcal B_R},\qquad r_R=\frac{S_{2R}}{S_R}.
$$
$\vartheta$ 反射第一坐标，$H=\{x_1>0\}$。固定任意
$$
 w(t,z)=b(t)c(z),\qquad 0\le b\in C_c^\infty((0,\infty)),\qquad
 0\le c\in C_c^\infty(\mathbb R^2),
$$
其中两个因子均非零。函数 $f$ 的格点取样记为 $f_R(x)=f(x/R)$，在 $H$ 上的函数均在外侧延零。写
$$
 \begin{aligned}
 E(u)&=\int_{[-\pi,\pi]^3}\frac{|\widehat u(p)|^2}{\widehat G(p)}
                    \frac{dp}{(2\pi)^3},\qquad
 G^-(x,y)=G(x-y)-G(x-\vartheta y)\quad(x,y\in H),\\
 L_R(v)&=\frac{2}{R^3}\langle w_R,v_R\rangle
        -\frac{X_R}{R^3} E(v_R)
        -\frac{1}{R^3 X_R}\langle w_R,G^-w_R\rangle .
 \end{aligned}                                                     \tag{1}
$$
格点内积使用计数测度。$E$ 是全空间能量。

**定理。** 存在 $\epsilon>0,R_0<\infty$ 及有限个非负 $v_1,\ldots,v_l\in C_c^\infty(H)$，仅依赖于模型和所选的 $w$，使
$$
 R\ge R_0,\qquad r_R\le\sqrt8+\epsilon,\qquad r_{2R}\ge\sqrt8-\epsilon
 \quad\Longrightarrow\quad
 \boxed{\ \max_i L_R(v_i)\ge\epsilon .\ }                           \tag{2}
$$
若全尺度平方泡图比较 $\mathcal B_R\lesssim X_R^2/R^3$ 不成立，则存在二进半径 $R\to\infty$ 满足
$$
 d_R\to0,\qquad \limsup r_R\le\sqrt8,\qquad \liminf r_{2R}\ge\sqrt8. \tag{3}
$$
因此只须在 (3) 的序列上证明固定源的 $\limsup L_R(v)\le0$，对每个固定的非负紧支光滑 $v$ 分别成立即可。这一步尚未证明。

## 两次相邻放大

由[自由态滑动红外估计](../infrared/scale.md)的 (1) 有 $S_R\asymp X_R$，$X_{2R}\asymp X_R$，以及
$$
 0\le\mathcal B_{2R}-\mathcal B_R\le C X_R^2/R^3\le C d_R\mathcal B_R .
                                                                    \tag{4}
$$
还用到临界[折叠下界](../sector/fold.md)的推论 $\mathcal B_R\to\infty$。这是下述选尺度中用到临界性的地方，有序相也缺少此处所用的红外上界。

若全尺度比较失效，则 $a_j=d_{2^j}$ 的下确界为零。对任意 $0<\delta<1$，任意充分小的阈值 $\eta>0$，必有 $j\ge1$ 满足
$$
 a_j\le\eta,\qquad a_{j-1},a_{j+1}\ge(1-\delta)a_j.
$$
否则从某个 $a_j\le\eta<a_0$ 开始，每一步可移向小于原值 $1-\delta$ 倍的邻点。因不能返回也不能到零号点，只能一直向大尺度走。于是 $\sum_j a_j<\infty$，由 (4) 得 $\sup_R\mathcal B_R<\infty$，矛盾。让 $\delta,\eta\to0$，取 $R=2^{j-1}$。由 $d_R\le8d_{2R}\mathcal B_{2R}/\mathcal B_R\lesssim d_{2R}$ 和 (4)，相邻泡图比趋于一。再用 $d_{2R}/d_R=(r_R^2/8)\mathcal B_R/\mathcal B_{2R}$ 即得 (3)。

## 取尺度极限

以下不假设 $d_R$ 小。由[频率比较和 Fejér 核](../infrared/scale.md#频率比较)，在临界点的对偶环面上 $\widehat G$ 可选取随每个 $|p_i|$ 递减的代表，几乎处处与 $X_{\max(1,\lfloor1/|p|_\infty\rfloor)}$ 可比。事实上可先取绝对可和的亚临界序列，在正八分体内部作单调函数的对角抽取，按红外上界及左连续性辨认极限。对任意 $R\to\infty$，再抽子列使
$$
 g_R(p)=\widehat G(p/R)/X_R\longrightarrow g(p),\qquad
 \frac{c_*}{1+|p|_2^2}\le g_R(p)\le C_*(1+|p|_2^{-2})               \tag{5}
$$
几乎处处成立，界用于 $[-\pi R,\pi R]^3$。两个界由滑动红外和 $X_r$ 的单调性给出。这里的抽取只须使所有正有理坐标点上的值收敛，再用上下有理矩形夹逼，两侧极限几乎处处相等，因为单调函数在每条正对角直线上的跳跃集至多可数，跳跃的两侧值由沿该直线的极限给出。立方对称性保留。

记 $K,A$ 为乘子 $g,1/g$ 的连续空间算子，用 $\mathcal E(f,h)=\int\overline{\widehat f}\widehat h\,g^{-1}dp/(2\pi)^3$ 表示逆能量。对 Schwartz 函数，
$$
 \begin{aligned}
 R^{-3}X_R E(f_R)&\longrightarrow\mathcal E(f,f),\\
 (R^3 X_R)^{-1}\langle f_R,G h_R\rangle&\longrightarrow\langle f,K h\rangle,\\
 S_{tR}/X_R&\longrightarrow M(t)=\left\langle\mathcal F^{-1}g,
                   e^{-|x|_2^2/(2t^2)}\right\rangle \qquad(t>0).
 \end{aligned}                                                       \tag{6}
$$
确实，在放大频域上 $R^{-3}\widehat{f_R}(p/R)$ 为 $\widehat f$ 的周期求和，重叠尾有任意阶一致幂衰减。用 (5) 支配收敛即可。特别地，任意固定 $v\in C_c^\infty(H)$ 的 (1) 收敛到
$$
 2\langle w,v\rangle-\mathcal E(v,v)-\langle w,K(w-\vartheta w)\rangle.
                                                                    \tag{7}
$$

## 反射与逆能量

格点反射正性传给极限，对正半空间的实或复测试 $u$ 有
$$
 \langle u,K\vartheta u\rangle\ge0,\qquad
 \mathcal H(u):=-\mathcal E(u,\vartheta u)\ge0 .                    \tag{8}
$$
说明第二式。先把乘子 $g$ 换为 $g+\lambda$，$\lambda>0$。对半空间 $L^2$ 函数作归一化的偶、奇延拓 $J_\pm h=(h\pm\vartheta h)/\sqrt2$。对于半空间紧支光滑 $h$，偶延拓的 $K+\lambda$ 二次型不小于奇延拓的，因前者减后者为 $2\langle h,K\vartheta h\rangle$。这些光滑延拓在各自的二次型域中稠密。先在 Fourier 侧按权 $g+\lambda$ 作 Schwartz 逼近并对称化，再在实空间截掉无穷远和镜面薄层，误差的二次型由 (5) 控制在 $C_\lambda(\|e\|_1^2+\|e\|_2^2)$ 内。故对任意给定 $u$，比较两种符号下的
$$
 \sup_h\big\{2\operatorname{Re}\langle u,h\rangle-
                  \langle J_\pm h,(K+\lambda)J_\pm h\rangle\big\}
   =\langle J_\pm u,(K+\lambda)^{-1}J_\pm u\rangle
$$
即知偶延拓的逆能量不大于奇延拓的。令 $\lambda\downarrow0$ 得 (8)，对支在闭正半空间的 $H^1$ 函数也成立。

设所有非负 $v\in C_c^\infty(H)$ 的 (7) 都非正。取
$$
 V=K(w-\vartheta w),\qquad u=\mathbf1_H V .
$$
$V$ 为奇函数，且 $V\in H^1$，因为反射差在原点的 Fourier 变换为 $O(|p|_2)$，(5) 使 $|\widehat V|^2$ 在三维局部可积。其镜面迹为零，故 $u\in H^1$。格点上 $G^-\ge0$ 逐项成立，由[折叠不等式 (2)](../sector/fold.md)及自由极限即得。由 (6) 对非负测试取极限，$u\ge0$。在 $H^1$ 中可用非负紧支光滑函数逼近 $u$，先向正侧平移一点，再截断并用非负核平滑。由 (5) 可把 $v=u$ 代入 (7)。此时
$$
 \langle w,u\rangle=\tfrac12\mathcal E(V,V)
                   =\mathcal E(u,u)+\mathcal H(u).
$$
于是 (7) 恰为 $\mathcal H(u)$，由 (8) 得
$$
                         \mathcal H(u)=0 .                          \tag{9}
$$

## 一个正源迫使逆核局域

将 $p=(\omega,k)$ 分成法向和两个横向变量。对几乎每个 $k\ne0$，函数
$$
 g_k(\omega)=g(\omega,k),\qquad a_k(\omega)=1/g_k(\omega)
$$
分别有界和至多二次增长。它们的逆 Fourier 变换 $P_k=\mathcal F^{-1}g_k$ 和 $D_k=-\mathcal F^{-1}a_k$ 在正时间上都是反射正核，即对 $f\in C_c^\infty(0,\infty)$，
$$
                 \langle T,\bar f*f\rangle\ge0,\quad T=P_k,D_k.     \tag{10}
$$
这是把 (8) 用于法向测试乘任意横向 Schwartz 函数，再按横向频率局部化。可先取可数稠密的法向测试，再由连续性同时传给全部。星号为普通实线卷积。

给出一维细节。满足 (10) 的实温和分布 $T$ 在正开半轴上是非负递减函数，且若不恒零，便在每个开子区间上都有正积分。取支在 $(-\delta,\delta)$ 的偶的非负光滑单位积分核 $\rho_\delta$，作 $T_\delta=T*\rho_\delta*\rho_\delta$。用这些核的平移代入 (10)，知 $T_\delta(s+t)$ 在 $s,t>\delta$ 正定。故 $T_\delta$ 在 $(2\delta,\infty)$ 非负且满足
$$
 T_\delta((x+y)/2)^2\le T_\delta(x)T_\delta(y).
$$
若两点间有严格上升，向右等距迭代便至少指数增长，与卷积后至多多项式增长矛盾。因而递减。分布极限保持非负与递减，具体在任一紧子区间上，左边一个更小区间的积分控制上确界，再作单调函数抽取即可。若极限函数在某个开子区间为零，则对充分小的 $\delta$，$T_\delta$ 在其中某点 $x$ 为零，由中点式在 $((x+2\delta)/2,\infty)$ 恒零。重复即在 $(2\delta,\infty)$ 恒零，取极限得断言。

对 $P_k$ 还需原点的符号。正时间部分可积，连同偶延拓的密度记为 $p_k$。事实上任取 $0<\delta<L/4$，用偶的光滑截断 $\chi(t/L)-\chi(t/\delta)$ 测试 $P_k$，其中 $\chi$ 在 $[-1,1]$ 为一，在 $[-2,2]$ 外为零，随绝对值递减。此测试的 Fourier $L^1$ 范数一致有界，故由 $g_k$ 有界可控制 $2\delta\le|t|\le L$ 的积分。于是 $P_k-p_k$ 支于零，因 Fourier 有界只能是 $c_k\delta_0$。又 $\widehat p_k$ 在无穷远趋零，$g_k>0$ 几乎处处，故 $c_k\ge0$。

以 $b$ 在负侧延零，写
$$
 U_k=\mathbf1_{t>0}\big[P_k*(b-\vartheta b)\big].
$$
每个上述 $k$ 上，$U_k$ 非负，因 $p_k(t-s)\ge p_k(t+s)$ 对 $s,t>0$ 几乎处处成立。它是非零函数，因 $g_k>0$ 几乎处处且奇延拓非零。又 $U_k\in H^1$，由 $g_k$ 有界和奇延拓即知。$u$ 的横向 Fourier 变换为 $\widehat c(k)U_k$。由于非零紧支函数 $c$ 的 Fourier 变换为非恒零实解析函数（可取模平方），仅在零测集消失。将 (9) 写成横向积分，各项按 (10) 及 $H^1$ 逼近非负，因此几乎每个上述 $k$ 均有
$$
                   \langle D_k,U_k*U_k\rangle=0,                   \tag{11}
$$
其中配对由 Fourier 二次型连续延拓至 $H^1$。若 $D_k$ 在正时间上非零，取一个非负非零紧支光滑 $f\le U_k$ 支在正时间内部，利用一维连续代表即可做到。以非负紧支光滑函数在 $H^1$ 中逼近 $U_k-f$，加回 $f$。由正时间上的核非负，(11) 左边至少为 $\langle D_k,f*f\rangle>0$，矛盾。故 $D_k$ 只支于零。$a_k$ 必为偶二次以下多项式。

由立方对称，$1/g$ 对几乎每个其余两坐标，分别是各坐标的常数与平方的线性组合。故整体为这些单变量基函数的乘积的线性组合。可逐轴在任意中心立方体上作 $L^2$ 正交投影，三个投影交换，且不同立方体所得多项式在交集一致。再由 (5) 的二次增长限制及对称性得
$$
 \boxed{\quad 1/g(p)=m+a|p|_2^2,\qquad m,a\ge0,\quad m+a>0 .\quad}  \tag{12}
$$

## 局域核的两次放大比

当 $a=0$，$M(2t)/M(t)=1$。当 $a>0$，令 $s=\sqrt{m/a}$，由三维核 $e^{-s|x|_2}/(4\pi a|x|_2)$ 得
$$
 M(t)=\frac{t^2}{a} F(st),\qquad F(y)=\int_0^\infty u e^{-u^2/2-yu}\,du .
$$
$s=0$ 时比值恒为四。$s>0$ 时 $4F(2st)/F(st)$ 随 $t$ 严格递减。事实上 $-y F'(y)/F(y)$ 是权 $v e^{-v-v^2/(2y^2)}dv$ 归一后 $v$ 的均值，其对 $y$ 的导数为 $\operatorname{Cov}(v,v^2)/y^3>0$，故对数求导得到所需符号。三种可能均与
$$
 M(2)/M(1)\le\sqrt8\le M(4)/M(2)
$$
不相容。

若 (2) 失败，取非负 $C_c^\infty(H)$ 函数中按 $H^1$ 范数稠密的可数列。令 $R\to\infty$，每次令 (2) 的误差为 $1/n$，使前 $n$ 个测试的 $L_R$ 均小于 $1/n$。按 (5) 抽取后，(7) 在稠密列上非正，因而对所有非负光滑测试非正。由 (12) 与 (6) 得上述矛盾，证毕。

## 与随机删点的关系

取过点镜面对称的有限自由盒，按[单流折叠 (2)](../sector/fold.md) 抽取参数 $t$，设 $D$ 是正半盒中所有 $t_x=1$ 的点，$G_D$ 为该诱导子图的自由二点。按 Ginibre 单调性和 (2)，对非负 $w_R$ 有
$$
 \mathbb E\langle w_R,G_D w_R\rangle\le\langle w_R,G^-_{\rm box} w_R\rangle.
                                                                    \tag{13}
$$
这里 $G_D$ 向外延零。固定 $R$ 后取盒极限。若对 (3) 的半径和 (2) 的某个 $v$ 有支在 $D$ 的随机势 $u$ 满足
$$
 \limsup_{\rm box}\mathbb E E(v_R-u)=o(R^3/X_R),                      \tag{14}
$$
则 (1) 中前两项可以用 $u$ 的相同量取期望替代，误差为 $o(1)$。这是能量 Cauchy–Schwarz 和 (6)，第一项用 $|\langle w_R,v_R-u\rangle|^2\le\langle w_R,G w_R\rangle E(v_R-u)$。若还成立
$$
 \limsup_{\rm box}\mathbb E\left[
 2X_R\langle w_R,u\rangle-X_R^2 E(u)-\langle w_R,G_D w_R\rangle\right]
 \le o(R^3X_R),                                                       \tag{15}
$$
就得到 $L_R(v)\le o(1)$。其中 (14)–(15) 只需对同一个 $u$ 成立。若能使 $u\ge0$，(15) 也可限制在非负势。即使 $u$ 变号，(13) 的源仍固定非负。

特别地，取达到 (2) 的一个 $v_i$，在 (3) 的进一步子列上固定此指标，则 (14) 与 (15) 不能同时成立。这把问题缩小到该列上的纠正代价或单源删点误差，避开了对所有带符号源的折叠比较。两项尚未同时控制，故此处仍未得到全尺度平方泡图上界。
