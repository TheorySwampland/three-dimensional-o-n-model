# 用增长阶数控制第二层小簇的全部有号磁读数

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限 $N\ge3$，在偶周期磁化率端点先取该温度的偶周期热力学极限。采用[补偿图](../duplicate/approach.md#参数)的 W、可积二荷纪录及全部记号，特别
$$
  s=1-q\ge\tau=\eta^2,\quad q_*-q\ge\vartheta s,\quad
  \epsilon=\sqrt{\tau/s},\quad r=s+\epsilon,\quad \eta |h|\le L .
$$
$\vartheta>0,L<\infty$ 固定，$h$ 沿第一轴。以下处理 $r$ 充分小的区间。取初图主磁窗 $v$，$Kv=v$，$\|v\|_2=1$，$K$ 是 $Y$ 的单轴零场协方差。$\mu$ 是单层按 $e^{h\cdot M}$ 倾斜的真实律，$M=Y_v$。$\mu$ 下横轴 $a\ge2$ 的二点矩阵记为 $T$。两层读数为 $X=\sqrt s(Y-vh),\,X'=\sqrt s(Y'-vh)$。

## 结论

取 $\delta=r^\theta$，$\theta>0$ 待选，按[逐胞扣除](cell.md#低空间模式与一层内部的符号簇)做空间投影 $F$，即每个边长 $\asymp 1+\delta R$ 的小胞保留一根 $v$ 在该胞的限制。置 $D=I-F$。取第二层 $a$ 轴内部 FK 开边，$w_C=|(X')^a|\mathbf1_C$ 为每一簇在主窗内的非负空间列，下文仅取 $v^{\mathsf T}w_C<s$ 的小簇。则对一切充分小的固定 $\theta>0$ 有 $c>0$ 使
$$
          \boxed{\qquad
       \mathbb E_Q\sum_{C\ {\rm 小簇}}
                   \langle X^a,D w_C\rangle^2\lesssim s\,r^c .
                    \qquad}                                        \tag{1}
$$
在 $Q$ 下这些平方的和不再使用确定列的单窗界逐个估计。关键是先在独立的 $\mu$ 下对整份和取 $k\asymp1/s$ 阶矩。去掉 $F$ 的误差只付一次算子范数乘 $k$，没有再把全部的迹乘以 $k$。

## 一个非负列的有号偏差

记 $W$ 为列 $w_C$ 拼成的矩阵，在本页中不再用此字母表示内积。先把它固定，取任一非负列 $z$ 及 $g=W z$。令
$$
           \ell=K(g,g)+K(Fg,Fg),\qquad
           H=\langle Y^a,D g\rangle .
$$
沿用[单胞投影后的估计](cell.md#扣掉每胞的局部投影)，给 $Y^a_g,Y^a_{Fg}$ 同除以 $\sqrt\ell$ 时，方差均有界，且后者四阶亏损至多 $C\tau^2\delta^{-12}$。若 $\ell=0$ 则 $g=0$，因为 $g\ge0$，零场核非负且有正对角。对 $t\in\mathbb R$ 用[两根窗的全轴上界 (2)](mask.md#在任意两根窗上保留高斯主项)，
$$
     \log\mathbb E_\mu e^{tH}\le
      \tfrac12 t^2 T(Dg,Dg)+C\eta\delta^{-3}|t|^3\ell^{3/2}
                              +C\eta^2\delta^{-6} t^4\ell^2 .        \tag{2}
$$
取 $k=\lceil A_*/s\rceil$，$A_*\ge1$ 固定，稍后取大。只取 $0<\theta<1/3$，有 $\epsilon\delta^{-3}\le1$。记
$$
        b(z)=T(Dg,Dg)+(\epsilon\delta^{-3})^{2/3}\ell .
$$
在 $b(z)>0$ 时取 $|t|=\sqrt{k/b(z)}$，则 (2) 右端至多 $C_{A_*}k$，因为 $\eta\sqrt k\le C_{A_*}\epsilon$。用两个符号，读 $\cosh$ 级数的非负项，
$$
       \mathbb E_\mu H^{2k}\le
               (2k)!\,\big(C_{A_*} b(z)/k\big)^k .                 \tag{3}
$$
若 $b(z)=0$ 也成立。

## 从正组合恢复全部平方

假设 $\Gamma$ 是与 $W$ 的列集同指标的实对称半正定矩阵，逐项非负，且
$$
                       b(z)\le z^{\mathsf T}\Gamma z
                                   \qquad(z\ge0).
$$
不要求这个二次型比较在有号列上成立。写 $\lambda=\|\Gamma\|_{\rm op}$，$b_*=\operatorname{tr}\Gamma$。置 $H_i=\langle Y^a,D w_i\rangle$，用 $i$ 为列编号，以下证明
$$
       \boxed{\qquad
           \left\|\sum_i H_i^2\right\|_{L^k(\mu)}
                        \le C_{A_*}(b_*+k\lambda).
           \qquad}                                                  \tag{4}
$$

可先给 $\Gamma$ 加上元素相等的任意小正矩阵，令 $p_i>0$ 是相应 Perron 列，即 $\Gamma p=\lambda p$，最后取极限。取任意 $k$ 个有区别的槽 $l$，给槽 $l$ 分配列号 $i_l$，允许重复。取
$$
       c_l=\left(\sum_{j=1}^k
             \Gamma_{i_l i_j}\frac{p_{i_l}}{p_{i_j}}\right)^{-1/2}.
$$
每个槽再分为两个标号，每个标号放 $c_l H_{i_l}$。任取这 $2k$ 个标号的一个子集相加，得到 (3) 中的一份 $H$，且 $z$ 非负。由逐项非负及加权算术几何平均，
$$
 \begin{aligned}
      b(z)&\le 4\sum_{l,j} c_l c_j\Gamma_{i_l i_j}\\
           &\le4\sum_{l,j} c_l^2
                          \Gamma_{i_l i_j} p_{i_l}/p_{i_j}=4k .
 \end{aligned}
$$
交替相加全部子集的 $2k$ 阶矩，只留下每个标号各取一次的项。用 (3) 及三角不等式，再除以 $(2k)!\prod_l c_l^2$，
$$
   \mathbb E_\mu\prod_{l=1}^k H_{i_l}^2
       \le C_{A_*}^k\prod_{l=1}^k
              \left(\sum_{j=1}^k
                 \Gamma_{i_l i_j}\frac{p_{i_l}}{p_{i_j}}\right).
                                                                    \tag{5}
$$
此处恰须保留同槽项 $j=l$，它的费用将在一圈长一时按迹支付。

将 (5) 对所有列号求和，右边展开为 $k$ 槽到自身的映射，每槽一条出边。逐次求和没有入边的槽，按 Perron 方程每次付 $\lambda$。每个剩下的圈长 $m\ge1$，比值抵消，付
$$
                 \operatorname{tr}\Gamma^m\le b_*\,\lambda^{m-1}.
$$
含 $j$ 个圈的映射个数至多
$\binom{k}{j} k^{k-j} e^k$。确实在各圈最小编号处去掉一条出边，至多有这么多选根和其余出边的方法，不计 $e^k$。余下是有向森林，若各树大小为 $l_1,\ldots,l_j$，恢复每条边的终点必须在本树内，故再乘 $\prod l_i\le e^k$ 足够。于是总费用至多
$$
       C_{A_*}^k\sum_{j=0}^k\binom{k}{j}
                         (k\lambda)^{k-j} b_*^j ,
$$
完成 (4)。

## 从独立层换回真竖边图

现在将 $W$ 和 $\Gamma$ 允许取决于第二层和独立种子。不妨令
$$
       J=\frac{\sum_i H_i^2}{C_{A_*}(b_*+k\lambda)}
$$
并约定分母为零时 $J=0$，此时各列读数为零。给定第二层及种子，在 $\mu^{\otimes2}$ 下由 (4) 有 $\mathbb E[J^k]\le1$。另一方面 $Q$ 相对这份律的密度至多 $e^{qZ/s}$，其中
$Z=\sum_i X_i\cdot X_i'$ 由[同场增量的指数矩](../duplicate/approach.md#条件均值与差的协方差)满足 $\mathbb E_Q e^{c_*|Z|}\le C$，$c_*>0$ 与 $A_*$ 无关。故 $l\ge1$ 时
$$
          Q\{J>l\}
           \le Q\{qZ>ks\log(l)/2\}+l^{-k/2}
                            \le C l^{-c_* ks/2}+l^{-k/2}.
$$
取 $A_*$ 充分大得 $\|J\|_{L^2(Q)}\lesssim1$。由 Cauchy 回到 $X^a=\sqrt s\,Y^a$，
$$
 \mathbb E_Q\|W^{\mathsf T}D X^a\|_2^2
       \lesssim s\big(\|\operatorname{tr}\Gamma\|_{L^2(Q)}
              +s^{-1}\|\|\Gamma\|_{\rm op}\|_{L^2(Q)}\big).
                                                                    \tag{6}
$$

## 小簇矩阵

对题设的小簇，取[小簇核上界](../duplicate/shell.md)中的两张逐项非负的半正定矩阵 $\Lambda,\Lambda_0$，在非负列上分别支配
$$
         W^{\mathsf T}D T D W,\qquad W^{\mathsf T}(K+F K F)W .
$$
只需所引各上界的二阶均值版本。具体地，存在 $a_0>0,C_0<\infty$，对一切充分小的 $\theta>0$，在 $Q$ 及内部 FK 的抽样下有
$$
   \begin{aligned}
         \|\|\Lambda\|_{\rm op}\|_2&\lesssim s\delta^{a_0},
               &\|\operatorname{tr}\Lambda\|_2&\lesssim s^{a_0}\delta^{-C_0},\\
         \|\|\Lambda_0\|_{\rm op}\|_2&\lesssim s\delta^{-C_0},
               &\|\operatorname{tr}\Lambda_0\|_2&\lesssim\delta^{-C_0}.
   \end{aligned}
$$
故在 (6) 取
$$
                    \Gamma=\Lambda+(\epsilon\delta^{-3})^{2/3}
                                               \Lambda_0
$$
就得到 (1)，只须 $\theta$ 小到 $a_0-C_0\theta>0,\ 2/3-(2+C_0)\theta>0$。这一步的 $A_*$ 固定后只影响常数，$\theta$ 可以只按空间幂选择。
