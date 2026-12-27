# 一段面的向量值绝对和

**研究推导，待复核。** 沿用[薄层实验](../discovery/tilt/thin.md)的三维最近邻零场 $N=3,4$、偶周期磁化率端点和同侧磁窗几何。把[一段面上的绝对和](../discovery/tilt/variation.md)换成每个活跃点对全部未来点的平方和开根，再对活跃点及时间取一次和。允许同时处理所有横向距离。下文的主项仍使用段末真实后验，给出一份加权线性读数。只在误差项和通常矩中去掉自适应系数。

## 一份向量值的凸比较

设 $\pi$ 为一份有限个实坐标 $q_j$ 的正关联概率律。$H=\sum_j q_j$，上标 $\circ$ 表在 $\pi$ 中心化。若一批实 Hilbert 空间向量 $v_j$ 满足 $\|v_j\|\le1$，则每个固定 $2\le p<\infty$ 有
$$
          \left\|\,\left|\sum_j v_j q_j^\circ\right|\,\right\|_{p,\pi}
                               \le C_p\,\|H^\circ\|_{2p,\pi}.       \tag{1}
$$
常数不依赖向量个数、空间维数。用于后验时允许在见到记录后选整张表。

取向量所张空间内独立于 $q$ 的标准高斯 $g$，令 $a_j=g\cdot v_j$。在高斯平均后，左边的 $p$ 次幂与 $\mathbb E_g\pi|\sum a_j q_j^\circ|^p$ 只差固定常数。按 $|a_j|\le1$ 及 $2^k<|a_j|\le2^{k+1}$ 分档，记后一档系数为 $a_j^{(k)}$。对每份固定高斯表，按[有序包络 (2)](../cascade/tree.md#用正关联控制任意局部函数)，这一档的和在 $2p$ 阶至多为 $C 2^k\|H^\circ\|_{2p,\pi}$。另一方面，
$$
   \mathbb E_g\pi\left|\sum a_j^{(k)} q_j^\circ\right|^2
      \le \max_j\mathbb E_g|a_j^{(k)}|^2
                      \sum_{j,l}\operatorname{Cov}_\pi(q_j,q_l)
      \le C e^{-c4^k}\pi|H^\circ|^2 .
$$
用到协方差逐项非负。联合概率上的两个范数插值后求和即可，第一档直接用有序包络。若取平凡的 $\max_j|a_j|$ 则会损失位置数的对数。

## 一段上的读数

取 $1<\rho<3/2$ 的[二荷纪录及窗口](../discovery/slab.md#设置和结论)，写
$$
        b=b_R,\quad n=R^3,\quad Y=n b^2,\quad
        \beta=3-2\rho,\qquad 0<\gamma<\beta .
$$
这里的 $\beta$ 只表幂次。$P$ 为零场下的 $F,G$ 之一，原文的 $h_i\lesssim b$。先取原温度的周期热力学极限。面按第一坐标从 $1$ 到 $R$ 顺序观察，每面一个单位时段，$J_s$ 是当前活跃点。要求对每个对齐二进时间块 $B$ 和其中活跃的 $j$ 有
$$
         \lambda_j(s)\sum_{v:\,v_1\in B} C_{jv}(s)
                    \le \tau (|B|/R)^\gamma,\quad 0<\tau\le1 .      \tag{2}
$$
位置限于测量盒 $I$，速率可预测。记 $c_j^L$ 为任一读数和 $q_j$ 的后验协方差，$\kappa_j^{L,M}$ 为 $L,M,q_j$ 的后验三阶累积量。以 $\mathbb E_s,\widehat{\ }_s$ 表报告后验。

固定一块 $B=[a,d]$，含 $l$ 个面，$t=l/R$，记
$$
              n_t=nt,\quad H_t=\sqrt{n_t Y t^\beta},
                                  \qquad u=\tau t^\gamma .
$$
取任意可预测列 $v_j(s)$，列范数至多一。写
$$
           W_s=\int_a^s\sum_{j\in J_r}v_j(r)q_j\,dr .
$$
给定时刻 $s$ 的记录后，过去系数在对真实信号积分时冻结。对本段任一确定子段 $[a',d']$，长 $h$，有
$$
       \left\|\,\left|W_{d'}-W_{a'}-
                 \mathbb E_{d'}(W_{d'}-W_{a'})\right|\,\right\|_p
                     \le C_p H_t (h/l)^{(1+\beta)/2}.              \tag{3}
$$
确实 $h\ge1$ 时系数仍逐列有界，用 (1) 后按条件 Jensen 回到原律，应用[薄层矩界 (8)](../discovery/slab.md#预定方向的费用)，所覆盖的面数至多 $h+2$。$h<1$ 时至多两面，系数多乘 $h$，而 $(1+\beta)/2<1$。该薄层矩证明只用 $1<\rho<3/2$。

令 $g$ 为独立的标准高斯行，$W^g_s=g\cdot W_s$，$L$ 是本段开始时已选定的标量原图读数，也允许使用 $g$。在联合律中
$$
  \left\|\left(\int_B\sum_j\lambda_j(c_j^{W_s^g})^2\,ds
               \right)^{1/2}\right\|_2 \le C\sqrt u\,H_t,\qquad
  \left\|\left(\int_B\sum_j\lambda_j(\kappa_j^{L,W_s^g})^2\,ds
               \right)^{1/2}\right\|_2 \le C\sqrt u\,\|L\|_4 H_t .
                                                                    \tag{4}
$$
说明时钟的幂。对确定子段及其开始时已选定的标量 $A,L$，
$$
    \left\|\left(\int\sum_j\lambda_j(c_j^A)^2\,ds\right)^{1/2}
                                     \right\|_p\le C_p\sqrt u\,\|A\|_p
                            \quad(p=2,4)
$$
由[顺序时钟](../discovery/tilt/clock.md#伴随估计)及[高阶时钟](../discovery/tilt/leg.md#一段时钟的高阶估计)得到。高阶时钟一节只用 (2)，不需要普通磁腿处的幂次限制。展开
$\kappa_j^{L,A}=c_j^{LA}-\widehat L c_j^A-\widehat A c_j^L$，首项用二阶，其余用四阶及 Doob，二阶范数至多 $C\sqrt u\|L\|_4\|A\|_4$。对 $W^g_s$ 按[二进兄弟段](../discovery/tilt/variation.md#可预测系数的累加)拆开，每个已完成左半段的贡献减去其终点后验均值后，在右半段中是已选定的 $A$，其四阶矩范数按 (3) 及高斯平均至多 $C H_t(h/l)^{(1+\beta)/2}$。同级右半段互不交，平方和开根还留 $(h/l)^{\beta/2}$，故各级可和。该推导允许 $L$ 与 $W_s^g$ 共用同一张 $g$。

## 只在终点取一对副本

取 $O(n_t)$ 个未来点 $i$，到块末面的第一坐标距离在 $[cl,C l]$，若 $l=1$ 也允许同面。以后还可允许块长为 $l$ 的固定倍数而距离保持上述范围。用这些点标记行，$\kappa_{ij}^P=\kappa_j^{P,q_i}$。每段末给定记录后取两份独立后验，按[逐面正密度 (2)](../discovery/plane.md#一枚新点的预测)记 $Z_i$。有
$$
     Z_i\ge0,\quad \mathbb E_d Z_i=c_i^P(d),\quad
       \mathbb E Z_i\le C b,\qquad
       \|Z_i\|_p\le C_p b t^{-\rho} .
$$
后两项分别由协方差非负超鞅、把当前密度投到原图真实过去而得，见[薄层 (3)](../discovery/slab.md#一层的更新)。把 $W_d$ 在段末对两份真实信号分别中心化为 $W^\circ,(W')^\circ$。则
$$
 \boxed{\quad
 \left|\mathbb E\int_B\sum_{i,j\in J_s}^{*}
                v_{ij}(s)\,\kappa_{ij}^P(s)\,ds
        -\mathbb E\sum_i Z_i(W_i^\circ+(W'_i)^\circ)\right|
      \le C u\, n_t b\,t^{-\rho}\sqrt{Y t^\beta} .
        \quad}                                                       \tag{5}
$$
星号表示 $j$ 在当前面而 $i$ 在上述未来点集。

用 $U_i$ 表段末原图真实过去对 $q_i$ 的预测。在本段只含这一枚未来点的联合矩中可把 $q_i$ 换成 $U_i$，有 $\|U_i\|_p\le C_p b t^{-\rho}$。记 $U^g=\sum g_i U_i$，则
$\|U^g\|_4\le C\sqrt{n_t}\, b t^{-\rho}$。对 $P,U^g,W_s^g$ 的后验三阶累积量用[末端漂移公式](../discovery/tilt/variation.md#末端投影和漂移)，并对 $g$ 平均。$W_s^g$ 的新系数给 (5) 的积分项。剩余三份漂移为
$$
    -\sum_j\lambda_j
       \big(\kappa_j^{P,U^g}c_j^{W_s^g}
              +\kappa_j^{P,W_s^g}c_j^{U^g}
              +\kappa_j^{U^g,W_s^g}c_j^P\big).
$$
用 (4) 及其证明中的确定读数界，三份的积分均值合计至多
$C u\|P\|_4\|U^g\|_4 H_t$，即所列误差。初值为零。末值对 $g$ 平均后逐行用无序对非负密度，正是 (5) 的第二项。给定记录后才冻结 $W_d$，没有把由不同时间选出的系数当成一份先验确定方向。
