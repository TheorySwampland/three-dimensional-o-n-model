# Lee–Yang 零点的单性与局部运动

设 $s_i=(X_i,Y_i)=(\cos\theta_i,\sin\theta_i)$ 为单位圆自旋，有限图自由权重为
$\exp(\sum_{i<j}J_{ij}s_i\cdot s_j)$，其中 $J_{ij}\ge0$。假定正耦合边组成连通图。下文也允许局部有限的无限图上的自由盒弱极限，所有外场、微分方向均只有有限支撑。这里证明三件事。

* 在任意纯虚纵场的配分函数零点，每个格点的纵场偏导都非零，沿虚场坐标看这些实偏导同号。
* 每个非零非负测试方向的全部 Lee–Yang 零点都是单根。每个正零点随任一测试系数的增加严格减小。
* 前 $k$ 个正零点之积的对数满足一个二阶微分恒等式，右端为经过第 $k$ 个谱隙的非负加权和取负。它同时使用纵向虚场、横向实场及物理耦合。该恒等式本身不说明每个零点随物理耦合的移动方向。

## 从局部正实部传播

记 $\mu$ 为上述零场律。对复纵场 $b$ 写 $Z_\mu(b)=\mathbb E_\mu \exp(\sum b_iX_i)$。先证
$$
 \Re b_i\ge0\ (\forall i),\qquad \Re b_o>0\ (\exists o)
 \quad\Longrightarrow\quad Z_\mu(b)\ne0.                              \tag{1}
$$

只需用[双荷源稳定性](../../lee/response.md)的开半平面结论。固定其余场，若右半平面的 $b_o$ 某点使函数为零，则它对 $b_o$ 恒为零。事实上，先在有限图将其余场实部略增到严格为正，再由 Hurwitz 取极限。自由无限体积下可让盒增大，并使额外实部的总和趋零，函数在 $b_o$ 的复紧集上一致收敛。此处不要求单坐标的极限预先非恒零。

假设发生恒零，令 $b_o\to+\infty$。在 $o$ 上按单点因子 $e^{b_oX_o}$ 归一化后，单点测度趋于 $s_o=(1,0)$。因此删去 $o$，给每个邻点的纵场加上 $J_{oi}$，所得配分函数仍为零。无穷图上这一步也成立。沿给出 $\mu$ 的一列自由有限图，另取子列使删去 $o$ 的零场自由律趋于 $\nu$。用 $\nu$ 乘 $o$ 上均匀圆测度，再乘 $\exp(\sum_j J_{oj}s_o\cdot s_j)$ 并归一化，恰得 $\mu$，因为该因子只涉及有限点。故上述固定自旋操作只多出非零常数。

取正边组成的一棵有限树，从 $o$ 出发覆盖所有原场支撑。依父在子前的次序逐点重复此操作，每个轮到的点都已获得正实部。删点后的图无需仍然连通，上述 Hurwitz 步骤只需有一个实部为正的指定点。有限步后余下的场全是非负实数，配分函数严格正，矛盾。取复共轭和整体翻转也得到左半平面的对应结论。

## 零集在每个格点方向上的横截性

设 $v$ 为实纵场参数，$Z_\mu(\mathrm i v)=0$。固定任一点 $i$，记 $z_i=e^{\mathrm i\theta_i}$，考虑
$$
 U(a,b)=\mathbb E_\mu
 \exp\left(\mathrm i\sum_j v_jX_j+\mathrm i a z_i+\mathrm i b\bar z_i\right).
$$
它在 $\Im a,\Im b>0$ 时非零。确实，先令其他点的两荷源严格在左半平面，使用开半平面的双荷源稳定性，再由 Hurwitz 取边界值和自由体积极限。整体翻转允许用左半平面。结果不能恒零，因为沿 $a=b$ 可用 (1)。

设 $P_d$ 是 $U$ 在零处首个非零齐次项，$d\ge1$。它在双上半平面仍非零，由 $\epsilon^{-d}U(\epsilon a,\epsilon b)$ 在 $\epsilon\downarrow0$ 时的局部一致收敛得到。硬长度和镜映给
$$
 \partial_a\partial_b U=-U,\qquad U(a,b)=U(b,a).
