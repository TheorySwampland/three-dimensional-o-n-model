# 平坦磁谱下整片过去的振幅预测消失

三维最近邻零场铁磁 XY，$\beta=\beta_\chi$，先取自由盒的全空间极限。记
$$
 z_v=e^{i\theta_v},\quad q_v=\Re z_v^2,\quad
 G(v)=\langle z_v\bar z_0\rangle,\quad K(v)=\langle z_v^2\bar z_0^2\rangle,
 \quad g(t)=G(te_1),\quad k(t)=K(te_1).
$$
令 $\Pi=\{v_1=0\}$，$\mathcal S_-$ 为 $v_1\le0$ 的全部自旋生成的 $\sigma$ 代数，
$\mathcal A_-$ 为同一半空间全部 $q_v$ 生成的 $\sigma$ 代数。由于 $q_v=2(\Re z_v)^2-1$，后者给出两个分量的全部振幅。取 $x=Re_1$，$y=-x$。

**定理。** 设[磁谱单步降幅](exponent.md)中的轴向磁谱量 $S(R)$（该文记作 $H(R)$）在全部二进半径满足 $S(2R)/S(R)\to1$。则在[半空间预测](interfaceprediction.md)选出的无穷列半径上有
$$
 \boxed{\quad
 \frac{\|\mathbb E[q_x\mid \mathcal A_-]\|_2^2}
      {\|\mathbb E[q_x\mid \mathcal S_-]\|_2^2}\longrightarrow 0,\qquad
 \|\mathbb E[q_x\mid \mathcal S_-]\|_2^2=\tfrac12 k(2R).
 \quad}                                                               \tag{1}
$$
此前只得比值不超过 $1-c$。这里同时探测界面磁化的两个实分量。全预测的平方加权改变磁化的分布，在合适的界面窗上，极限密度在原点消失。全预测与截断振幅预测的乘积加权却保持原来的高斯分布。两者在原点附近的 Cauchy–Schwarz 不等式就迫使比值趋零。

## 输入与归一

写 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$a=|Q_R|^{-1}\sum_{Q_R}G$，$b^2=k(2R)$。本页使用归一化变量
$$
 V=b^{-1}\mathbb E[q_x\mid\mathcal S_-],\qquad
 U=b^{-1}\mathbb E[q_x\mid\mathcal A_-].
$$
[半空间预测 (2)–(5)](interfaceprediction.md)及[平坦磁谱](projectionlimit.md)给出以下输入。

* 可以取 $R=2^j$ 使 $w_i=2^{3i}k(2^i)$ 满足 $w_j\to\infty$ 和 $w_i\le 2^{|i-j|/4}w_j$ 对所有 $i\ge0$ 成立。在这些半径上，$g(2R)\asymp a$，$k(R)\asymp b^2$。每个固定 $0<c<D<\infty$ 下，
$$
 \sup_{cR\le |x-p|_\infty, |x-t|_\infty\le DR}
 |\langle z_x^2\bar z_p\bar z_t\rangle|=o(ab)                            \tag{2}
$$
其中两个距离都在指定区间，允许 $p=t$，亦可把 $x$ 换成 $y$。
* [无限平面 Markov 性](../ising-ii/plane.md)给出 $\mathbb E[V^2 D]=b^{-2}\langle q_x q_y D\rangle$ 对所有有界界面测试 $D$ 成立。因而 $\mathbb E V^2=1/2$，$\mathbb E U^2\le1/2$，且
$$
 \lim_{T\to\infty}\limsup_R\mathbb E[U^2\mathbf1_{|U|>T}]=0.             \tag{3}
$$
* 在任意子列上可再取子列，使 $z$ 按 $a^{-1/2}$ 归一的三维光滑平均按全矩收敛于圆对称复无质量高斯自由场，复协方差核为 $C/|u-v|_2$，其中 $0<C<\infty$。而 $G(v)\le C_D a (R/(1+|v|_\infty))^{9/8}$ 在 $|v|_\infty\le DR$ 上成立。临界性在这里以及前述半径的选取中使用，一般有序相不满足这一组输入。

