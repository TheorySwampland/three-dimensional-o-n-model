# 第二个可预测累加量可按一列同时取高矩

**研究推导，待复核。** 沿用[有限套稀疏累加](finite.md)的开关试验。在四阶交换量的第二次漂移中，可以将第二个累加量按整个目标列取八阶范数，代价至多为逐列应付的二阶尺度。这一步给同一乘积中出现两个随机累加量时使用。

## 后验中的向量凸比较

取[条件回归单调性](maximum.md#条件最大值界)下的有界实向量 $X$，令 $a_i$ 为有限维实 Hilbert 空间的向量，$\|a_i\|\le w_i$。则
$$
       \boxed{\qquad
        \left\|\sum_i a_i(X_i-\mathbb E X_i)\right\|_{L^8(\ell^2)}
                   \le C\left\|\sum_i w_i(X_i-\mathbb E X_i)\right\|_8 .
           \qquad}                                                  \tag{1}
$$
常数与维数无关。和[有号表的最大值](maximum.md)一样，可以在给定报告后使用，权和向量可依赖该报告。

给出证明。依次给出每枚坐标，写 $\mathcal A_i$ 为此前及当前坐标生成的域，$M_i,L_i$ 为左右两侧读数的条件均值鞅，起点为零。给定 $\mathcal A_{i-1}$ 再对当前坐标抽两份独立值时，$M_i$ 之差的模至多为 $L_i$ 之差的绝对值。故条件 Jensen 给
$$
     \mathbb E_{i-1}\|\Delta M_i\|^r
                  \le 2^r \mathbb E_{i-1}|\Delta L_i|^r,\qquad r=2,8.
$$
记 $B_i=\sum_{t\le i}\mathbb E_{t-1}|\Delta L_t|^2$，终点下标为 $d$。有
$$
        \|B_d\|_4\lesssim \|L_d\|_8^2,\qquad
                     \sum_i\mathbb E|\Delta L_i|^8
                               \lesssim\mathbb E|L_d|^8 .
$$
首式用 $B_d^4\le4\sum_i B_i^3\Delta B_i
=4\sum_i(B_d-B_{i-1})\Delta(B_i^3)$。给定 $\mathcal A_{i-1}$，首因子的均值至多 $\mathbb E_{i-1}|L_d|^2$，后一因子已知，故用 Doob 和 Hölder 即得。次式用
$|x+y|^8-|x|^8-8x^7y\ge c |y|^8$，由齐次性、严格凸性及无穷远的二次余项可知 $c>0$。

向量的八次幂扣去常数和一次项后的余项至多 $C(\|x\|^6\|y\|^2+\|y\|^8)$。故对 $M_i$ 逐步使用，
$$
      \mathbb E\|M_d\|^8
          \lesssim\mathbb E[\sup_i\|M_i\|^6 B_d]+\mathbb E|L_d|^8
          \lesssim \|M_d\|_8^6\|L_d\|_8^2+\|L_d\|_8^8 .
$$
吸收即为 (1)。

## 固定时间块中的一列

用[小立方体代表](finite.md#小立方体代表和连续权)，记 $D_0$ 为对齐块，$\mathcal J$ 为全部目标，$Q_j=A_{c(j)}$。写
$$
        N_0=n v,\quad M=n b v^{1-\eta},\quad
        m=b v^{-1-3\eta},\quad u=C_0\tau v^\gamma,\quad
                           d_0=n v^{3+3\eta}.
$$
$N_0$ 与分量数无关，$|\mathcal J|\lesssim N_0$。以下 $B\subset D_0$ 为确定子段，$r=|B|/(vR)$。定义
$$
    V_j=\int_B\sum_k\lambda_k c_{Q_j k} q_k\,ds,\qquad
             c_{Q_j k}=\operatorname{Cov}_s(Q_j,q_k).
$$
给系数乘任意模至多一的可预测数，或将 $Q_j$ 换成其绝对权平均也允许。以 $V_j^\circ$ 表减去段末后验均值。则
$$
     \boxed{\qquad
       \|(V_j^\circ)_{j\in\mathcal J}\|_{L^8(\ell^2)}
              \lesssim u r^{1-\eta} M/\sqrt{d_0}
              \le \sqrt{N_0}\,u r^{1-\eta}m .
          \qquad}                                                   \tag{2}
$$
对 $\lambda_k c_{Q_j k}$，逐个活跃点 $k$ 及逐时，沿 $j$ 的绝对和至多 $C u$。这是因 $\overline H=\sum_j\overline Q_j$ 的原点系数有界，且全在距当前面 $O(vR)$ 的加厚层内，故可用[时钟中的薄层行和](switch.md#一份时钟)。同样每项至多 $C u/d_0$，因为单个核最大权为 $O(1/d_0)$。所以沿 $j$ 的二范数至多 $C u/\sqrt{d_0}$。在段末用 (1)，取标量权为此界乘各格点在该子段的启用时长，再用[薄层高矩 (3)](response.md#一段内的平方积分)。这给出 (2) 首步。末步用 $M/(\sqrt{d_0 N_0}m)=v^{\eta/2}$。若 $d_0<1$，上面的最大权界仍成立。

## 四阶漂移中的两份累加量

取左右兄弟段 $L,B$，各占 $D_0$ 的比例为 $r$。固定一枚目标 $l$。取 $T$ 为一枚开关，$U=Q_l$，另有一列 $W_j$ 在 $L$ 末的系数已确定，减去该时刻后验均值后满足
$$
                        \|\max_j|W_j|\|_4\le A .
$$
以 $V_{j,s}$ 为 (2) 中在 $B$ 上从头累加到 $s$ 的读数。对每个 $j$，在 $\mathcal T_s(T,W_j;U,V_{j,s})$ 中只取冻结读数后的漂移，记为 $D_j(s)\,ds$。则
$$
     \boxed{\qquad
         \sum_j \mathbb E\int_B |D_j(s)|\,ds
                \lesssim N_0\, u^2 r^{\gamma+1-\eta} A m^2 .
          \qquad}                                                   \tag{3}
$$
因此不必要求 $W_j$ 有任意高阶的小量。下文说明这里同时用高阶和二阶空间范数的顺序。

先用在某一小段起点系数已知的向量 $V=(V_j)$，假设 $\|V\|_{L^8(\ell^2)}\le A'$，小段时钟为 $a$。对于起点确定的任意向量读数 $F$，有
$$
   \left\|\left(\int\sum_k \lambda_k
             \|\operatorname{Cov}_s(F,q_k)\|_2^2 ds\right)^{1/2}
                     \right\|_{L^p}
                \lesssim_p \sqrt a\,\|F\|_{L^p(\ell^2)},\quad p>2 .    \tag{4}
$$
范数内的下标二指向量的欧氏范数。按[高阶时钟 (3)](../discovery/tilt/leg.md#一段时钟的高阶估计)，只须把任意时刻起的条件二阶式先对坐标相加，再对总积分作相同的增过程估计。取后验均值的时间上确界用 Doob，其 $\ell^2$ 范数可先用 $\widehat{\|F\|_2}$ 上控。对于只含 $W$ 的向量均值也能用 $\max_j|\widehat F_j|\le\widehat{\max_j|F_j|}$。

将[冻结漂移 (3)](drift.md#一对浅点上的漂移)中每一项展开，先让 $q_k$ 各自中心化。每一单项有两枚与 $q_k$ 的协方差、若干后验均值。$T,W_j,U,V_j$ 各出现一次，可以位于同一乘积读数中。对 $j$ 的求和用以下两种情形。

* 若 $W_j,V_j$ 在同一个因子中，该因子作向量，$\|(W_j V_j)_j\|_2\le\max_j|W_j|\cdot\|V\|_2$，对 $j$ 求绝对和付 $C\sqrt{N_0}$。其余因子与 $j$ 无关。
* 若不在同一因子，两个因子在每个 $s,k$ 先沿 $j$ 用二阶 Cauchy，含 $W_j$ 的向量以 $\sqrt{C N_0}\max_j|W_j|$ 上控，含 $V_j$ 的向量仍取二范数。此处必须先在同一时刻取向量范数。

再对 $s,k$ 把两个协方差用积分 Cauchy，均值用时间上确界。相应原图范数上，$W$ 用四阶、$V$ 用八阶、$U$ 用十六阶、$T$ 有界。故即使它们全在同一乘积读数中，倒数之和至多 $7/16<1/2$，足够在 (4) 中取 $p>2$。由 Hölder，小段的漂移总费用至多 $C\sqrt{N_0}\,a A A' m$。

最后在 $B$ 内再逐级取左右兄弟段。某一级的半段占 $B$ 比例为 $h$。对每一对，左段 $V$ 可在左段末先减去后验均值，按 (2) 取 $A'=C\sqrt{N_0}u(rh)^{1-\eta}m$，右段用时钟 $a\le C u(rh)^\gamma$。同级共 $O(1/h)$ 对，因 $\gamma+1-\eta>1$，沿级求和得到 (3)。这种分解只用于冻结读数后的漂移，逐时累加的系数微分在[原来的第二次漂移](weight.md#第二个读数进入漂移时)中另行处理。
