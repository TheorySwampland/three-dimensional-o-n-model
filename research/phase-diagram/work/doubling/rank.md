# 同号比值的谱间隙与增长窗口

研究推导，待复核。沿用[逐步比较](ladder.md)的有限连通铁磁球面图和正紧普通边强度界，固定 $N\ge2$，度数有界，$k\ge1$。在 $-s\le y\le S$ 取任意固定枚数的正荷标签 $A$，要求 $H_A(y)>0$。这包括首根处的非空 $A$。对任一非负非零表 $w$，以 $+m w$ 表示沿 $w$ 作 $m$ 次正荷偏导。单点用位置代替单位表。

## 结论

定义
$$
      R_l(w)=\frac{H_{A+l w}}{H_{A+(l-1)w}},\qquad
      \rho_i=\frac{R_{k+1}(i)}{R_k(i)}\in(0,1].
$$
对任意格路 $\gamma$ 从 $i$ 到 $j$，有
$$
 \boxed{\qquad
      \frac{H_{A+k i+j}\, H_A}{H_{A+k i}\, H_{A+j}}
           \ \le\ C_k\sum_{v\in\gamma}\sqrt{\rho_v}.
       \qquad}                                                       \tag{1}
$$
常数还可依赖 $|A|$ 及所给的图与参数界。起点和终点都计入路和。若从同一个 $i$ 到 $w$ 支撑上每个点都存在一条路使右侧小于固定充分小的常数，则
$$
 \boxed{\qquad
       1-\frac{H_{A+2w}\,H_A}{H_{A+w}^2}\ \ge\ \frac1{2k}.
       \qquad}                                                       \tag{2}
$$
在平移对称且 $A$ 为空时，$\rho_i=\rho$ 与位置无关，因而在 $\rho$ 较小时可取半径 $c_k\rho^{-1/2}$。逐边直接相乘只能在对数尺度保留 (1) 左侧的小量。

特别在三维最近邻偶周期立方盒的正场体极限，$0<h\le1$，$z=X+\mathrm i Y$，$M=\langle X_0\rangle_h$，$c_j=\langle z_0^j\rangle_h$，$c_0=1$，有
$$
 \boxed{\qquad
      \frac{c_{k+1}c_{k-1}}{c_k^2}
                      \ge c(k)\max\{M^4,(hM)^{2/3}\}.
        \qquad}                                                      \tag{3}
$$
$M^4$ 项可传到 $m_*>0$ 时沿 $X$ 选向的零场态。第一项对高次谐波不含随次数增长的磁化幂。第二项还有下述有限盒、含零场的加强。

## 双曲多项式的谱

