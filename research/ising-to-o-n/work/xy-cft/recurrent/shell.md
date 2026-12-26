# 每个所选母尺度都有固定的二荷壳质量

**研究推导，待复核。** 取[正密度母尺度与相对幂降](power.md)的三维临界自由 XY、$u_R,b_R,d_R,q_j,\mathcal E,\mathcal A$。写 $K(x)=\mathbb E z_0^2\bar z_x^2$，$Y_R=\sum_{x\in Q_R}K(x)$，并记
$$
  w_j=2^{3j}b_{2^j}^{\,2},\qquad
  H_j=2^{3j/2} A(2^j e_1)
$$
其中 $A$ 是普通无限臂的一访概率。本页给出
$$
       \boxed{\qquad
           \inf_{j\in\mathcal A} w_j>0,\qquad
                         Y_R\gtrsim\log(2+R).
              \qquad}                                               \tag{1}
$$
特别地，若二荷盒和至多有对数增长，普通二点的局部强 $L^2$ 收敛、全部过去的超三半次增长和非高斯双向复返可在同一列取得。后文给出更宽的条件。仅用 (1) 尚未涵盖所有二荷盒和介于对数和正幂之间的情形。

## 一般半径对指定点的两边估计

沿用[两个上包络](power.md#在含许多非高斯纪录的区间内支付) $B_i,U_i$，取相同的 $\rho<3$。由[任意尺度的一访上界 (1)](../../embedding/association/residence-power.md#结论)，$H_i\lesssim 2^{3i/2} B_i$。固定 $j\in\mathcal A$。则
$$
 \begin{aligned}
    H_i+\sqrt{w_i}
       &\lesssim 2^{(\rho-3/2)(j-i)}\sqrt{w_j} &&(i\le j),\\
    H_i+\sqrt{w_i}
       &\lesssim 2^{(1/2-\eta_1-\alpha)(i-j)}\sqrt{w_j} &&(i\ge j).
 \end{aligned}                                                       \tag{2}
$$
第一式用 $B_i\le2^{\rho(j-i)}B_j$。第二式由母尺度向外的普通增长上界，
$$
            U_i\lesssim 2^{-(1+\eta_1)(i-j)}U_j,
              \qquad q_i/q_j\lesssim 2^{-\alpha(i-j)} .
$$
在 $U_i$ 中，下标不超过 $j$ 的项按原上包络递减，更晚的项直接用母尺度比较。可先缩小 $\eta_1$ 使 $1+\eta_1<\rho$。由 $B_i\asymp q_i U_i$ 和 $B_j\asymp b_{2^j}$ 即得。

## 一次固定长的跨壳比较

记 $\tau_r=A(re_1)/u_r,\ t_r=A(re_1)/G(re_1)$。取 $n\in\mathcal E$，$n\ge j+8$。[有限外端的跨壳比较 (3)](../../embedding/association/finite-loss.md#平均窗口)给
$$
  1\le C\left[
     \frac{t_{2^n}}{\tau_{2^j}}
     + H_{j-4}\sum_{i=0}^{j+2}2^{-3(j-i)/2}H_i
     +\sum_{i\ge j}2^{-(i-n)_+}H_i^2
         \right].                                                    \tag{3}
$$
这里保留近项的乘积，见[同一估计的二进版本 (4)](../../embedding/association/transit.md#取最后一个仍有信号的尺度)。若先将它换为加权平方和，只用 $\rho<3$ 时未必可和。常数不依赖 $n-j$，因为 $n$ 的轴值下界在整个 $\mathcal E$ 一致。

由[荷比幂降 (5)](power.md#在含许多非高斯纪录的区间内支付)，首项至多 $C'2^{-\alpha(n-j)}$。取充分大的固定 $m$，使首项在 $n\ge j+m$ 时连同常数至多 $1/2$。用 $j$ 向外的 $\mathcal E$ 密度，在 $[j+m,j+\lceil 2m/\beta\rceil]$ 内取一个这样的 $n$。将 (2) 用于 (3)。第二项至多
$C w_j\sum_{l\ge0}2^{-(3-\rho)l}$
加固定倍 $w_j$。末项至多 $C_m w_j\sum_{l\ge0}2^{-2(\eta_1+\alpha)l}$，两者均有限。故 $w_j\ge c_m>0$。原估计要求 $j$ 足够大，有界例外以二荷相关严格正补齐。由于
$$
               Y_{2^n}\asymp 1+\sum_{i=0}^n w_i
$$
由二荷位置单调及各壳的点数得到，(1) 的第二项即由 $\mathcal A$ 的正下密度给出。未要求三荷的相对幂降。

## 交到超三半次纪录上的一个条件

先将 $\alpha$ 缩小至 $\rho-3/2$ 以下。如果对某个 $\theta\in(0,\alpha)$、某个固定 $B$，满足
$$
               j\in\mathcal A,\qquad
            \max_{i\le j} 2^{-2\theta(j-i)} w_i\le B w_j              \tag{4}
$$
的指标有正上密度，则有一份双向复返的非高斯样本 $\lambda>3/2$，且其实现列有统一的原格超三半历史。确实在这样的 $j$，任意 $i\le j$ 满足
$$
    \frac{u_{2^i}}{u_{2^j}}\lesssim
       \frac{B_i}{B_j}\,\frac{q_j}{q_i}
             \lesssim_B 2^{(3/2+\theta-\alpha)(j-i)} .
$$
这里因 $\theta<\rho-3/2$，由 (4) 得 $B_i\lesssim_B b_{2^j}2^{(3/2+\theta)(j-i)}$。因此
$$
          X_l/X_R\lesssim_B(l/R)^{3/2+\alpha-\theta}
                         \qquad(1\le l\le R,\ R=2^j).
$$
按满足 (4) 的上密度前缀取平移极限并记录该事件，在指示为一且可双向复返的典型根上，此历史给 $\lambda\ge3/2+\alpha-\theta$。局部强 $L^2$ 收敛用[同列选择后的支配收敛](../slope.md#合并两种选择时的精确损失)。

(4) 的一个充分条件是对某个 $p>0$ 有
$$
       \boxed{\qquad \liminf_{n\to\infty}
                \frac1n\sum_{i=0}^n w_i^p<\infty .\qquad}           \tag{5}
$$
事实上 (4) 左边的最大值取 $p$ 次方后至多为相应几何卷积。由 (5) 在该前缀列上的均值有统一上界。再用 (1) 的第一项及 $\mathcal A$ 的正下密度，固定充分大的 $B$ 后 (4) 有正上密度。$p=1$ 时正是某列上 $Y_R=O(\log R)$。

甚至只要
$$
          \lim_{K\to\infty}\liminf_{n\to\infty}
               \frac{\#\{0\le i\le n:w_i>K\}}{n}=0 .               \tag{6}
$$
固定 $\theta$ 如上。若 (4) 在 $j\in\mathcal A$ 失败，取 $i<j$ 满足 $w_i>B w_j 2^{2\theta(j-i)}$。因 $w_{i+1}\le8w_i$，在 $i$ 以前含 $i$ 的 $1+\lfloor\theta(j-i)/3\rfloor$ 层均有 $w_l>cB$，其中 $c=\inf_{j\in\mathcal A}w_j$。取 $B>w_0/c$，由 $w_i\le8^i w_0$ 这些层不会越过零。故有一个以 $j$ 为右端点的区间，至少固定比例 $c_\theta$ 的指标有 $w_l>cB$。从右到左选取这样的区间，每次以尚未覆盖的最右坏指标为右端点，取出的区间互不相交。于是前缀内失败数至多 $c_\theta^{-1}\#\{0\le l\le n:w_l>cB\}$，由 (6) 和正下密度即得 (4) 的正上密度。

所以除去[二荷盒和有正上幂](../winding/record.md#同一列的两个性质)的情形，若上述选择仍不成功，则 $Y_R=R^{o(1)}$，与此并存的是任给常数 $K$，均有一致正下密度的壳满足 $w_i>K$。此处一致性针对下密度，允许进入相应估计的前缀长度依赖 $K$。