$$
故 $\partial_a\partial_b P_d=0$，于是 $P_d=c(a^d+b^d)$，$c\ne0$。若 $d\ge2$，可取两个模相同、辐角之差为 $\pi/d$ 的上半平面数使之为零。故 $d=1$。沿 $a=b$ 求导即得
$$
 \partial_{v_i} Z_\mu(\mathrm i v)\ne0.                               \tag{2}
$$
这一步允许 $i$ 不在 $v$ 的支撑内。

在任意有限组纵场变量上，$Z_\mu(\mathrm i v)$ 是实值函数，首个线性项同样在变量都位于上半平面时非零。实线性式若有两个系数异号，在相应两变量上即有上半平面零点。因此 (2) 的各实偏导全同号。

## 逐根响应

取 $f\ge0$ 非零，$F=\sum f_i X_i$，$V=\mathbb E F^2$。记
$$
 Y(t;\xi,\eta)=\mathbb E_\mu\exp\left(
 \mathrm i\sum_i (t f_i+\xi_i)X_i+\sum_i\eta_i Y_i\right),
 \qquad Y(t)=Y(t;0,0).
$$
为避免混淆，$Y_i$ 是自旋第二分量，带参数的 $Y$ 才是整函数。$Y(t)$ 的全部零点都实，由 (1) 即得。由 (2) 及同号性，任何实根都是单根。该函数为有界自旋和的偶特征函数，指数型至多 $\|f\|_1$，并且非常数。Hadamard 分解给
$$
 Y(t)=\prod_{a\ge1}(1-t^2/\lambda_a^2),\qquad
 0<\lambda_1<\lambda_2<\cdots,\qquad
 2\sum_a\lambda_a^{-2}=V.
$$
若只有有限个零点，则右边为在实轴有界的多项式，矛盾。

把每个 $\lambda_a$ 在 $(\xi,\eta)=(0,0)$ 附近作隐函数延拓，仍用 $\lambda_a$ 记之。对实参数函数取实值，由同时作 $X\mapsto-X$ 可见。定义
$$
 p_{ai}=-\partial_{\xi_i}\lambda_a
 =\frac{Y_{\xi_i}(\lambda_a)}{Y_t(\lambda_a)}>0,\qquad
 \sum_i f_i p_{ai}=1,\qquad
 \partial_{\eta_i}\lambda_a=0.                                       \tag{3}
$$
最后一式用 $Y_i\mapsto -Y_i$ 的整体镜映。改变测试本身时有 $\partial_{f_i}\lambda_a=-\lambda_a p_{ai}$。沿非负测试的单坐标增加，每个根的位置严格减小。局部隐函数按从小到大的序号衔接，因为正根没有相撞，也不经过零。

[单点谱表示](../../lee/response.md)给出
$$
 g_i(t):=\frac{Y_{\xi_i}(t)}{Y(t)}
 =\sum_{a\ge1}\frac{2t p_{ai}}{t^2-\lambda_a^2},\qquad
 c_i:=\mathbb E X_i F=2\sum_{a\ge1}\frac{p_{ai}}{\lambda_a^2}.        \tag{4}
$$
这里每个极点的留数由 (3) 确定。为说明 $f_i=0$ 时没有漏项，可在有限图上用全支撑正窗逼近，再作自由体积极限。有限图谱测度总质量是 $c_i$，支撑一致有界。归一化整函数在紧集一致收敛，因此谱测度在正半轴上的聚点只能位于极限零点的逆平方处。零坐标原子会在实正场磁响应中产生正的一次增长，由响应绝对值至多一排除。由 (4) 的第二式，第一式在避开极点的复紧集上绝对一致收敛。

## 经过谱隙的恒等式

写
$$
 D_{ij}=\partial_{\xi_i}\partial_{\xi_j}
         -\partial_{\eta_i}\partial_{\eta_j}.
$$
当 $i\ne j$，$\partial_{J_{ij}}$ 表示在 Gibbs 指数中增加 $\delta\,s_i\cdot s_j$ 后于 $\delta=0$ 求导，含原本无边的情形。无限体积下这是对给定律的有限局部重新加权。$i=j$ 时把该导数定为零，因为自旋长度恒一。则
$$
 \boxed{\displaystyle
 (D_{ij}+\partial_{J_{ij}})\log\prod_{a=1}^k \lambda_a
 =-2\sum_{a\le k<b}
 \frac{p_{ai}p_{bj}+p_{aj}p_{bi}}{\lambda_b^2-\lambda_a^2}<0.}          \tag{5}