以下先固定这样一条子列。对非负光滑紧支撑非零函数 $f$，定义界面窗
$$
 M=\sum_{i\in\Pi} f_i z_i,\qquad f_{(0,p)}=\frac{f(p/R)}{R^2\sqrt a}
 \quad (p\in\mathbb Z^2),\qquad X=\Re M,\quad Y=\Im M .
$$
常数可以依赖 $f$ 和固定的矩阶、测试参数，但与 $R$ 无关。

## 全预测的平方加权

置
$$
 v=C\iint \frac{f(s)f(t)}{|s-t|_2}\,ds\,dt,\qquad
 m=C\int\frac{f(s)}{\sqrt{1+|s|_2^2}}\,ds,\qquad d=C/2,\qquad
 \rho=\frac{m^2}{dv}.
$$
令 $\gamma_v$ 为 $\mathbb E|Z|^2=v$ 的中心圆对称复高斯分布。将证明普通分布和加权分布的弱收敛
$$
 \mathcal L(M)\Rightarrow\gamma_v,\qquad
 \mathbb E[V^2\mathbf1_{\{M\in dz\}}]
 \ \Rightarrow\ \tfrac12(1-\rho+\rho |z|^2/v)\,\gamma_v(dz).            \tag{4}
$$

先说明普通端的极限。对每个固定的 $p\ge0$，
$$
 \langle |M|^{2p}\rangle\to p!v^p,\qquad
 a^{-1}\langle z_x\bar z_y|M|^{2p}\rangle
 \longrightarrow d p!v^p+p\,p!m^2 v^{p-1}.                           \tag{5}
$$
第二式右端是 Wick 配对，$p=0$ 时第二项取零。这里把[半空间预测 (6)](interfaceprediction.md)的逼近写到任意固定阶。由普通复 Wick 上界（[开迹交换 (4)](isolation.md)逐对抽出），
$$
 \mathbb E |M|^{2p}\le p! C_f^p,\qquad
 \langle z_u\bar z_{\vartheta u}|M|^{2p}\rangle\le C_{f,p}a
 \quad (|u-x|_\infty\le R/4)
$$
其中 $\vartheta$ 为 $\Pi$ 反射。这里用了 $9/8$ 次幂上界在二维局部可积，以及 $\langle z_u\bar M\rangle=O_f(\sqrt a)$。将 $M$ 沿第一坐标平移 $l$ 个格距，$0\le l\le\eta R$，平方误差至多 $C_f(\eta+1/R)^{7/8}$。事实上对切向差 $(t,h)$，$t\ge0$，用坐标和对角面比较
$$
 0\le G(0,t,h)-G(l,t,h)\le G(0,t,h)-G(0,t+l,h).
$$
每个位移的系数至多 $C_f/(R^2 a)$。在 $t\ge0$ 上求和留下头 $l$ 项，再用 $9/8$ 次幂界对 $h$ 求和即得。故可把界面窗换成厚 $\eta R$ 的平均窗，高阶误差由一致的更高矩和插值控制。

对第二式先把 $x,y$ 各换成半径 $\eta R$ 的立方平均。由平面 Markov 性和凸性，
$$
 \|\mathbb E[z_x-z_u\mid s_\Pi]\|_2^2\le C'\eta a
 \quad (|u-x|_\infty\le\eta R,\ 0<\eta<1/4).
$$
切向移位用 $G(2Re_1+w)\ge g(2R+|w|_1)$，轴向移位用 $g(2R)+g(2R+2l)-2g(2R+l)$，两者均用 $g(R)\le C'a$ 控制斜率。故将 $|M|^{2p}$ 先截于 $B$，移动两端的误差至多 $C' B\sqrt\eta a$。尾部至多 $C_{f,p}a/B$，由前述带权矩界取 $2p$ 阶和条件 Cauchy–Schwarz 得到。固定两端的平均半径后再让界面增厚，取三维极限，依次把界面厚度和两端平均半径送到零。体积指标可用光滑函数逼近，二点可积界和高矩保证误差趋零。极限协方差按同样的可积界收敛，得到 (5)，也得到 $\langle z_x\bar M\rangle/\sqrt a\to m$。用 $\|\mathbb E[z_x\mid s_\Pi]\|_2^2=g(2R)$ 得 $\rho\le1$。