先在有限稳定逼近上证明。以正荷变量的当前取值为起点，平移后的多项式记为 $P$，故 $P(0)>0$。齐次化后在对应起点双曲，这与[同号比较 (3)](ladder.md#在已经有标签的位置重新分槽)的论证相同。对非负表 $w$，定义
$$
       P(tw)/P(0)=\prod_{l=1}^d(1+t\lambda_l(w)),
       \qquad \lambda_1(w)\ge\cdots\ge\lambda_d(w)\ge0 .
$$
$d$ 为总次数，可添零。对任意实表仍定义同样的实谱，此时允许负值。记
$$
        \tau(w)=\sum_{l>k}\lambda_l(w),\qquad
        \|w\|^2=-\partial_w^2\log P(0)=\sum_l\lambda_l(w)^2 .
$$
后者是半范数的平方。对任意两个实表 $u,w$，由[三变量行列式定理](https://arxiv.org/abs/math/0304104)，
$$
             P(tu+rw)/P(0)=\det(I+tU+rW)
$$
其中 $U,W$ 实对称，非负表给出半正定矩阵。把齐次化限制在起点与这两个方向即可。下文每次只用两个方向，不假定存在所有点的联合矩阵。

用 $e_m$ 表示特征值初等对称式。令 $R_m$ 表示相应的有限逼近比值。则对非负 $w$，
$$
     \sum_{l\ge m}\lambda_l
           \le R_m(w)=m e_m/e_{m-1}\le m\sum_{l\ge m}\lambda_l .
                                                                    \tag{4}
$$
第一步把 $m e_m/e_{m-1}$ 写成按 $m-1$ 元子集乘积重权后，未选指标上特征值之和的均值。第二步因每个 $m$ 元子集都含至少一枚指标不小于 $m$。这里仅取所用分母为正的逼近。

若 $\rho_i$ 足够小，则由 (4)，
$$
      g_i:=\lambda_k(i)-\lambda_{k+1}(i)\ge R_k(i)/(2k),
                        \qquad \tau(i)\le R_{k+1}(i).
$$
此时 $\tau$ 在 $i$ 处可微，记线性泛函为 $\gamma_i$。例如可把谱用围道分成两群，在一元特征多项式的对数导数上作围道积分。对任意实表 $x$ 有
$$
 \tau(i)+\gamma_i(x)-\frac{\|x\|^2}{2g_i}
                \le\tau(i+x)\le \tau(i)+\gamma_i(x),\qquad
                        \gamma_i(i)=\tau(i).                         \tag{5}
$$
确实在 $i,x$ 的二方向表示中，令 $P_i$ 是第一矩阵最大的 $k$ 个谱值所张成空间的正交投影，$X$ 为第二矩阵。$\gamma_i(x)=\operatorname{Tr}((I-P_i)X)$。和任一秩 $k$ 正交投影 $Q$ 相比，第一矩阵的前 $k$ 个谱值之和超出其在 $Q$ 上的迹至少
$g_i\|P_i-Q\|_{\rm HS}^2/2$。换成扰动后的矩阵时，迹差的改变量至多 $\|x\|\|P_i-Q\|_{\rm HS}$。优化给 (5)。

在 $i,j$ 都有谱间隙时，把 (5) 的下界与 $\tau(i+x)\le\gamma_j(i+x)$ 合用，将 $x$ 乘任意实数并优化，便有
$$
         |(\gamma_i-\gamma_j)(x)|
             \le \|x\|\,\sqrt{2(\gamma_j(i)-\tau(i))/g_i}.
                                                                    \tag{6}
$$
这个式子比较的是同一个实向量空间上的两个泛函，故能沿路相加。

## 从真实的近邻次数到任意远处

记 $B_i(j)=\partial_j\partial_i^k P(0)/\partial_i^kP(0)$。在 $i,j$ 的二方向表示中将第一矩阵对角化，第二矩阵记为 $J$。则
$$
          B_i(j)=\mathbb E_T\sum_{l\notin T}J_{ll},
$$
$T$ 为谱指标的 $k$ 元子集，权正比于该子集上的 $\lambda_l(i)$ 乘积。对 $m\le k$，在未选 $m$ 的子集中将任一被选的 $l>k$ 换为 $m$，比较权重，得
$$
       \mathbb P(m\notin T)\le \tau(i)/\lambda_m(i).
$$
对于 $\rho_i$ 足够小的点，选中全部前 $k$ 个指标的概率至少一半，且上述未选概率为 $O_k(\rho_i)$。由于 $J$ 半正定，
$$
        \tfrac12\gamma_i(j)\le B_i(j)
                       \le \gamma_i(j)+C_k \rho_i R_1(j).           \tag{7}
$$
无间隙时总有 $B_i(j)\le R_1(j)$。

若路上有一个 $\rho_v$ 不小，(1) 调整常数即得。否则每步 $v\sim w$ 上有
$$
        \gamma_w(v)\le 2B_w(v)\le C_k R_{k+1}(w),\qquad
                           R_k(w)\asymp_k R_k(v).
$$
这用[逐步比较 (1)](ladder.md#结论)，比较 $R_k$ 时每次只移一枚标签。空背景时若比较 $H_i,H_j$，使用[同页的初值](ladder.md#归纳的开始)。这些不等式对原图读数成立，固定有限图后取充分后的逼近也成立，至多再付两倍。于是按 (6) 沿路相加，使用 $\|j\|\le R_1(j)$ 及 $\gamma_j(j)=\tau(j)\le R_{k+1}(j)$，得
$$
             0\le \gamma_i(j)\le C_k R_1(j)\sum_{v\in\gamma}\sqrt{\rho_v}.
                                                                    \tag{8}
$$
由 (7) 即得 (1)。若各路和都充分小，则对 $w$ 线性相加，得
$\tau(w)\le\gamma_i(w)\le (1-1/\sqrt2)R_1(w)$。从而
$$
     \|w\|^2\ge k^{-1}(R_1(w)-\tau(w))^2
                                      \ge R_1(w)^2/(2k)
$$
给出 (2)。证明可以先在 $y>-s$ 取多项式极限，再以连续性到首根。因所用分母均严格正，各处要求的充分小门槛可预先缩小一倍。

## 立方图上的体积与红外界

取空背景。先在有限周期上，$V=L^3$，定义
$$
 U(y)=V \frac{\sum_t (y+t)^{-2}}{(\sum_t (y+t)^{-1})^2},
$$
其中 $-t$ 为 $F$ 的全部根，计重数。则
$$
   -s<y\le1/4,\qquad
   U(y)\ge c(k)\min\{V,\rho^{-3/2}\}.                                \tag{9}
$$
取
$$
           D_{ij}=1-H_{i+j}F/(H_i H_j).
$$
由稳定性二阶符号 $0\le D_{ij}\le1$。由平移、求导和一元乘积，行和恰为 $U(y)$。当 $\rho$ 充分小时，取 $r$ 为 $c_k\min\{L,\rho^{-1/2}\}$ 向下取整，$w$ 取半径 $r$ 的立方上均匀概率表。由 (2)，
$$
                \frac1{2k}\le\sum w_i w_j D_{ij}
                                      \le U(y)/(2r+1)^3 .
$$
若 $r<1$ 可直接取得 $U(y)\ge 1/(2k)$ 的单点界。由此得到 (9) 在 $\rho$ 充分小时的断言。

为覆盖 $\rho$ 不小的情形，需要一致的 $U(y)$ 正下界。归一根权 $(y+t)^{-1}$ 的平方和随 $y$ 不增，微分后用 Cauchy 即可。故只用 $y=1/4$。对足够大的固定 $b>1/4$，
$$
 V^{-1}\sum_t (b+t)^{-1}=M(2\sqrt b)/\sqrt b\le1/\sqrt b
                          \le \tfrac12 V^{-1}\sum_t(1/4+t)^{-1}.
$$
末步用 $M(1)\ge c$，由[正场初值](ladder.md#归纳的开始)。两端相减得 $\sum_t(1/4+t)^{-2}\gtrsim V$，又 $\sum_t(1/4+t)^{-1}\le2V$，即得 (9)。

实场 $y=h^2/4$ 时，$D_{ij}=(T_{ij}-C_{ij})/M^2$，其中 $T$ 为 $Y$ 的二点，$C$ 为 $X$ 的协方差。因此 $U=(M/h-\partial_h M)/M^2\le1/(hM)$。此外，用[周期红外求和 (3)](../../../ising-to-o-n/work/continuity/periodic.md#从等长到连续)于横向，得
$$
         \frac{M^2}{2k}\le \sum w_iw_j T_{ij}
                    \le \frac{C}{1+r}+\frac{M}{Vh}.
$$
这里把齐次实场并入共同单点权，非零频高斯支配不变，零频使用旋转行和。左端用 $C$ 半正定及 (2)，在 $\rho$ 充分小时成立。固定 $h>0$ 送 $L\to\infty$，各局部量有极限，且各 $c_j>0$ 由[整数荷幂次下界](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)。故 (9) 与上式分别给 (3) 两项，$\rho$ 不小时直接调整常数。全程没有使用温度单调性。
