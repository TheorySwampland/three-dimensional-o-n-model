# 自由态的两尺度估计

## 结论与临界点

在 $\mathbb Z^3$ 最近邻零场 XY 模型中先取**自由边界**热力学极限。使用点积归一化

$$
G_\beta(x)=\langle\cos(\theta_x-\theta_0)\rangle_\beta,\qquad
\langle s_0^i s_x^j\rangle_\beta=\tfrac12\delta_{ij}G_\beta(x).
$$

令 $Q_r=[-r,r]^3\cap\mathbb Z^3$，$X_r=\sum_{Q_r}G_\beta$，$A_r=X_r/r^3$，$B_r=\sum_{Q_r}G_\beta^2$。半径优先用整数。定义

$$
\beta_\chi=\inf\{\beta\ge0:\ \chi_\beta=\sum_x G_\beta(x)=\infty\}.
$$

以下证明给出 $1/3\le\beta_\chi<\infty$，$\chi_{\beta_\chi}=\infty$，指数衰减阈值为 $\beta_\chi$。对每个 $\beta\in[0,\beta_\chi]$ 一致有

$$
1\le r\le R\quad\Longrightarrow\quad
\frac{X_R}{R^2}\le C\frac{X_r}{r^2},\qquad
G_\beta(x)\le C A_R\le C\frac{X_r}{r^2 R}\quad (|x|_\infty=R).                 \tag{1}
$$

在 $\beta_\chi$ 另有

$$
G_{\beta_\chi}(x)\ge \frac{c}{(1+|x|_\infty)^2},\qquad X_R\ge cR.             \tag{2}
$$

(1) 的常数不需要 $\beta$ 的下界。证明不用周期态与自由态相同，也不用临界 Gibbs 态唯一。磁化阈值 $\beta_m=\inf\{\beta:m^+(\beta)>0\}$ 的等号 $\beta_m=\beta_\chi$ 未在此证明。[磁化阈值的扩展证明](sharpness/extension.md) 在 $\beta_\chi\le\beta\le\beta_m$ 也直接得到 (1)–(2)，无须假设两阈值相等。后文无下标 $G$ 默认在 $\beta_\chi$。

