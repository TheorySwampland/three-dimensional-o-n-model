# Q1　真实变温中二步闭环的一次插入损失

取三维偶周期盒，边长至少四，$N\ge3$。场沿第一轴，取 $h=\hat h\sqrt\beta$，在同一条变温曲线上固定 $\hat h\ge0$。只展开横向分量，得到[标量模型](palette.md)和全部横向闭环 $H$，即此前的 $p=1$。给定 $H$ 后写
$$
  D_i=N+2v_i,\qquad U_i=x_i^2,\qquad S_i=\sqrt\beta\,x_i,
 \qquad g(v)=\langle F(S)\rangle_v,\qquad F(S)=\prod_i S_i^{n_i}.
$$
$n_i$ 是任意非负整数。标量指数为 $\sum_{ij}S_i S_j+\hat h\sum_i S_i$，$ij$ 遍历无向近邻边。$B(v)=\sum_{ij}\langle S_iS_j\rangle_v+\frac{\hat h}2\sum_i\langle S_i\rangle_v$ 是原 $x$ 坐标中标量配分的对数逆温导数。点表示对 $\log\beta$ 求导，$\dot g$ 保持 $v$ 不变。$K_{\ge4}$ 为横向图中长度至少四的闭环步数之和。

## 一　结论

令 $L_{ij}$ 为在边 $ij$ 上直接往返的二步闭环数，
$$
 \lambda_{ij}(v)=\frac{(N-1)\beta^2}{2(D_i-1)(D_j-1)}
                      \langle(1-U_i)(1-U_j)\rangle_v,\qquad
 \Lambda=\sum_{ij}\lambda_{ij},\qquad
 g^{+ij}=g(v+\mathbf1_i+\mathbf1_j).
$$
对真实横向图的平均有恒等式
$$
 \frac{d}{d\log\beta}\mathbb E g
  =\mathbb E\left[\dot g-2\sum_{ij}\lambda_{ij}(g-g^{+ij})\right]
             +\operatorname{Cov}(g,K_{\ge4}+B+2\Lambda).             \tag{1}
$$
关键是逐份环境的界
$$
 \boxed{\qquad
       0\le 2\sum_{ij}\lambda_{ij}(g-g^{+ij})
                 \le \frac{12\beta^2}{N^2}\dot g .
      \qquad}                                                        \tag{2}
$$
在[所有候选重入区间](window.md)有 $\beta\le NG(0)$。因 $G(0)<0.255$，(1) 方括号至少为 $\dot g/5$。这里处理了所有位置的二步环的一次插入，保留了其插入率 $2\Lambda$ 的协方差。将整个二步环气体的影响都删掉并无依据。

## 二　插入恒等式与单点导数

对任何有界图表函数 $f$，
$$
       \mathbb E[L_{ij}f(v)]
          =\mathbb E[\lambda_{ij}(v) f(v+\mathbf1_i+\mathbf1_j)] .
$$
在横向图中标记一个二步环并删去。选两份无序副本抵消相应阶乘，留下 $1/2$。环色数为 $N-1$，两端的横向配对分母分别增加因子 $D_i-1,D_j-1$，两端标量密度各乘 $1-U$。这是上式的全部因子。对 $\log\beta$ 求导，横向图的未归一化对数导数为 $K_{\ge4}+2\sum L_{ij}+B$。在协方差里对 $f=g$ 和 $f=1$ 两次应用插入公式，即得 (1)。

记 $C_i=\operatorname{Cov}_v(F,U_i)$，由标量 Griffiths 得 $C_i\ge0$。把 $S_i$ 改用逐点尺度 $\sqrt{t_i}$，指数仍取上面的 $S$ 多项式。在 $t_i=\beta$ 用[负二项比较](birth.md)式 (3) 的第一项，得
$$
       \dot g=\sum_i\partial_{\log t_i}g
          \ge \sum_i\frac{D_i-1}{2(1-\langle U_i\rangle_v)}C_i
          \ge\sum_i\frac{D_i}{2}C_i .                               \tag{3}
$$
该证明允许非负场，因为固定绝对值后对符号求和仍产生 $\cosh$，星形场多出一个非负常数。末步用 $\langle U_i\rangle_v\ge1/D_i$，由零耦合开始增加耦合和场即得。

## 三　保留两个端点的正贡献

证明对不同的 $i,j$，
$$
       \operatorname{Cov}_v(F,U_iU_j)
                     \ge C_i/D_j+C_j/D_i .                          \tag{4}
