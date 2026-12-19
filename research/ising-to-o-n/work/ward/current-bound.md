# 从高斯磁迹读出自由角流的精确下界

取[磁谱与角流谱](step.md)的三维临界 XY 自由态，$A,H,b,K$ 同该页。设沿尺度列 $R\to\infty$，
$$
 \frac{A(2R)}{A(R)}\to1,\qquad
 s\,b(s)\le C (R/s)^\gamma
 \quad(1\le s\le R),\qquad 0<\gamma<1/2 .
\tag{1}
$$
若有更好的上界，可将 $\gamma$ 增至该范围。第二项是本页另外的流谱输入，特别包括全尺度 $b(s)\le C/s$。第一项蕴含磁场及其平面迹趋于两个独立的高斯自由场及其迹，见[共同平台](step.md#磁谱平方泡与共同平台)和[切片](twist.md#物理层的磁迹)。

**结论。** 对时间轴 $e_0$，$K_{00}$ 的法向位移有
$$
 \boxed{\qquad
 \liminf_R R^4 K_{00}(\lfloor R\rfloor e_0)\ge \frac{1}{8\pi^2}.
 \qquad}
\tag{2}
$$
右端是每个实分量以任意相同正振幅归一的自由复标量，在旋转角按弧度计时的电流二点系数。下文同时给出磁二次态和缝流的混合极限及整个正时间的反射二次型下界。未假设格点流本身已给出仅由磁场读取的局域态。

## 时间零

令 $a_R=H(R)$。对时间为整数 $m$ 的层，切向实窗 $f,g$ 先取光滑紧支，记
$$
 S_{R,m}^i(f)=(R^3a_R)^{-1/2}\sum_z f(z/R)s_{m,z}^i,\qquad
 W_m(f,g)= S_{R,m}^1(f) S_{R,m}^2(g).
$$
定义
$$
 B(\xi)=\sum_z\xi(z/R)j_{(0,z),(1,z)},\qquad
 C(f,g)=\int \overline{\widehat f(p)}\widehat g(p)\frac{c_0}{|p|}
                  \frac{d^2p}{(2\pi)^2}.
$$
$\xi$ 为实光滑紧支窗，$C$ 是高斯迹的单分量协方差，此处 $c_0=1/4$。令 $D_\xi$ 为只在第 $1$ 层按角速度 $\xi(z/R)$ 作内部转动的微分。对任何第 $1$ 层磁多项式 $W$，分部积分和关于第 $1$ 层的反射给
$$
 2 E[B(\xi)W]=E[D_\xi W]-E[L(\xi)W],\qquad
 L(\xi)=\sum_{j=1,2}\sum_z [\xi((z+e_j)/R)-\xi(z/R)]j_j(1,z).
\tag{3}
$$
两条法向邻边的贡献相同，故有因子二。

先给出统一时间连续性。对 $1\le s\le R$，
$$
 \|S_{R,m+s}^i(f)-S_{R,m}^i(f)\|_2\le C_f(s/R)^{1/4},
 \qquad
 \|W_{m+s}(f,g)-W_m(f,g)\|_2\le C_{f,g,\alpha}(s/R)^\alpha
\tag{4}
$$
对任意 $\alpha<1/4$ 成立。第一式的平方至多为
$$
 \frac{C_f}{R a_R}\sum_{|y|\le C_fR}|g_0(0,y)-g_0(s,y)| ,
$$
$g_0$ 表示格点自旋点积二点。对 $|y|\le 2s$ 用 $g_0(x)\le C a_R R^{1/2}(1+|x|)^{-3/2}$。对更远的 $y$，沿最大切向坐标留出空带，利用[联合谱锥](flux/cone.md)和时间反射偶性，两步差分望远镜给该界再乘 $C(s/|y|)^2$。对角附近的和与其余的和皆至多 $C a_R \sqrt{Rs}$。每个单层磁窗由 Wick 和平面可积性有任意固定阶的矩界。第一式与这些界插值至略大于二，再对乘积用 Hölder 即得第二式。

$\|L(\xi)\|_2\le C_\xi$，因为真实角流的谱有统一上界，系数平方和有界。固定 $d>0$ 时，将 $W$ 换成 $W_{1+\lfloor dR\rfloor}$，其与 $L$ 的配对趋零。事实上将 $L$ 的每条切向键投影到相距 $dR/2$ 的半空间，范数至多 $C_d R^{-3/2}$，这是[角流三次界](../infrared/decay.md)和反射 Cauchy–Schwarz。所有系数的绝对和为 $O(R)$。再由 (4) 令 $d\downarrow0$，得 $E[L W_1]\to0$。于是
$$
 \lim_R E[B(\xi) W_1(f,g)]
   =\tfrac12\{ C(f,\xi g)-C(\xi f,g)\}=:T_\xi(f,g).
\tag{5}
$$
这里用了 $D\,s^1=-s^2$、$D\,s^2=s^1$。

## 缝流的有隙范数

令 $\Pi_l$ 表示时间 $l$ 的整层。对 $1\le m\le R$，
$$
 \left\|E[B(\xi)\mid\Pi_m]\right\|_2^2
 \le C_\xi\left(m b(m)+\int_m^R b(s)ds+R b(R)\right)
 \le C_\xi'(R/m)^\gamma .
\tag{6}
$$
证明先取 $m\ge2$。给定 $\Pi_m$ 两侧独立，时间反射翻转缝方向，故左边等于
$$
 \sum_{z,w}\xi(z/R)\xi(w/R)K_{00}((2m-1)e_0+w-z).
$$
当 $m=1$，缝右端就在整层上，仍是相同公式。对 $t\ge1$ 有
$$
 \sum_y K_{00}(te_0+y)=0 .
\tag{7}
$$
确实该和绝对收敛；在非零横动量 $q$ 上写成对 $\omega$ 积分的时间 Fourier 系数，令 $q\to0$，由谱一致有界、离零连续及纯法向动量上 $\widehat K_{00}(\omega,0)=0$，支配收敛即得。用 (7) 把双和中权换成 $-\tfrac12(\xi(z/R)-\xi(w/R))^2$。固定位移 $y$ 后权的绝对和至多 $C_\xi\min(|y|^2,R^2)$。由[角流点态上界](step.md#从平面绝对和到各向点态上界)的 $b$ 版本，按 $|y|\le m$、$m<|y|\le R$ 及 $|y|>R$ 求和即得 (6)。对 $m>R$ 可用条件期望的压缩性。

取 $\gamma/2<\alpha<1/4$。结合 (4)、(6) 与[整层 Markov 性](../ising-ii/plane.md#整层-markov-性)，
$$
 |E[B(\xi)(W_{m'}-W_m)]|\le C(m/R)^{\alpha-\gamma/2},
 \qquad 1\le m\le m'\le2m,\quad m\le R.
$$
从一层按二进倍数望远镜，因此对 $0<d<1$，
$$
 \limsup_R |E[B(\xi)W_{1+\lfloor dR\rfloor}(f,g)]
                         -T_\xi(f,g)|
           \le C d^{\alpha-\gamma/2}.
\tag{8}
$$
(4) 至 (8) 对 $f,g$ 分别用平面 Poisson 半群 $P_t=e^{-t\sqrt{-\Delta_y}}$ 作用后也成立，常数可在 $t$ 的有界集一致。确实 $P_t$ 是平移的概率混合，允许任意实平移，单窗范数估计对这些平移一致。两窗的平移可分别积分；$T_\xi$ 有相同的连续性。非紧支时先截断所用平移分布的尾，再应用 Minkowski。这也给出了使用这类窗的格点定义。

## 正时间的精确配对

对每个固定 $t>0$，
$$
 \lim_R E[B(\xi) W_{1+\lfloor tR\rfloor}(f,g)]
       =T_\xi(P_t f,P_t g).
\tag{9}
$$
为证，固定 $0<d<\min(t,1)$。把 $W_{1+\lfloor tR\rfloor}(f,g)$ 换成
$W_{1+\lfloor dR\rfloor}(P_{t-d}f,P_{t-d}g)$。两者之差关于时间约为 $dR/2$ 的镜面，其反射平方范数趋于零。确实每个镜像词都由若干固定时间的平面磁窗组成。这些窗联合趋于对应的高斯迹，证明与[切片](twist.md#物理层的磁迹)相同，任意有限阶矩由 Wick 一致可积。高斯极限中给定 $d/2$ 处的整层后两侧独立，任一窗的预测由 $P_{t-d/2}$ 给出。因两种颜色独立，乘积的预测也是两个预测的乘积。半群性使两读数在该层有相同预测，故反射平方为零。另一端 $B(\xi)$ 的反射范数按 (6) 有界，替换误差随 $R\to\infty$ 消失。再用 (8) 送 $d\downarrow0$ 得 (9)。

## 向磁二次态投影

取 $s>0$，定义
$$
 D_R(n,\xi)=\sum_{z,w}\xi(z/R)\xi(w/R)K_{00}(n e_0+w-z).
$$
对任一整数列 $n/R\to s$，
$$
 \begin{split}
 \liminf_R D_R(n,\xi)&\ge D_{\rm free}(s,\xi),\\
 D_{\rm free}(s,\xi)&=
 \frac14\iint\frac{(|p|-|q|)^2}{|p||q|}\,
 |\widehat\xi(p+q)|^2 e^{-s(|p|+|q|)}
                    \frac{d^2p\,d^2q}{(2\pi)^4}.
 \end{split}
\tag{10}
$$
先取奇数 $n=2m-1$，左边为 (6) 左边的下极限。把第 $m$ 层的测试取为 $W_m(f,g)$ 的有限线性组合。由 (9) 及 (4)、(6)，得到 $T_\xi(P_{s/2}f,P_{s/2}g)$ 的相应组合。该层测试的普通二阶范数趋于高斯二次态范数。两颜色独立，按 Fourier 变换它就是两个权 $c_0/|p|$ 的张量积 $L^2$ 范数。所述线性泛函的 Lebesgue Fourier 核为
$$
 \tfrac12(c_0/|p|-c_0/|q|)\,
       \widehat\xi(-p-q)e^{-s(|p|+|q|)/2}
$$
至一个共同符号。平方后除回两个协方差权，得 (10)。取上确界合法，因为光滑紧支测试的有限张量和在该空间中稠密，可先在离零频率紧集上逼近，再对逆变换的 Schwartz 函数作空间截断。得到的核具有实测试所需的共轭对称性。一般 $n$ 可用[时间正系数](step.md#从平面绝对和到各向点态上界)的单调性向上取到下一奇数。相同论证可对任意有限组正时间的缝和不同切向窗先作线性组合，右侧改为在取平方前对相应的热因子与窗求和。

取非负质量一的小窗 $\xi$，由平面正定性
$D_R(n,\xi)\le (\sum_z \xi(z/R))^2 K_{00}(n e_0)$。
先取 $s=1$ 的下极限，再将窗缩到一点，支配收敛给
$$
 \liminf_R R^4 K_{00}(\lfloor R\rfloor e_0)
 \ge \frac1{4(2\pi)^2}\int_0^\infty\int_0^\infty
           (u-v)^2 e^{-u-v}\,du\,dv=\frac1{8\pi^2}.
$$
这就证明了 (2)。

## 横向谱的常数

在相同输入 (1) 下还有
$$
 \boxed{\qquad \liminf_R R b(R)\ge 1/16 .\qquad}
\tag{11}
$$
记 $F_K(q)=\widehat K_{00}(0,q)$，$q\in\mathbb R^2$，$\xi_R^\wedge(q)=R^{-2}\sum_z\xi(z/R)e^{-i q\cdot z/R}$。对每个横动量，$K_{00}$ 的各时间 Fourier 系数非负，包括零步。于是
$$
 R\int_{[-\pi R,\pi R]^2} F_K(q/R)|\xi_R^\wedge(q)|^2
                          \frac{d^2q}{(2\pi)^2}
 \ge \frac2R\sum_{n\ge1}D_R(n,\xi).
$$
用 Fatou 及 (10)，右边下极限至少为
$$
 2\int_0^\infty D_{\rm free}(s,\xi)\,ds
 =\frac1{16}\int |q|\,|\widehat\xi(q)|^2\frac{d^2q}{(2\pi)^2}.
\tag{12}
$$
给出常数的核对。令 $r^2=s^2+|y|^2$，$g(s,y)=1/(4\pi r)$ 的切向 Fourier 变换是 $e^{-s|p|}/(2|p|)$。展开 (10) 的分子，卷积转成乘积，得切向配对核
$$
 2(g\partial_s^2g-(\partial_s g)^2)
 =\frac1{8\pi^2}\left(\frac{2s^2}{r^6}-\frac1{r^4}\right).
$$
每个 $s>0$ 时其切向积分为零，可在 Fourier 积分中以 $\cos(q\cdot y)-1$ 代替指数。乘此因子后在 $s,y$ 上绝对可积。按全时间积分得到 $-1/(32\pi|y|^3)$；再用
$\int_{\mathbb R^2}(1-\cos(q\cdot y))|y|^{-3}d^2y=2\pi|q|$，
后式先对垂直 $q$ 的坐标积分，再用一维正弦积分即可。这证明 (12)。

最后取一列使 $Rb(R)$ 趋于下极限 $l$。由[纯横向谱比较](step.md#从平面绝对和到各向点态上界)，有 $RF_K(q/R)\le C(1+|q|^2)$。在 $q$ 接近 $(\pm1,0)$ 时，先按坐标反射取绝对值，再沿面对角 $e_1-e_2$ 集中到一轴，如该文 (10)，得到
$$
 F_K(q/R)\le k(|q|_1/R)+C|q|^2/R^2 .
$$
由 $k$ 对 $2-2\cos t$ 的凹性，在半径 $d$ 的上述两邻域内，$RF_K(q/R)$ 的上一致极限至多 $(1+C d)l$。在 (12) 的左侧取越来越宽的光滑紧支窗乘 $\cos y_1$ 并归一到二阶范数一，连续 Fourier 平方质量集中到这两点。每个窗固定时先取格点极限，尾部由离散分部求和的快速衰减控制。随后放宽窗口、再令 $d\downarrow0$，得 $l\ge1/16$。

本页下界没有假设低能空间全部由磁场生成。若还有正交于磁二次态的贡献，投影不等式可为严格。历史上界 (1) 控制的是缝流作用于时间趋零的磁二次态时的误差，尚未从磁谱的单步条件单独推出。
