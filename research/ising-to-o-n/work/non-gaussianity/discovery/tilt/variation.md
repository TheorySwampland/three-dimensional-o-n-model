# 一段面上的三次矩绝对和

**研究推导，待复核。** 沿用[一侧报告](../plane.md)的三、四分量临界态及磁读数 $P=F,G$，也适用于该文的 XY。设 $R$ 为二进半径，$b=b_R$，$Y=R^3 b^2$，假设
$$
      b_l\le C_0(R/l)^\rho b,\qquad
                      \rho=101/100,\quad 1\le l\le R.
$$
取 $I\subset[1,R]\times[-R,R]^2$，磁窗在 $x_1\le0$，要求 $0\le h_i\le C b$ 于 $I$。每面只在自己的单位时段内读取，按第一坐标递增。令 $0<\tau\le1$。对每个长度 $l$ 的对齐二进时间块 $B$，要求
$$
        \lambda_j(s)\sum_{k\in B} C_{jk}(s)\le
                   u=\tau t^{24/25},\qquad t=l/R                   \tag{1}
$$
于 $j$ 在该块的活跃时段内。$k\in B$ 表这一段所有格面内的观测点，包含已经读过及尚未启用的点。一个合法的速率选择见[局部锥](cone.md)。

## 结论

取坐标 $i_1$ 比该块末面的第一坐标至少大 $l$ 的点 $i$，要求 $h_i\le Cb$，无需 $i\in I$。取 $l\le r\le C R$，在每张面 $J_s$ 内只检验任意固定的半径 $r$ 切向方块 $A$。写 $z=r/R$，令
$$
       M=\sqrt{l r^2 Y z^{3-2\rho}} .
$$
则有
$$
   \boxed{\qquad
    \mathbb E\int_B\ \sum_{j\in J_s\cap A} |\kappa_{ij}^P(s)|\,ds
         \ \le C b\,t^{-1/10} M .
         \qquad}                                                      \tag{2}
$$
关键是绝对值在每个格点及每个时刻里面。直接对每面的张量和作估计会引入只有二维的行和。这里的 $M$ 只用三维盒和。$z$ 超过一的部分都只改变常数。

## 确定读数的积分

