# 可求幂和的真实非均匀变温

三维最近邻 $N\ge3$，固定 $\beta>0$，$\pi$ 为零场偶周期体极限，$\nu_e$ 为沿 $e$ 的定向纯态，无磁化时即 $\pi$。这里改变各条键的实际系数，不加易轴。采用[热响应熵估计](entropy.md)的研究推导，待复核。

## 结论

给格边表 $u$ 满足
$$
        J_{xy}=\beta+u_{xy}>0,\qquad
        \sum_{xy}|u_{xy}|^{72/59}<\infty .
$$
另一种可用的假设是
$$
        u_e=\tfrac14\sum_{x:\ e\text{ 为 }x+[0,1]^3\text{ 的棱}}v_x,
         \qquad \sum_x v_x^2<\infty,\qquad J_e>0,\qquad H(\beta)<\infty ,
$$
其中 $H$ 为[压强二阶差商上界](entropy.md#任意有限表的指数矩)，至少在几乎每个温度有限。取前者时 $p=72/59$，后者时 $p=2$。分别按任意有限边集或有限立方体集穷竭，把原态以这些增量在指数中重权。所得概率态在整个配置空间上按全变差收敛，极限与原态互相绝对连续，是新键强的零场 Gibbs 态。用上标 $u$ 记这些极限。

* 在 $m=m_*(\beta)>0$ 时，$\nu_e^u(e\cdot s_i)$ 在所有格点上一致有正下界，且随 $|i|\to\infty$ 趋于 $m$。
* 记 $g(i,j)=\pi(s_i\cdot s_j)$，$g^u(i,j)=\pi^u(s_i\cdot s_j)$。则
  $$
        \sum_j g^u(i,j)=\infty
             \quad\Longleftrightarrow\quad \beta\in\mathcal D_N
             \qquad\text{对每个固定 }i .
  $$
  并且对任意非负的有限支撑 $f$，
  $$
                \sum_{i,j}f_i f_j g^u(i,j)\asymp
                \sum_{i,j}f_i f_j g(i,j) .                          \tag{1}
  $$
  比较常数允许依赖整张变温表，但不依赖 $f$。

给出了所构造态的结论，未对新规格下的任意 Gibbs 态加以分类。

## 收敛及密度的各阶矩

无论用哪类表，令 $w$ 为表本身，$C_l$ 为对应的键或[立方体能量](entropy.md#结论)。两种观测实际进入作用的均为 $\sum_l w_l C_l$。取 $U_D=\sum_{l\in D}w_l(C_l-\pi C_l)$。由[棋盘估计的证明](entropy.md#任意有限表的指数矩)，当 $\sup|w_l|\le c_\beta$ 时，
$$
               \log\pi e^{U_D}\le C_\beta\sum_{l\in D}|w_l|^p .
                                                                    \tag{2}
$$
对 $\nu_e$ 也是同一式子，因为读数不变于内部转动。给固定实数 $t$，将 (2) 用于 $t U_D$，只需先分出有限个大项。因此在有限集穷竭下，$U_D$ 按所有有限阶范数收敛到同一 $U$。具体地，对两个足够靠后的截断，$\mathbb E[\cosh(t(U_D-U_{D'}))-1]$ 趋零，故各阶绝对矩趋零。取所有截断的 $\sup_D\pi e^{t U_D}<\infty$，从而 $e^{\pm U_D}\to e^{\pm U}$ 按所有有限阶范数成立。得到所称全变差收敛，密度 $W=e^U/\pi e^U$ 和倒数都有所有有限阶矩。

对固定有限窗，所需 DLR 核只读有限条键，截断充分靠后即不再变化，故全变差收敛给极限的 Gibbs 性质。立方体截断允许中间某条键为负；若要求所有近似都铁磁，可把所有大项一次放入后再截断小项。事实上 $J_e$ 有一致正下界，而尾项在各处的贡献一致小。

## 一个标记的两侧比较

设 $q_l=\beta(1+C_l)$ 或 $\beta(3+C_l)$，$k_l$ 为给定自旋后独立的相应 Poisson 观测。在 $\pi$ 下给定观测积分得到 $P$，另将自旋权乘 $(s_i\cdot s_j)/g(i,j)$ 得到观测律 $Q$。由于非负边配对展开，$g(i,j)>0$，且
$$
         0\le dQ/dP\le 1/g(i,j).
$$
证明同[一枚磁腿 (3)](entropy.md#使带一枚磁腿的读数成为概率)，只需把 $T_0$ 换成两点积。此时无须选向。以下也可在选向纯态中用 $e\cdot s_i$ 作标记，分母换成 $m>0$。统记标记原均值为 $a$，截断变温后在同一点位的均值为 $a'$。先处理 $|w_l|\le c_\beta$ 的表，置
$$
    t_l=\log(1+w_l/\beta),\qquad
    X=\sum_{l\in D}t_l(k_l-\mathbb E_P k_l),\qquad
                 B=\sum_{l\in D}|w_l|^p .
$$
取 $c_\beta$ 足够小。条件 Poisson 公式恰给
$$
             a'/a=\mathbb E_Q e^X/\mathbb E_P e^X .
$$
逐点有界的对数倾斜参数不能任意放大，故以下同时给出一个截断。对任意 $L\ge2$ 且 $L\max_l|t_l|\le t_0$，有
$$
   \left|\log(a'/a)\right|
        \le C_\beta\big(L^{-1}\log(1/a)+L^{p-1} B\big).             \tag{3}
$$
确实 $\log\mathbb E_P e^X\in[0,C_\beta B]$，而
$$
  \log\mathbb E_Q e^X\le
             L^{-1}\big(\log(1/a)+\log\mathbb E_P e^{LX}\big)
$$
由 Jensen 及密度上界。下界对 $-X$ 作同一估计再用 $\mathbb E_Q e^X\mathbb E_Q e^{-X}\ge1$。这给 (3)，其中 $L^{-1}\log(1/a)$ 的系数实际可取一。

要对任意大小的一组固定有限键强改动付常数，给定除 $T$ 外的所有自旋分量，在正场周期图比较条件 Ising 符号一点或两点。每个被改动的边强有正的上下界，故 $\tanh$ 比也有一致正的上下界，单项式奇偶展开的分子与分母分别可比。其余投影的边缘密度比由作用的有界差控制。零场的点积取内部转动平均即恢复，单轴取定向态时先撤场亦可。因而若改动边数固定，$a'/a$ 只付一个有限倍数，无论测试点位，且比较可在已有其它有限扰动时使用。将 $w$ 分成有限大项和任意小的尾项，先加尾项再加大项。第一种表显然符合有限键修正。第二种表的有限大项只改动有限条键，最终和加尾项后两组键强都一致离零。

综上，对所有 $\epsilon>0$ 有 $c_\epsilon>0$，在极限中有
$$
             c_\epsilon a^{1+\epsilon}
                   \le a'\le c_\epsilon^{-1}a^{1-\epsilon}.          \tag{4}
$$
要得到下侧，先取 $1/L\le\epsilon$ 再分开有限大项。上侧同理。这里不需要关于格点距离的常数。

## 磁化与磁化率

在有序情形，(4) 已给第一条的一致下界。$|i|\to\infty$ 时先固定一份截断，用[定向纯态的平移混合](../../../ising-to-o-n/work/continuity/sphere.md)得到该处期望趋于 $m$；也可由纯态的尾平凡性对固定窗和任意远处的测试使用反向鞅。再用总变差收敛作一致近似。

在 $\beta\notin\mathcal D_N$ 时，$g(i,j)$ 随距离指数下降，故 (4) 给改动后的可和性。若 $\beta\in\mathcal D_N$，有序时 $g(i,j)\to m^2$；无磁化时由[切面严格收缩](../../../ising-to-o-n/work/continuity/cut.md#切面)的逆否命题，各个半径的外壳上二点和至少为固定正数。故两种情形在半径 $R$ 盒上的和均至少 $cR$。取 $0<\epsilon<1/2$，用 (4) 和幂平均不等式，
$$
         \sum_{j\in i+Q_R} g^u(i,j)
        \ge c_\epsilon |Q_R|^{-\epsilon}
                     \Big(\sum_{j\in i+Q_R} g(i,j)\Big)^{1+\epsilon}
        \ge c_\epsilon' R^{1-2\epsilon}.
$$
这足以判定发散。式 (1) 另用非负窗的单轴读数 $X=\sum_i f_i T_i$。原态有 $\pi X^4\le3(\pi X^2)^2$，由零场 Lee–Yang 乘积或[偶部交错 (1)](interlace.md#一对交错的配分)。故
$$
       (\pi X^2)^2\le \pi(W X^2)\,\pi(W^{-1}X^2),\qquad
        \pi(W^{\pm1} X^2)\le \sqrt{3\pi W^{\pm2}}\,\pi X^2 .
$$
两态的内部旋转对称给 (1)。

常值的真实变温不在本页的可求幂和类内。对一段有限体积的常值变温，(3) 中的 $B$ 随体积增长，未能从此推出排除重入。
