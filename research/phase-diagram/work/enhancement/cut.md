# 被动减键的净流割与三半幂倒数可和

研究推导，待复核。取[四分量真实无序带 (A)](interior.md#结论)，$G_q$ 为真实活动二点，$g_q$ 为轴向值。则对**每个** $0<q<q_*$，
$$
  \boxed{\qquad
       \sum_{j\ge0}\frac1{2^{3j}g_q(2^j)^2}<\infty,\qquad
            |x|^{3/2}G_q(x)\longrightarrow\infty .
           \qquad}                                                 \tag{1}
$$
[真实极限](interior.md#结论)的例外点可取任意周期局部聚点。特别平方泡图比 $(\log R)^2$ 增长快。这加强[首越的幂次](ridge.md#假想真实两平面温带的磁二点严格好于二次幂)，但没有给出严格超过 $3/2$ 的幂次。证明用[条件角图正矩不损幂](unit.md#结论)和 [XY 的净流穿割](../../../ising-to-o-n/work/infrared/inverse.md#有限割)。只须给被动减键导数付一份在两端同靠近一时才退化的权。

## 真实导数的边权

写 $\lambda=\lambda_q,\ A_{xy}=A^a(x,y)$，$P_i=r_i e^{\mathrm i\theta_i},\ a_i=r_i^2$，固定表后的零场全格自由角协方差记为 $\operatorname{Cov}_a$。对普通边 $e=ij$ 令
$$
   w_e=2-a_i-a_j,\qquad
    H_{xy;e}=\operatorname{Cov}_a(P_x\cdot P_y,P_i\cdot P_j)\ge0.
$$
在任一内闭区间上，几乎每个 $q$ 同时对所有 $x,y$ 有
$$
                 \partial_q G_q(x-y)
                    \ge c\sum_e\lambda(w_e H_{xy;e}) .              \tag{2}
$$
先在有限连通自由角子图 $D$ 上使用。给定其余全部表，$t=a_i$ 的条件密度与均匀律一致可比。$A_D(x,y)$ 的 $t$ 导数非负且至少为 $\beta/(2t)$ 乘图内与 $i$ 相邻各边的相应 $H^D_{xy;e}$ 之和。因 $\operatorname{Cov}(\mathbf1_{a_i>t},a_i\mid a_{\ne i})\ge c t(1-t)$，积分得
$$
      \operatorname{Cov}_\lambda(A_D(x,y),a_i)
                 \ge c\sum_{e\subset D:e\ni i}
                              \lambda[(1-a_i) H^D_{xy;e}] .
$$
用了格条件将条件协方差平均控制于全协方差。按[全表的增量 (3)](upper.md#全表上倾斜)中不取对数的证明，以被动边比较对 $i$ 求和并在 $q$ 上积分。先使周期极限给出 $\lambda$，再令 $D$ 增至全格，所有固定磁词均为角图的自由极限，用 Fatou 及[角律识别 (1)](interior.md#结论)。右边乘 $dq$ 受到左侧 Stieltjes 测度控制，故有 (2)。

## 在每张表上穿割

记 $y=4R e_1$，$1\le r<2R$，$\mathcal C_r$ 为从 $Q_r$ 指向外的全部格边。由[定向平方 (3)、(4)](../../../ising-to-o-n/work/os/direction.md#边定向的条件界)及[指定副本 (3)](../../../ising-to-o-n/work/infrared/inverse.md#有限割)，有
$$
   G_q(y)\le C\left(\sum_{e\in\mathcal C_r}\lambda(w_e H_{0y;e})\right)^{1/3}
     \left(\sum_{ij\in\mathcal C_r}
       \lambda\big[w_{ij}^{-1/2}(A_{0i} A_{yj}+A_{0j} A_{yi})\big]\right)^{2/3}.
                                                                    \tag{3}
$$
具体在固定表的有限自由角图上，记 $j_c,p_c$ 为双副本合计次数给定后对指定副本 $c$ 的定向均值与开迹访问概率。每个割有单位净通量，且 $|j_c|\le p_c^2$。用底边的 $w_e$ 作 Hölder，
$$
             1\le
       \left(\mathbb E\sum_{c}w_e j_c^2\right)^{1/3}
       \left(\mathbb E\sum_{c}w_e^{-1/2}p_c\right)^{2/3},
$$
两和都在割上。乘 $A_{0y}$，两项各吸收一份。第一项内和恰为 $\beta\sum w_e H_{0y;e}$，第二项内和为 $\beta/2$ 乘 (3) 第二个括号中未抽表的求和，因为每条实际角键含 $r_i r_j$，与 $A_{0y}$ 中的 $r_0 r_y$ 合成两份含权磁腿。固定割送自由极限再平均表，用 Hölder 得 (3)。

两点条件密度与先验一致可比，故 $\lambda w_e^{-p}\le C_p$ 对 $0<p<2$ 一致成立。在几乎处处 $q$，由[全阶正矩](unit.md#结论)，(3) 第二个括号至多
$$
                              C_q r^2 g_q(r)g_q(R).
$$
这里用[位置及近移比较](interior.md#空间位置)，两端距离分别至少 $r$ 及 $R$。$C_q$ 可以选成有限的可测函数，由全部点对的固定阶矩上确界及固定常数即可。

令 $R=2^m$。各割互不共边，若 $g_q(R)\le K g_q(4R)$，由 (2)、(3) 和按二进段求和，
$$
          \partial_q\log g_q(4R)
                  \ge c(q) K^{-2}
                              \sum_{j=0}^m \frac1{2^{3j}g_q(2^j)^2}.
                                                                    \tag{4}
$$
$c(q)>0$ 几乎处处，无需整段上有统一正底。

## 微分不等式

用[不规则尺度的最大值](../../../ising-to-o-n/work/infrared/inverse.md#对不规则尺度取最大值)。写 $g_j=g_q(2^j)$，令
$$
   P_m=(2^{3m}g_mg_{m+2})^{-1},\qquad
    D_k=\max_{m\ge k}2^{-2(m-k)}P_m,\qquad
                           S_n=\sum_{k=0}^n D_k.
$$
在满测集的补集采用任一单调延拓。由 $g_j\gtrsim 2^{-2j}$ 固定 $k$ 时只需有限个候选。取最小最大点 $m(k)$，和 $m(k)+2$ 比较即得 $g_{m(k)}\le 1024g_{m(k)+2}$。在共同可微点给达到者用 (4)。$m(k)$ 非降，按最大点对 $j\le k$ 分组求几何和，如所引证明即有
$$
          -D_k'\ge c'(q) D_k\sum_{j\le k} D_j,\qquad
                            -S_n'\ge c''(q) S_n^2 .
$$
故在任意内闭区间 $[a,b]$ 上有 $1/S_n(b)\ge\int_a^b c''(q)dq>0$，可先截 $c''\le1$。所有跳跃方向一致。令 $n\to\infty$，用 $D_k\ge(2^{3k}g_k^2)^{-1}$ 得 (1) 的求和。方向与全半径结论用轴向不增和方向比较。任一例外点可先取一个更小的好参数，周期单调性把该下界传给所选点。最后对平方泡图 $B_R=\sum_{Q_R}G_q(x)^2$，有 $B_{2^n}\gtrsim\sum_{j<n}2^{3j}g_{j+2}^2$，在最后半段用 Cauchy 及 (1) 的尾趋零即得 $B_R/\log^2 R\to\infty$。