用 $c^L$ 表读数 $L$ 对各信号的后验协方差，$\kappa_j^{L,A'}$ 表 $L,A',q_j$ 的后验三阶累积量。在本块任一子段开始前已经确定的原图读数 $L,A'$，包括凭开始历史选定的读数，满足
$$
 \begin{aligned}
   \left(\mathbb E\int\sum_j\lambda_j(c_j^L)^2\right)^{1/2}
        &\le\sqrt u\,\|L\|_2,\\
   \left(\mathbb E\int\sum_j\lambda_j(\kappa_j^{L,A'})^2\right)^{1/2}
        &\le C u^{9/20}\|L\|_{64}\|A'\|_{64}.                        \tag{3}
 \end{aligned}
$$
积分限于该子段。首式是[顺序时钟 (2)](clock.md#伴随估计)，对子段仍用母块的行和即可。次式写
$\kappa_j^{L,A'}=c_j^{LA'}-\widehat L c_j^{A'}-\widehat{A'}c_j^L$。
首项直接用第一行。对另外两项，记 $V=(\int\sum\lambda_j(c_j^L)^2)^{1/2}$，由后验鞅及 Burkholder–Davis–Gundy 有 $\|V\|_4\le C\|L\|_4$。在此式及二阶式间按 $9/10,1/10$ 插值得 $\|V\|_{40/19}\le C u^{9/20}\|L\|_4$，乘以 $\sup|\widehat{A'}|$ 用 $40$ 阶 Doob 估计即可。各读数可先减去子段开始前的任意已知常数。

## 可预测系数的累加

取任意可预测 $|x_j(s)|\le1$，令
$$
     W_s=\int_{B\text{ 起点}}^s
                 \sum_{j\in J_v\cap A} x_j(v) q_j\,dv.
$$
每次后验取矩时只冻结截至 $s$ 的系数。将 (3) 的 $A'$ 换成 $W_s$，右端的 $\|A'\|_{64}$ 可换成 $C M$，即
$$
 \begin{aligned}
    \left(\mathbb E\int_B\sum_j\lambda_j(c_j^{W_s})^2\right)^{1/2}
              &\le C\sqrt u M,\\
    \left(\mathbb E\int_B\sum_j\lambda_j(\kappa_j^{L,W_s})^2\right)^{1/2}
              &\le C u^{9/20}\|L\|_{64} M .                         \tag{4}
 \end{aligned}
$$

证明把 $B$ 连续二等分。对时刻 $s$，$W_s$ 恰由其左侧各层已完成的兄弟段的贡献相加，每层至多一项。若某一层的半段长度是 $h$，左半段的系数到右半段开始时已确定，故可在右段用 (3)，先减去这段读数给定右段开始资料的均值。

具体地，每段中心化贡献的 $64$ 阶范数至多
$$
                    C M(h/l)^{1/2+\eta}                              \tag{5}
$$
其中 $\eta>0$ 固定。若 $h\ge1$，用[中心化有符号和 (3)](clock.md#一份有符号的顺序和)，只需对该段方块内全部点的原图和估计。$128$ 阶范数由[任意权张量和](../../../large-charge/tensorhardy.md#结论)至多 $C M(h/l)^{1/2}$。二阶时厚度 $h$ 的整段内协方差行和至多 $C Y(h/R)^{3-2\rho}$。确实距离不超过 $h$ 的部分按三维求和，超过 $h$ 的一档半径 $d$ 只有 $O(h d^2)$ 个点，付 $C b^2(R/d)^{2\rho}$，按二进档求和用 $\rho>1$。故二阶比上面的式子还多 $(h/r)^{(3-2\rho)/2}$，插值得 (5)。当 $h<1$ 时在一张面内，每个系数至多 $h$，用 $h=1$ 的上界乘 $h$ 即可。固定 $M$ 同样控制整个 $W_{\rm end}$ 的后验中心化 $p$ 阶范数，任取固定 $p$，常数可依赖 $p$。

每一层右半段互不相交，平方积分相加后开根，(5) 中还剩 $(h/l)^\eta$。在所有层用三角不等式即得 (4)。在每个固定 $R$ 也可先截断层数再取极限，所有信号有界。

## 末端投影和漂移

取
$$
       U=\mathbb E[q_i\mid\text{截至本块末面的原图真实自旋过去}].
$$
对本块内只含一份 $q_i$ 的后验矩，只要其余因子仅用 $P$ 和已启用格点，就可把 $q_i$ 换成 $U$，因似然只用此真实过去。由[单点预测 (3)](../../../large-charge/tensorhardy.md#结论)，
$\|U\|_p\lesssim_p b\,t^{-\rho}$。对 $s\in B$ 写 $L_s$ 为 $P,q_i,W_s$ 的后验三阶累积量。按创新公式和 Itô 乘积，
$$
 \begin{aligned}
    dL_s={}&d\mathcal N_s+
             \sum_{j\in J_s\cap A} x_j \kappa_{ij}^P\,ds\\
       &-\sum_{j\in J_s}\lambda_j
         \big(\kappa_j^{P,U}c_j^{W_s}
             +\kappa_j^{P,W_s}c_j^U+\kappa_j^{U,W_s}c_j^P\big)\,ds ,
 \end{aligned}
$$
其中 $\mathcal N_s$ 是鞅。也可对后验对数矩母函数加三个独立参数，漂移项是新旧信号均值之差平方乘 $-\lambda_j/2$，取三次混合导数即得第二行。$W_s$ 的系数按时间绝对连续，只多第一行的普通微分。由 (3)、(4) 及 Cauchy，第二行积分绝对均值至多
$$
         C u^{19/20} b\,t^{-\rho} M\le C b t^{-1/10}M .
$$

在末端用[正密度 (2)](../plane.md#一枚新点的预测)，令 $Z_i\ge0$ 基于全部已启用位置的无序对。则
$$
    L_{\rm end}=\mathbb E_{\rm end}
                [Z_i(W_{\rm end}+W'_{\rm end}-2\widehat W_{\rm end})].
$$
$Z_i$ 的一次均值至多 $h_i\le C b$，二次范数至多 $C b t^{-\rho}$，后者由 $P,U$ 的四次范数。按 $99/100$ 的一次范数和 $1/100$ 的二次范数插值，再用 $W$ 条件中心化的 $200$ 阶范数，得 $\mathbb E|L_{\rm end}|\le C b t^{-\rho/100} M$。最后在第一行取 $x_j=\operatorname{sgn}(\kappa_{ij}^P)$，起始 $L$ 为零，即得 (2)。