$$
先在单点取两份独立先验 $x,x'$，$P=x+x',\ Q=x-x'$，$U=x^2,\ U'=(x')^2$。对非负整数 $k,l$ 有
$$
    \mathbb E\left[P^kQ^l\left(\frac{U+U'}2-\frac1D\right)\right]\ge0 .
                                                                        \tag{5}
$$
若某次为奇数，交换两份或同时变号即为零。令 $k=2a,l=2b$，$r=\min(a,b),\,s=|a-b|$。按 $u=U,w=U'$ 排序为 $u>w$，并平均正负号，幂重为
$$
      (u-w)^{2r}\,\frac{(\sqrt u+\sqrt w)^{2s}
                               +(\sqrt u-\sqrt w)^{2s}}2 .
$$
第二因子为坐标非降的非负系数多项式。只加第一因子时，排序后的密度正比于
$$
     \mathbf1_{0<w<u<1}(u-w)^{2r}
        \prod_{z=u,w}z^{-1/2}(1-z)^{(D-3)/2}.
$$
此密度满足格条件，因三角区域对坐标最大最小封闭，且 $\partial_u\partial_w\log(u-w)\ge0$。加第二因子后，$u+w$ 的均值由 FKG 只会增加。

只加第一因子的均值满足
$$
           \mathbb E[(u+w)/2]=\frac{1/2+r}{D/2+2r}\ge1/D .
$$
确实可回到未排序的正方形，对密度分别乘 $u(1-u)$ 和 $w(1-w)$ 后积分相应偏导再相加。端点项为零，配对差幂产生
$2r[u(1-u)-w(1-w)]/(u-w)=2r(1-u-w)$，先验项为 $1-D(u+w)/2$。即得所需公式与 (5)。

对全标量模型取两份独立副本。将协方差写成两个观测差乘积的期望除以二。分解
$$
 U_i U_j-U_i'U_j'
   =(U_i-U_i')\frac{U_j+U_j'}2
                         +(U_j-U_j')\frac{U_i+U_i'}2 .
$$
在第一项中，$(F-F')(U_i-U_i')$ 及双副本指数的指数级数在各点和、差变量中均有非负系数，因 $U_i-U_i'=P_i Q_i$。在 $j$ 用 (5)，其余点用普通双份先验的和差矩非负，就可在下界中将 $(U_j+U_j')/2$ 换成 $1/D_j$。第二项交换两点即得 (4)。

由于 $g^{+ij}$ 是将权乘 $(1-U_i)(1-U_j)$ 后的条件均值，有
$$
 \begin{aligned}
 2\lambda_{ij}(g-g^{+ij})
  &=\frac{(N-1)\beta^2}{(D_i-1)(D_j-1)}
                \operatorname{Cov}_v(F,U_i+U_j-U_iU_j)\\
  &\le (N-1)\beta^2
       \left[\frac{C_i}{(D_i-1)D_j}
                 +\frac{C_j}{(D_j-1)D_i}\right].
 \end{aligned}
$$
非负性用[单点先验比较](variance.md)。对边求和至多 $6\beta^2\sum_i C_i/N$，再用 (3) 即得 (2)。若直接抛弃乘积协方差，小分量时常数会越过一。

## 四　常数与真正剩余的亏损

简单核对格林常数。令 $\phi(k)=\sum_{i=1}^3\cos k_i/3$，积分取归一化对偶环面测度。则 $6G(0)=\sum_{n\ge0}\int\phi^{2n}$。前 101 项用有限整数不等式
$$
 \sum_{n=0}^{100}\binom{2n}{n}36^{100-n}
                \sum_{j=0}^n\binom nj^2\binom{2j}j
                  <\frac{147}{100}36^{100}
$$
即可，内和按三轴各用偶数步求得。在 $\phi\ge0$ 且每个 $|k_i|\le1$ 上，
$\phi^{2n}\le e^{-11 n|k|^2/36}$，其余 $\phi\ge0$ 的部分至多 $e^{-0.30n}$，因为 $1-\cos 1>0.45$。负半区平移复制。因此第 $n$ 项至多 $2(9/(11\pi n))^{3/2}+2e^{-0.30n}$，从 $101$ 起的和小于 $0.055$，得 $G(0)<0.255$。

写 $Y=K_{\ge4}+B+2\Lambda$。若 $a<b$ 重入，取 $F=S_0$，任取 $\hat h_n\downarrow0$ 且 $\hat h_n V\to\infty$。以 $\beta$ 为逆温沿 $h=\sqrt\beta\,\hat h_n$ 变动，则
$$
     \int_a^b
       \frac{-\operatorname{Cov}(g,Y)}{\mathbb E g}
                        \frac{d\beta}{\beta}
       \ \ge\
       \log\frac{\mathbb E_a g}{\mathbb E_b g}
       +\frac15\int_a^b\frac{\mathbb E\dot g}{\mathbb E g}
                          \frac{d\beta}{\beta}
       \ \longrightarrow+\infty .                                   \tag{6}
$$
这由 (1)–(2) 及[弱场选态](recolor.md)给出，分子端点趋于 $\sqrt a\,m_*(a)>0$，分母端点趋零。式 (6) 可用于任何有序点到其右侧第一个零点。尚未控制 $Y$ 与条件磁化的协方差。
