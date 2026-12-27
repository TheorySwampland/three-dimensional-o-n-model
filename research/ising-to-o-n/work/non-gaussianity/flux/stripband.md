# 在同一档上选定系数的幅度

**研究推导，待复核。** 采用[稀疏读数](striprare.md)的全部记号，特别 $0<\eta\le1/100$，$t$ 是[逐列减速 (5)](stripprice.md#终点矩)的同一档。这里先在未测量的标记位置作消矩平均。随后在终点读数上只保留一个幅度段，且可用非负权。此操作不改变任何报告的速率。

## 结论

允许在每块的行表内多列入未来深度在 $[l/4,3l]$ 的 $i\in I$，$l=1$ 时可含本面。行数仍是 $O(n_t)$，每位置只出现在本档的有界多块中。记 $z=Z_i^P/b$，$m=\mathbb E_{\rm 末}z$，$Y_t=Yt^\beta$。沿 $\tau\to0,\ D/\tau\to0$，有
$$
       \mathcal E_t z\le C,\qquad \mathcal E_t m^2\le C,\qquad
                (\mathcal E_t z^2)^{1/2}\lesssim_\eta t^{-1/2-\eta}.
                                                                    \tag{1}
$$
对每一尺度存在一个数 $a$，可限在固定有限个选择中，
$$
                     1/2-3\eta\le a\le1+\eta ,
$$
以及每块的非负矩阵 $x$，行用 $P,i$，列用本块实际位置 $j$。各矩阵是各自块末历史的函数。它们满足
$$
 \boxed{\begin{gathered}
      \sum_{P,i} x_{P i,j}^2\le C_\eta,\qquad
               \sum_j x_{P i,j}^2\le t^{-20\eta},\\
      x_{P i,j}\ne0\quad\Longrightarrow\quad
          t^{-a}\le\sqrt{n_t}\, x_{P i,j}\le t^{-a-\eta},
          \qquad
           |\operatorname{supp} x_{P i,\cdot}|\le n_t t^{2a-20\eta},\\
       w=\frac1{\sqrt{Y_t}}\sum_j x_{P i,j}(q_j-\widehat q_j),\qquad
             |\mathcal E_t(zw)|
                   \gtrsim_\eta \tau^{-1/4} t^{-1/2+2\eta}.
 \end{gathered}}                                                     \tag{2}
$$
这里对 $w$ 的中心化仍在块末进行。

## 平均未来位置

在[终点矩 (6)](stripprice.md#终点矩)中，先保留原有的 $v_{P i,j}$，只将与第 $i$ 行相乘的 $z_i^P$ 换成
$$
              \sum_{v\in I}\omega_i(v) z_v^P .
$$
可取权支在 $|v-i|_\infty\le h=\lfloor c l t^{\eta/2}\rfloor$，$c$ 充分小，$h=0$ 时不动。对于任意预定次数 $d$，取能精确再现该次数以下多项式的权，
$$
       |\omega_i(v)|\le C_d(1+h)^{-3},\qquad
       \sup_i\sum_v|\omega_i(v)|+\sup_v\sum_i|\omega_i(v)|\le C_d .
$$
测量盒是正比例长方体，故每个坐标至少有一个方向可在 $I$ 内走 $h$ 步。可取各坐标上单侧 $h$ 步内均匀权乘 $x/h$ 的 $d$ 次多项式，按再现条件解矩阵即可。$h$ 充分大时矩阵收敛到正定矩阵，有界时可只取原点。列和上界由支撑和高度得到。

记 $U_i$ 为块末原图真实过去的预测。可使
$$
                  \left\|U_i-\sum_v\omega_i(v)U_v\right\|_4
                                                 \le C_\eta b t^2 .
                                                                    \tag{3}
$$
事实上二阶误差的平方等于原插入差与镜像差的内积。当移动时，两侧所有点至少相隔固定比例 $l$。由[分离张量差分 (1)](../symmetric/chart.md#点上的界)，在其中一侧取 $d$ 次格差分至多 $C_d b^2 t^{-2\rho} l^{-d}$，另一侧只用绝对和。故二阶误差至多 $C_d b t^{-\rho}(h/l)^{d/2}$。八阶误差由单点预测至多 $C_d b t^{-\rho}$，选 $d$ 充分大并插值。由[无序对向真实过去的放大](../discovery/plane.md#一枚新点的预测)及磁四矩、(3)，相应 $z$ 误差的二阶范数为 $O_\eta(t^2)$。因此用原方向读数的行平均二阶界，这次替换对 $\mathcal E_t(zw)$ 的影响至多 $C_\eta t^2$。

将平均移到 $v_{P i,j}$ 的行指标上。新表的列二范数由行列绝对和仍至多 $C_\eta$，每个单项模至多
$$
                C_\eta(1+h)^{-3/2}
                     \le C_\eta n_t^{-1/2} t^{-1-3\eta/4}.
$$
因为 $l^3=n_t t^2$。每个位置只在一个单位时段中测量，故按时间积分后仍有这两条界。$t\to0$，可把末个上界换成 $n_t^{-1/2}t^{-1-\eta}$。

## 选取系数

扩大行表不改变[原点截止前的二阶界](stripprice.md#在读到自己以前保住响应)，故 (1) 的中项仍成立。其余两项按[大值截断](striprare.md#截掉小系数和大行)原证即可。按照同一截断，去掉行能量超过 $t^{-20\eta}$ 的行，再去掉绝对值小于 $n_t^{-1/2}t^{-1/2+3\eta}$ 的单项。列范数的常数只依赖 $\eta$，不影响原来各项相对 (2) 的正幂余量。保留部分按 $\sqrt{n_t}$ 倍的系数模分档，指数宽度取 $\eta$，再分正负。最多 $C_\eta$ 份，合用三角并将所选一档取绝对值得 (2)。这里允许一个固定的负号在配对外面，未假定 $z$ 与某个格点的振幅有正协方差。
