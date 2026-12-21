# 周期选取厚壳时的高斯区和高响应区

用[磁窗附近的厚壳](../speed/curvature.md)中的三维临界 XY 自由态、单尺度增长及 $X=X_R,A_R,\Gamma_R$。沿本列假设全部归一磁场极限为高斯，且有该文的固定正时间窗 $U$ 满足
$$
                         \liminf_R\|(P-L)U\|_2>0 .
$$
取 $H\to\infty$，$H\le c R$，
$r_*=\limsup_R\log\Gamma_R/\log H<1/4$。令
$$
      w=(\Gamma_R/H)^{2/3},\qquad
      k=\lfloor H^\alpha\rfloor,\qquad
            0<\alpha<0.14\cdot\tfrac23(1-r_*) .
$$
在该文嵌套盒的时间及横向扩张中，用宽度 $h=\lceil K w R\rceil$ 的基本壳，$K$ 充分大。将它们从里至外编号，选取模 $k$ 等于 $j$ 的全部基本壳，记并集为 $D_j$。余下记录均不提供，$j$ 与自旋无关。

## 结论

用 $U_j=(s_i/\sqrt X)_{i\in D_j}$，沿布朗历史观察 $s U_j+W_s$，$C_{j,s}$ 为 $U_j$ 的后验协方差，$s/X$ 为原始精度。

1. 任意固定 $T$，有 $c_T>0$ 使
   $$
          \boxed{\quad
            \sup_j\Pr\left\{
                \sup_{0\le s\le k T}s\|C_{j,s}\|_{\rm op}>1-c_T
                        \right\}\ \longrightarrow0 .
              \quad}                                                 \tag{1}
   $$
   而且一致于 $j$，在这些精度下 $U$ 的最优预测与最优线性预测的均方差趋零。这里只需高斯极限与增长前提，不需预测差。
2. 取充分慢的 $T_R\to\infty$，$a=kT_R$，及任意固定
   $$
              1<\kappa<
                 \frac{\tfrac43(1-r_*)-\alpha}{1-\alpha}.
   $$
   在占比趋于一的余数 $j$ 上，各有确定时刻 $s_{R,j}\in[a,H]$，满足
   $$
      \boxed{\begin{aligned}
        \Pr\left\{\sup_{a\le s\le H}s\|C_{j,s}\|_{\rm op}>\kappa\right\}
                &\ge c(a/H)^\kappa,\\
        \Pr\{s_{R,j}\|C_{j,s_{R,j}}\|_{\rm op}>\kappa\}
                &\ge c(a/H)^\kappa
                   \left((H/k)^{5/2}+H^2 k^{-1}\log(2R)\right)^{-1}.
      \end{aligned}}                                                 \tag{2}
   $$
   $T_R$ 可使 (1) 中 $T$ 换成 $T_R$ 后仍有一个趋零的正余量 $c_{T_R}$ 和趋零的例外概率。

因此在允许的壳阵列上可以把先验高斯上界向右延长到随 $H$ 的固定正幂增长的原始精度倍率。这个上界使用的总观测量仍是有限的有效强度，不能用来限制在全部格点给同样高精度的报告。

## 低精度端的测度

赋每个被观测点质量 $k/R^3$。对宏观半径 $\rho\ge1/R$ 的球，有一致上界
$$
        \nu_j(B_\rho)\le C\min(k\rho^3,\,\rho^3+k w\rho^2).
$$
第一项来自格点总数，第二项按六个面分别计算，宽度 $O(w)$ 的一族平行层的起点间距为 $k h/R$。由 $k\le w^{-0.14}$，$\rho\le w$ 用第一项，$\rho>w$ 用第二项，即有 $\nu_j(B_\rho)\le C \rho^{2.86}$。故[加权整盒比较](measure.md)适用。对 $\nu_j$ 的信号正是 $\sqrt k U_j$，精度 $t$ 对应这里的 $s=kt$，其归一协方差为 $s C_{j,s}$。这给出 (1) 和未来插入的结论。$T_R$ 的选择用对角抽取。

## 典型余数的两端方差

基本壳宽度至少为[较弱精度厚壳](../speed/curvature.md#更弱精度的厚壳)对 $H/X$ 所需的值，因 $X\le A_R R^{3/2}$。壳数 $n\asymp1/w$。该文各壳的预测误差有 $\sum_i\mathbb E|T_i-M_i|^2\le C$，故除去占比至多 $1/\log H$ 的余数，所选壳的误差和至多 $C(\log H)/k$。该选择只依赖未给报告前的分布。每个余数所选壳数 $\asymp n/k$。按[平均后消去噪声](../posterior/shell.md#消去独立观测噪声)，得到有界 $V_j$ 一致逼近 $PU$ 至任意小的固定误差，并且
$$
         F_j(H)=\mathbb E\operatorname{Var}(V_j\mid H U_j+W_H)
                      \le C k w^2\log H .
$$
由 (1) 后的线性预测结论及预测差，$F_j(a)$ 有一致正下界。故 $F_j(H)(H/a)^\kappa\to0$。用[停止公式](../posterior/hazard.md#同一个停止公式)即得 (2) 第一行。

## 高精度端的费用

按[切向分带](tangent.md#在长方向上分带)先把六族面对应的区域分开，各点只分配给其中一族。固定一族，选面内一个坐标为时间。在每个固定时刻，余下二维坐标中的有效面积与半径 $\rho$ 的交集至多
$C\min(\rho^2,\rho^2/k+w\rho)$。因此对 $G/X$ 的二维宏观行和至多
$$
                C(\sqrt w+1/k)\le C'/k .
$$
在半径小于 $w$ 处用整圆盘，其余用第二项分壳。可取时间带宽 $l\asymp c_1 k/H$，带内总宏观体积至多 $C l/k$。所以单带与镜像的核算子范数至多 $C l/k$，反射迹至多 $C k^{-1} l^{-1/2}$，平方迹至多 $C(l/k)\log(2R)$。把[切向分带的幂积分](tangent.md)中的带数改成 $O(1/l)$，全体报告在 $2H$ 的纯噪声似然满足
$$
        \log\mathbb E F_{2H}^{\epsilon}
               \le C\epsilon\left((H/k)^{5/2}
                                       +H^2 k^{-1}\log(2R)\right),
                     \qquad\epsilon=c_2 l .
$$
仍由[历史最大值及确定时刻的积分](tail.md)即得 (2) 第二行。这里各个上界一致于余数。