下面对任意 $r,s\ge0$，记 $D=M^r\bar M^s$。有
$$
 \begin{aligned}
 \langle z_x^2\bar z_y^2 D\rangle
   &=\frac{b^2}{g(2R)}\langle z_x\bar z_y D\rangle+o(b^2),\\
 \langle z_x^2 z_y^2 D\rangle&=o(b^2).                                \tag{6}
 \end{aligned}
$$
说明窗端可能重合时的交换。首式只需处理 $r=s=p$。按[平坦磁谱 (3)](projectionlimit.md)的两向交换，乘上 $g(2R)$ 后，余项第一因子为 $\langle z_x^2\bar z_y\bar M\rangle=o(b\sqrt a)$ 或其镜像，由 (2) 及 $\sum f_i=O_f(a^{-1/2})$ 得。第二因子有一枚双荷、一枚对侧普通端和 $2p-1$ 枚窗端。对真空抽出双荷的两个伙伴，若含对侧端则三点为 $o(b\sqrt a)$，若只含窗端则为 $o(b)$ 且剩余对侧端配到窗的费用为 $O(\sqrt a)$。其他普通配对均有界。故除以 $g(2R)$ 后误差为 $o(b^2)$。次式只需 $s=r+4$，对真空依次抽出两枚同号双荷的伙伴，每次均只能取两个窗负端，各付 $o(b)$。所有抽取按端头标签实施，剩余窗端用普通 Wick 上界。这证明了 (6)，共轭式亦然。

将 $q_x q_y$ 展开，(5)–(6) 和反射恒等式给出 $\mathbb E[V^2 M^r\bar M^s]\to0$ 当 $r\ne s$，以及
$$
 \mathbb E[V^2 |M|^{2p}]\longrightarrow \tfrac12 p! v^p(1+p\rho).
$$
这些就是 (4) 右侧的矩。极限测度具有高斯尾，矩确定，较高矩给出紧性及逐阶一致可积性，故 (4) 成立。

## 两个分量的联合测试与交叉加权

固定 $T>0$，置 $\psi(t)=\max(-T,\min(T,t))$，再取子列使
$\mathbb E[U\psi(U)]\to L_T\ge0$。则有符号测度满足
$$
 \mathbb E[V\psi(U)\mathbf1_{\{M\in dz\}}]\Rightarrow L_T\gamma_v(dz).
                                                                         \tag{7}
$$
注意 $M$ 依赖符号，无法直接在 $M$ 给定后把 $V$ 投影成 $U$。

取任意实数 $\xi,\zeta$，作测试
$$
 D=\cos(\xi X)\cos(\zeta Y),\qquad A=\cosh(\xi X)-\cosh(\zeta Y).
$$
先在有限自由盒中给定全部 $q$。由[振幅格条件](../switch/observation.md)，两种符号是条件独立的零场铁磁 Ising 系，第一种的耦合随 $q$ 递增，第二种递减。记 $D_q,A_q$ 为这两个测试的条件均值。则
$$
 A_q+D_q,\quad A_q-D_q\quad\text{均逐坐标递增}.                      \tag{8}
$$
事实上由非负权和 Griffiths 不等式，$\mathbb E[X^{2l}\mid q]$ 递增，$\mathbb E[Y^{2l}\mid q]$ 递减。沿任何有序的一对配置，$\mathbb E[\cos(\xi X)\mid q]$ 的增量绝对值由 $\mathbb E[\cosh(\xi X)\mid q]$ 的增量控制，逐项取绝对值得到。对 $Y$ 同样使用相反方向。两个余弦均以一为界，乘积的增量至多两个增量绝对值之和，条件独立即给 (8)。

同时有
$$
 0\le \operatorname{Cov}(A,q_x)=o(b).                                \tag{9}
$$
确实，$\langle M^2\bar z_x^2\rangle=o(b)$ 由 (2) 给出。对 $l\ge1$，展开 $X^{2l}$ 只留总荷匹配的项，与真空交换抽出固定双荷的两个伙伴，余下用普通 Wick 上界，得到
$$
 |\langle X^{2l}q_x\rangle|,\ |\langle Y^{2l}q_x\rangle|
 \le (l+1)^2(l-1)!\,C_f^{l-1}\langle M^2\bar z_x^2\rangle.