思路来自 [Aizenman–Duminil-Copin，§5.3、附录 A.3](https://arxiv.org/abs/1912.07973) 的 Ising 型滑动红外界。以下把证明改成自由态反射正性下的频率比较，用偶子格移频项的乘性界和立方块 Fejér 核避开另行引用临界红外界。XY 最近邻单分量及磁化率阈值的归一化可参照 [Duminil-Copin–Markar–Panis–Slade，§6.6](https://arxiv.org/abs/2605.21438)。该文的高维主定理没有用于 (1)–(2)。

## 自由态与两个方向的反射

有限图任意 $J_e\ge0$。对每个整数向量 $k$，$\langle \cos(k\cdot\theta)\rangle$ 非负，由边 Boltzmann 权展开为非负 Fourier 系数得到。两个这类余弦的协方差非负。取两独立副本，用 $(\theta,\theta')=(a+b,a-b)$ 代换，该环面满同态推前 Haar 为 Haar。协方差为两余弦差乘积的半个期望。权重为

$$
\prod_{uv}\exp\{2J_{uv}\cos(a_u-a_v)\cos(b_u-b_v)\}.
$$

逐边展开，每项是 $a,b$ 的同一个实积分的平方乘非负数，因余弦差等于 $-2\sin(k\cdot a)\sin(k\cdot b)$。这给出所需 Ginibre 单调性。于是自由态各 Fourier 矩随体积与耦合增加，极限与穷竭无关。正弦矩为零，故确定 Gibbs 极限；平移和格点对称性随之成立。固定 $x$ 的 $G_\beta(x)$ 是有限体积连续递增函数的上确界，故从左连续。

取坐标反射面 $x_i=h$，$2h\in\mathbb Z$，或对角反射面 $x_i\pm x_j=h$，$h\in\mathbb Z$。在反射对称的有限诱导子图做自由边界，再取极限。穿过顶点的面给出反射正性，因为给定面上自旋，两侧条件独立同分布（作镜像识别）。坐标半整数面则仅有镜面对边相连，核 $e^{\beta\cos(\theta-\theta')}$ 的 Fourier 系数非负，展开即得反射正性。

还需同侧比较。设 $u,v$ 在同侧，$\vartheta$ 是上述反射，则

$$
G_\beta(u-v)\ge G_\beta(u-\vartheta v).
$$

面上点给等号。在每个镜像对取 $(a_x+b_x,a_x-b_x)$，面上点只有 $a_x$。由反射对称，差值是 $2\cos(a_u-a_v)\sin b_u\sin b_v$ 的期望。镜像边对给上述 $a,b$ 乘积权重，接到固定面的边用 $b_y=0$，固定面内部仅含 $a$，自镜像横跨边给 $e^{\beta\cos 2b_x}$。把边对权重按幂展开，$a$ 积分非负。$b$ 积分把每个 $\cos(b_x-b_y)$ 展成 $\cos b_x\cos b_y+\sin b_x\sin b_y$。单点基准权重 $1$ 或 $e^{\beta\cos 2b_x}$ 分别关于 $\cos b_x,\sin b_x$ 对称，奇次项消失，余者非负。绝对收敛允许展开和积分互换。

写 $g(n)=G_\beta(ne_1)$。坐标反射给 $g$ 递减（含等号）和逐坐标向轴压缩的上界。对非负坐标 $(a,b)$，面 $x_i-x_j=a$ 把 $(a,b)$ 映到 $(a+b,0)$，原点与 $(a,b)$ 同侧。重复使用得到

$$
g(|x|_1)\le G_\beta(x)\le g(|x|_\infty),\qquad g(r)\le C X_r/r^3.                \tag{3}
$$

最后一步把半径 $\lfloor r/3\rfloor$ 的立方体内各项从下界为 $g(r)$。由 (3) 可先得粗略 $X_{2r}\le C X_r$。

## 频率比较

暂设 $\chi_\beta<\infty$。$\widehat G(p)=\sum_xG_\beta(x)e^{ip\cdot x}$ 连续。把坐标方向指定为时间，令

$$
c_n(q)=\sum_{z\in\mathbb Z^2}G_\beta(n,z)e^{iq\cdot z}.
$$

对固定 $q$，$c_n$ 实且 $c_{-n}=c_n$。时间 $0,-1/2$ 的反射正性分别给两个 Hankel 矩阵 $(c_{i+j})_{i,j\ge0}$、$(c_{i+j+1})_{i,j\ge0}$ 半正定。具体在每层取归一化横向平面波 $|D|^{-1/2}\sum_{z\in D}e^{iq\cdot z}\sqrt2\,s^1_{n,z}$，在有限层做线性组合，令方形 $D$ 增至全平面。绝对可和消去边缘。因而存在 $[0,1]$ 上正测度 $\rho_q$ 使 $c_n=\int t^n\,d\rho_q(t)$，$n\ge0$。可直接在多项式内积 $\langle z^i,z^j\rangle=c_{i+j}$ 上证明。乘 $z$ 的二次型由第二个矩阵非负。对每个多项式 $P$，$\|z^kP\|^2$ 有界且由 Cauchy–Schwarz 对数凸，故递减，乘 $z$ 是正压缩。取常向量 $1$ 的谱测度即可。这同时说明在无可和性要求时，轴向 $g(n)$ 也有这样的表示，只需改用单点横向向量。

$\sum_n|c_n|<\infty$ 排除 $t=1$ 原子，故

$$
\widehat G(\omega,q)=\int_{[0,1)}
 \frac{1-t^2}{(1-t)^2+2t(1-\cos\omega)}\,d\rho_q(t).
$$

于是 $\widehat G\ge0$，随每个 $|p_i|$ 在 $[0,\pi]$ 递减，$\omega^2\widehat G(\omega,q)$ 随 $\omega\in[0,\pi]$ 递增，后者用 $(1-\cos\omega)/\omega^2$ 递减。

在 $x_1+x_2$ 为偶数的子格取时间 $n=(x_1-x_2)/2$ 与空间 $z=((x_1+x_2)/2,x_3)$。该网格上的两种时间反射来自原格 $x_1-x_2=0,-1$ 反射。这里只限制观测点，没有删相互作用。重复上段，得

$$
H(p)=\widehat G(p)+\widehat G(p+\pi(e_1+e_2))
$$

是此子格 Fourier 和的两倍，故在固定 $p_1+p_2,p_3$ 时随 $|p_1-p_2|\in[0,\pi]$ 递减。若 $a,b\ge0$ 且 $a+b\le\pi/2$，折回 Brillouin 区后两个移频坐标的绝对值分别是 $\pi-a,\pi-b$，由坐标单调性

$$
2\widehat G(a,b,c)\ \ge\ H(a,b,c)\ \ge\ H(a+b,0,c)\ \ge\ \widehat G(a+b,0,c).
$$

令 $F(t)=\widehat G(te_1)$。用两次合并并用偶性得

$$
\tfrac14 F(|p|_1)\le\widehat G(p)\le F(|p|_\infty)\qquad(|p|_1\le\pi/2).          \tag{4}
$$

右边对整个 Brillouin 区成立。这里移频项不需要先验的点态红外上界。

## Fejér 核与滑动红外界

令 $K_r(p)=|Q_r|^{-1}|\sum_{x\in Q_r}e^{ip\cdot x}|^2$，用归一化 Haar 积分。则 $\int K_r=1$，$\|K_r\|_\infty\le C r^3$，且当 $|p|_\infty\le1/(12r)$ 时 $K_r\ge c r^3$，因为各相位差有统一上界。交叠计数给

$$
cX_r\le\int K_r\widehat G\le X_{2r}\le C X_r.
$$

下界考虑 $|x-y|_\infty\le r$ 即可。由 (4)，在该低频小立方体内 $\widehat G\ge F(1/r)/4$。另一方面在 $|p|_\infty\ge1/r$ 有 $\widehat G\le F(1/r)$，其余地方由 $\omega^2F(\omega)$ 递增得 $\widehat G\le F(1/r)/(r|p|_\infty)^2$（零点不影响积分）。这个上界对 $K_r\,dp$ 积分至多 $CF(1/r)$，因为维数 $3>2$。合得

$$
X_r\asymp F(1/r).
$$

再用 $\omega^2F(\omega)$ 递增，得 (1)。$\beta=\beta_\chi$ 时只需对有限和取左极限。该证明只依赖自由态反射与绝对可和区间，未输入临界磁化连续性。

进一步，对 $0<|p|_\infty\le1$，令 $r=\lfloor |p|_\infty^{-1}\rfloor$，则 $\widehat G(p)\asymp X_r$。在 $|p|_1\le\pi/2$ 由 (4) 与同一单调性得到，离开零点的下界可逐坐标使用积分核的分母比，比较从固定正角到 $\pi$ 的值。具体先在 $(1/4,1/4,1/4)$ 由 (4) 下界为 $F(3/4)/4$，再把三个角分别增到 $\pi$，每一步损失至多 $16\pi^2$。因此高频处 $\widehat G$ 有统一正下界。由 (1) 还有频率可积上界 $C|p|_\infty^{-2}$。在临界点，Bochner 测度为对偶环面上具有同样几乎处处上下界的密度乘 Haar，取 $\beta\uparrow\beta_\chi$，按任意固定频率环带上 (4) 的界及测试函数极限传递即可。故没有留在原点的额外原子。

## 首次越界与临界下界

以下给出 XY 版 Simon–Lieb 的所需形式。可比较 [Graham，§2 与附录 A](https://hexagonmath.org/pdf/2612.03136v1) 的有标记游走分解。用以下有限图论证只取分解恒等式，无须该预印本的高维估计。

对于非负无向耦合 $J$，令 $J[x,s]$ 把入射到 $x$ 的边权乘 $\sqrt s$，$s\in[0,1]$，令 $Z$ 为配分函数。对 $i=\mathbf1_{\{x=y\}}$，

$$
Z(J)G_J(x,y)= i\int_0^1 Z(J[x,s])\,ds+
\sum_{z\sim x}\frac{J_{xz}}{2}\int_0^1 s^{i/2} Z(J[x,s])G_{J[x,s]}(z,y)\,ds.  \tag{5}
$$

展开 $e^{J_{uv}\cos(\theta_u-\theta_v)}$ 为两个方向的箭头，权重 $(J_{uv}/2)^k/k!$，保留每点净出量 $\delta_x-\delta_y$。若 $x$ 有 $k$ 个到达，则可在 $k+1-i$ 个出发和 $i$ 个停止选择中均匀选择。删一条出发箭头后，$x$ 剩余度为 $2k-i$，乘 $s^{i/2}$ 后恰给积分 $\int_0^1s^k ds$；停止时度为 $2k$。出发的重数消去阶乘，得 (5)。路径迭代逐总次数有限终止，因每走一步消耗一支箭头。系数非负使求和合法。

若 $x\in S$ 且 $y\notin S$，逐条路径在首次离开 $S$ 的有向边 $u\to v$ 处断开。尾段归一化两点函数由单调性至多 $G_J(v,y)$。前段连同在 $u$ 的这次标记，是以 $u$ 为目标在 $S$ 内停止的路径权，乘 $J_{uv}/2$ 与一个配分比修正。确切说，前段每一步沿当前边取一半权重，在当前点作 $[0,1]$ 标记并弱化。原有越界边的弱化因子恰为此前在 $u$ 的每个标记的平方根乘积，等于把目标改为 $u$ 时 (5) 的全部额外因子；此前从未到过 $v$。若把所有标记造成的弱化写成 $J'_e=d_eJ_e$，$d_e\in[0,1]$，则

$$
\frac{Z(J')}{Z(J)}\le\frac{Z(J'_S)}{Z(J_S)} .
$$

确实，沿同时增大 $S$ 外耦合的路径，左式对数关于任一外耦合的导数为 $d_eG_{J'}(e)-G_J(e)\le0$。所以求和得到

$$
G_J(x,y)\le\sum_{u\in S,\ v\notin S}\frac{J_{uv}}2\,G_{J_S}(x,u)\,G_J(v,y).      \tag{6}
$$

这也适用于有限图经穷竭的自由极限。直接由 (5) 得 $G_J\le I+(J/2)G_J$ 逐项成立，$\beta<1/3$ 时有限图行和一致有界。另一方面若 $\chi_\beta$ 处处有限，由 (1) 得所有 $\beta$ 下 $G_\beta(x)\le C/|x|_\infty$。固定大 $x$，有限路径 $0\to x$ 上两点函数在 $\beta\to\infty$ 时趋 $1$，单调性给矛盾。故 $\beta_\chi$ 有限。

设 $S$ 为含原点有限集，记 $\Phi_\beta(S)=(\beta/2)\sum_{u\in S,v\notin S,u\sim v}G_{\beta,S}(0,u)$。若 $\Phi_\beta(S)<1$，对每一步平移 $S$ 并迭代 (6)，每步位移有界而总权重收缩，得到指数衰减。该条件有限体积连续，因而在 $\beta_\chi$ 及其右侧不可能出现。当 $\chi_\beta<\infty$ 时，$S=Q_r$ 的 $\Phi_\beta(S)$ 由 $3\beta$ 乘全空间单层和控制，趋零。因此 $\beta_{\exp}=\beta_\chi$，临界磁化率发散。把外界统一固定在同一角度等价于加一个转动的公共点并把每条越界边接到此点，因全局旋转不影响点积。用 (6) 对该点有 $m_r^+\le\Phi_\beta(Q_r)$，故 $\beta_m\ge\beta_\chi$。

最后 $1\le\Phi_\beta(Q_r)\le 3\beta(2r+1)^2 g(r)$，对所有 $\beta\ge\beta_\chi$ 成立。取 $\beta_\chi$ 并用 (3) 与求和即得 (2)。

## 纪录尺度与反射块

(1)–(2) 先给下列无条件子列。取任意 $0<\alpha<1$，使 $X_R/R^\alpha$ 在二进半径上创历史纪录，则有无穷多个 $R$，且

$$
X_s/X_R\le C(s/R)^\alpha\quad (1\le s\le R).
$$

还可取 $\alpha=1$ 并把纪录放宽为截至 $R$ 的最大值的固定正比例。若 $X_{2^k}/2^k$ 无界，取真纪录；有界时由 (2) 全部尺度都可以。由此选到一列 $R\to\infty$ 使

$$
X_s/X_R\le C s/R\quad (1\le s\le R),\qquad
c_L A_R\le G(x)\quad (|x|_\infty\le LR,\ L<\infty).                           \tag{7}
$$

证明第二式。取固定的充分小二进数 $a>0$ 使 $X_{aR}\le X_R/2$，故 $g(aR)\ge cA_R$。由 (3)，$g(aR/2)\le C_a A_R$。轴向谱矩给 $\log g$ 的凸性（$g>0$ 可由单路径比较），所以从 $aR/2$ 到 $aR$ 的平均对数下降率控制后续各步，得 $g(\lceil 3LR\rceil)\ge c_L A_R$。用 (3) 即成。由 (1) 与 (7)，$t=(1+|x|_\infty)/R$ 时

$$
G(x)/A_R \le C
\begin{cases}
t^{-2},&t\le1,\\
t^{-1},&t\ge1.
\end{cases}
$$

因而 $X_R^{-1}\sum_xG(x)\delta_{x/R}$ 的每个局部弱极限在原点没有原子，在每个固定闭环带上与 Lebesgue 测度双向比较。对于尺度 $1/R$、以 $(R^3X_R)^{-1/2}$ 乘格点和的单分量场，两块固定非负紧支撑非零连续测试的协方差有统一正下界，包括相距正距离的镜像块。若两块相距 $D\ge1$、支撑半径有界，协方差的上界为 $C/D$；此上界经 (1) 对所有尺度成立。两点之外的聚簇还需相应的高阶关联控制。

## 平方泡图接口

(1) 和 Cauchy–Schwarz 给

$$
cD_R\le B_R\le CR,\qquad B_R-B_{\lfloor R/2\rfloor}\le C D_R,\qquad D_R=X_R^2/R^3 .
$$

在 $B_R/R^\delta$ 的真二进纪录半径，或在 $D_R/R^\delta$ 的真二进纪录半径，均有 $B_R\le C_\delta D_R$。前者由末壳占比 $1-2^{-\delta}$，后者按壳几何求和。这与 [Ising I 的平方泡图入口](https://hexagonmath.org/pdf/2612.02172v1) 及[公开源码](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Record/Basic.lean) 的思路一致。需要进一步证明这两种纪录之一无界，或直接证全尺度的严格下比界 $X_R/X_r\gtrsim(R/r)^{3/2+\varepsilon}$。(7) 本身还不够。

反过来，假若 $B_R\le C D_R$ 在所有尺度成立，则 $X_{\lfloor aR\rfloor}\le C'a^{3/2}X_R$（$aR\ge1$）由 Cauchy–Schwarz 得到。此时 (7) 的对数凸性证明适用所有尺度，故 $B_R-B_{\lfloor R/2\rfloor}\ge cD_R\ge c'B_R$。二进迭代得 $B_R/B_r\gtrsim(R/r)^{2\varepsilon}$，即上述严格下比界。因此全尺度平方泡图上界与此严格下比界等价。

除 Ginibre 单调性、显式镜像角分解和 (5)–(6) 外，频率、纪录和等价性论证只用反射正性、立方对称和已列双点性质。它们在 Ising 也适用。迁移到 $N>2$ 时需重新给出对应点积单调性、空间两点比较与越界不等式，本文没有把这些要求自动推给该模型。