$$
所有外场导数均在零背景计算。式 (4) 保证右端收敛。

证明固定 $a$，在该根附近写 $Y=(t-\lambda_a)B$，其中 $B$ 解析且非零。由 (4)，
$$
 r_{ai}:=\frac{B_{\xi_i}}B(\lambda_a)
 =\frac{p_{ai}}{2\lambda_a}
  +\sum_{b\ne a}\frac{2\lambda_a p_{bi}}{\lambda_a^2-\lambda_b^2}.
$$
直接在自旋积分中求导，在根处得
$D_{ij}Y=-\partial_{J_{ij}}Y$，其中重新归一化的导数项因 $Y=0$ 消失。对因子分解应用此式，再用 (3)，得到
$$
 (D_{ij}+\partial_{J_{ij}})\lambda_a
 =p_{ai}r_{aj}+p_{aj}r_{ai}.
$$
取对数后 $r$ 中的自身项恰好相消。对 $a\le k$ 求和，内部各对 $a,b\le k$ 按反对称性消去，只剩 (5)。特别地，$D_{ii}\log\prod_{a\le k}\lambda_a$ 严格为负，不涉及边耦合导数。

把 (5) 乘 $f_i f_j$ 对有序点对求和，得到沿 $\exp(s|\sum_i f_i z_i|^2)$ 重新加权的零点运动式
$$
 \left.\partial_s\log\prod_{a=1}^k \lambda_a\right|_{s=0}
 =2\sum_{a\le k}\lambda_a^{-2}
  -4\sum_{a\le k<b}(\lambda_b^2-\lambda_a^2)^{-1}.                   \tag{6}
$$
这里纵场沿 $f$ 的实参平移使根变成 $\lambda_a-s$，而横向实场 $s f$ 使根变成 $\sqrt{\lambda_a^2+s^2}$，后者来自圆对称的整函数延拓。故二者对数二阶导数之差是 $-2/\lambda_a^2$。边导数的有序和产生指数中全部非对角项。

## 齐次图的曲率要求

在 $n$ 点传递图上，取齐次正窗使 $V=1$。此时 $p_{ai}=c_i=1/(nf_i)$。取 $h_i=f_i/c_i$，则 $\sum_i h_i p_{ai} p_{bi}=1$ 对所有 $a,b$ 成立。由 (5) 得
$$
 -\sum_i h_i D_{ii}\log\prod_{a=1}^k \lambda_a
 =4\sum_{a\le k<b}(\lambda_b^2-\lambda_a^2)^{-1}
 \ge 2k-4k^2/\lambda_1^2 .                                          \tag{7}
$$
若一列此类窗口趋于标准高斯且四阶矩收敛，因 $-\kappa_4(F)=12\sum_a\lambda_a^{-4}$，则 $\lambda_1\to\infty$。式 (7) 表明，即使前若干零点远离原点，其局部二阶导数之差的加权和仍有统一正的绝对值下界。$k=1$ 时 (6) 也给出秩一倾斜的首根对数导数至多 $6/\lambda_1^2-2$。

## Ising 对照

同样的严格单性和 (3)–(5) 在连通铁磁 Ising 图上成立，去掉横向场并令 $D_{ij}=\partial_{\xi_i}\partial_{\xi_j}$。式 (1) 用 Ising Lee–Yang 定理后沿相同的固定自旋步骤得到。固定其余虚场时单点函数是 $A e^{\mathrm i v_i}+B e^{-\mathrm i v_i}$，非恒零保证所有根为单根，偏导同号的证明不变。硬长度仍给 $D_{ii}Y=-Y$。式 (6) 对 Ising 的第一项系数改为一，因为不再有横向导数。

这些式子没有把 (5) 中的场曲率项单独定号。Ising 的物理边增强与首根的单调性另见 [Camia、Jiang 与 Newman](https://arxiv.org/abs/2207.12247) 及[勘误](https://arxiv.org/abs/2611.09151)。这里没有把该边单调性推广到圆周自旋。