$$
两列双曲余弦级数乘该界均绝对可和，故 (9) 成立。

由条件正关联与 (8)，对 $\mathcal A_-$ 条件下的协方差有
$$
 \mathbb E\big|\operatorname{Cov}(D,q_x\mid\mathcal A_-)\big|
 \le \mathbb E\operatorname{Cov}(A,q_x\mid\mathcal A_-)
 \le \operatorname{Cov}(A,q_x).
$$
末步用 $A_q$ 和 $q_x$ 的条件均值均随已知振幅递增。同样 $t\psi(t)$ 是 $2T$-Lipschitz，故 $2T U\pm U\psi(U)$ 递增，从而
$$
 |\operatorname{Cov}(D,U\psi(U))|
 \le 2T\operatorname{Cov}(A,U)
 \le (2T/b)\operatorname{Cov}(A,q_x).
$$
为核对首个不等式，可把递增对 $A_q\pm D_q$ 与 $2T U\pm U\psi(U)$ 的四个非负协方差按符号乘积分别相加。上述两组不等式先对过去有限个振幅的有序区间分割成立，所用的条件正关联、单调性均由振幅格条件给出。固定分割时取自由极限，区间边界无原子。再细分并耗尽过去，按鞅收敛得到所写形式。这里固定 $R$，所有测试有界，$b$ 为固定正数。

由于 $D$ 可由 $\mathcal S_-$ 测量，两组界与 (9) 给出
$$
 \left|\mathbb E[V\psi(U)D]-\mathbb E[U\psi(U)]\,\mathbb ED\right|
 \le (3T/b)\operatorname{Cov}(A,q_x)=o_T(1).                         \tag{10}
$$
全局独立翻转两个坐标轴的符号都保持 $U,V$ 不变，故 $D$ 在 (10) 中可换成 $\exp(i\xi X+i\zeta Y)$。左侧测度列的全变差在任意集合 $E$ 上至多 $T\sqrt{\mathbb P(M\in E)/2}$，因而紧且一致有界。由 Fourier 变换唯一性得 (7)。

## 将界面窗逼近 Poisson 核

取 $0<\epsilon<1$，在 $|z|\le\epsilon\sqrt v$ 内取非负非零连续紧支撑测试 $h$。Cauchy–Schwarz 给
$$
 |\mathbb E[V\psi(U) h(M)]|^2
 \le T^2\mathbb E[V^2 h(M)]\,\mathbb E[h(M)].
$$
用 (4)、(7) 取极限，除以 $(\int h\,d\gamma_v)^2$，得到
$$
 L_T^2\le \tfrac12 T^2(1-\rho+\rho\epsilon^2).                       \tag{11}
$$
$L_T$ 与 $f$ 无关。让 $f$ 单调光滑截断逼近
$$
 P_1(s)=\frac{1}{2\pi(1+|s|_2^2)^{3/2}},\qquad s\in\mathbb R^2.
$$
有 $P_1*|\cdot|_2^{-1}=(1+|\cdot|_2^2)^{-1/2}$。例如对 $a_0>0$，将有界调和函数 $((t+a_0)^2+|s|_2^2)^{-1/2}$ 在上半空间用 Poisson 公式写到 $t=1$，再令 $a_0\downarrow0$。故由单调收敛和极坐标积分，
$$
 v,\ m\ \longrightarrow\
 C\int P_1(s)(1+|s|_2^2)^{-1/2}\,ds=C/2=d .
$$
于是 $\rho\to1$。先对每个固定截断取格点极限，再去截断，最后令 $\epsilon\downarrow0$。由 (11) 知 $L_T=0$。每个固定 $T$ 的任意极限点都如此，故 $\mathbb E[U\psi(U)]\to0$。最后由 (3) 令 $T\to\infty$ 得 $\mathbb E U^2\to0$，即 (1)。

若能在这些半径上从下方用过去振幅预测出固定比例的荷二方差，就能排除磁谱全列平坦。这里尚未得到这样的下界，也未处理普通磁场具有一般广义高斯极限的情形。因此本页不单独给出非高斯性或刚度上界。
