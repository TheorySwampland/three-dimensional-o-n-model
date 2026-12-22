# 顺次启用各个坐标的一次方差上界

**研究推导，待复核。** 用[振幅高斯报告](../budget.md)的有限信号 $q_i$，所有逐点正权倾斜的协方差 $C$ 都逐项非负。这里允许每个坐标自有时钟，尤其可以一张面读完才读下一面。上界由单坐标累计时间决定，无须乘上面数。

## 伴随估计

在一段确定时间内，$\chi_i(s)\ge0$ 确定，$\int\chi_i(s)\,ds\le1$。对本段允许启用的坐标集 $A$，取固定 $w_i>0$，$H_A=\sum_A w_i q_i$，假设
$$
       \lambda_i(s)\le
                u\chi_i(s)\frac{w_i}{(C(s) w)_i},\qquad
        (C(s) w)_i=\sum_{j\in A} C_{ij}(s)w_j .                       \tag{1}
$$
$\lambda_i$ 是高斯报告的可预测速率，未启用处取零。原图外的随机性只经由报告噪声进入。用 $\widehat P_s$ 为后验均值，$c_i^P=\operatorname{Cov}_s(P,q_i)$。对任意平方可积原图读数 $P$，有
$$
 \boxed{\quad
      \mathbb E|\widehat P_{\rm end}-\widehat P_{\rm start}|^2
             =\mathbb E\int \sum_{i\in A}\lambda_i(c_i^P)^2\,ds
                  \le u\,\mathbb E\operatorname{Var}_{\rm start}P .
       \quad}                                                        \tag{2}
$$
条件于开始历史后也成立，包括 $P$ 的选取依赖开始历史的情形。允许信号坐标数固定后任取有界速率，再考虑尺度极限。

**证明。** 对可预测平方可积函数 $x_i(s)$ 设
$$
          V=\sum_i\int x_i(s)\sqrt{\lambda_i(s)}
                                 (q_i-\widehat q_i(s))\,ds .
$$
将 $\mathbb E V^2$ 展为双重积分，先记 $s\le t$。对时间 $t$ 的历史条件化，相应项变为
$$
     \mathbb E\Big[
       x_i(s)\sqrt{\lambda_i(s)}
       x_j(t)\sqrt{\lambda_j(t)}\,C_{ij}(t)\Big] .
$$
因在后时刻第二枚因子已条件中心化。用 $C_{ij}(t)\ge0$，把两份 $x\sqrt\lambda$ 的乘积以上界
$$
     \tfrac12\left[
       x_i(s)^2\lambda_i(s)\frac{\chi_j(t)w_j}{\chi_i(s)w_i}
        +x_j(t)^2\lambda_j(t)\frac{\chi_i(s)w_i}{\chi_j(t)w_j}\right]
$$
替换，只读两份 $\chi$ 皆正之处。对第一项再条件回 $s$，有
$\mathbb E[C_{ij}(t)\mid\mathcal F_s]\le C_{ij}(s)$，
由[协方差漂移](../column.md#证明)非正。第二项已有 $C_{ij}(t)$。按 $t<s$ 的对称部分一并求和，每一项在自己的时刻配到 $Cw$，另一个时间积分对该坐标至多为一。因此
$$
              \mathbb E V^2\le u\,\mathbb E\int\sum_i x_i^2\,ds .
$$
又 $\mathbb E V P=\mathbb E\int\sum x_i\sqrt{\lambda_i}c_i^P\,ds$，故对偶性给出 (2)，等式是后验均值的创新等距。更一般地 $\chi_i$ 可在开始历史内选定。

## 一份有符号的顺序和

设每个位置只在其所属面的一个单位时段活跃，固定这些位置的集合 $B$。对每个 $j\in B$ 取可预测 $|x_j(s)|\le1$，记
$$
    W=\sum_{j\in B}\int_{\text{该面}}x_j(s)q_j\,ds,\qquad
    H_B=\sum_{j\in B}q_j .
$$
在读完 $B$ 的全部时段后，$W$ 的系数已知。对每个 $p\ge2$，
$$
             \mathbb E\mathbb E_s|W-\widehat W_s|^p
                         \le C_p\,\mathbb E|H_B-\mathbb E H_B|^p .
                                                                    \tag{3}
$$
此处 $s$ 在所有系数确定之后。事实上在这份后验上，取两个独立副本，$\Delta q=q-q'$。正系数部分和负系数部分分别处理，对非负系数用[递增函数的凸比较](../table.md#可在另一块乘任意磁词)。只需两个线性量协方差非负及凸函数导数与另一递增线性量正关联。振幅后验始终满足 FKG。然后用条件 Jensen 与原图高矩即可。适用于任意确定子段内收集的 $W$，此时只用该段的坐标。下页在[一段面上的符号选择](variation.md)用到的是 (3) 的中心化版本，$W$ 的未中心化高矩可以很大。
