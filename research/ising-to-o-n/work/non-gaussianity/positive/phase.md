# 顺序报告中的随机终点与阶乘

**研究推导，待复核。** 将[只除去前三阶的递进](transport.md)改为[各面依次读取](march.md)的次序。对每个张量元单独给一份终点分布。上一级创新的平方积分正好由下一个张量的所有槽对称分摊，即使多枚标签在同一个报告时段也能保留阶乘的平方根。这里仍需一份最高阶输入。

## 每一份表自己的终点

采用[按面读取](march.md#依次观察和结论)的记号。总时间是 $M$，第 $i$ 枚信号 $Q_i$ 只在 $(e_i-1,e_i]$ 活跃，$e_i$ 为整数。允许一些被动位置始终速率为零，将它们的终点单独取为 $M+1$。当前活动组是 $J_s$，尚未读完的位置集是 $F_s=\{i:e_i\ge s\}$，各速率 $0\le\lambda_i\le1$。采用该页的后验协方差非负条件，以及[三阶校正](transport.md#只除去前三阶)的 $K_j,B_j,B_j(F)$ 和 (1)。

给 $0\le s\le M$ 置
$$
       w_i(s)=\mathbf1_{\{s\le e_i\}}\exp[-(s-e_i+1)_+],
             \qquad w_{\mathbf x}(s)=\prod_{a=1}^j w_{x_a}(s).
$$
对表 $\mathbf x=(x_1,\ldots,x_j)$，令 $\nu_{\mathbf x}$ 为 $[0,M]$ 上尾概率 $\nu_{\mathbf x}([s,M])=w_{\mathbf x}(s)$ 的确定分布。空表取 $\delta_M$。重复指标各计一份。对任一停时 $\tau\le M$，定义
$$
 \begin{aligned}
        D_j(F;\mathbf x)^2
          &=\int\sup_{s\le r\wedge\tau}
                            |B_j(s;F,\mathbf x)|^2\,d\nu_{\mathbf x}(r),\\
        A_j(F)&=\|D_j(F)\|_{\rm HS}.
 \end{aligned}
$$
仍省略 $F=1$ 时的 $F$。这里的积分不要求实际读数另作随机决定。

有以下两式，第二式的求和只在活动位置上。
$$
 \boxed{\begin{aligned}
       \sqrt{w_{\mathbf x}(s)}|B_j(s;F,\mathbf x)|
               &\le D_j(F;\mathbf x) \qquad (s\le\tau),\\
        \int_0^\tau\sum_{i\in J_s}\lambda_i
          \sum_{\mathbf x}w_{\mathbf x}(s)
                    |B_{j+1}(s;F,\mathbf x,i)|^2 ds
               &\le\frac{\mathrm e}{j+1}A_{j+1}(F)^2 .
 \end{aligned}}                                                     \tag{1}
$$
首式由终点大于等于 $s$ 的质量得到。次式用 $w_i\ge e^{-1}$ 于活动期，将 $w_{\mathbf x}$ 换成 $\mathrm e\,w_{\mathbf x,i}$。再按 $j+1$ 个槽对称化。对任一 $\mathbf y$ 长 $j+1$，有
$$
          w_{\mathbf y}(s)
             \sum_a\mathbf1_{\{y_a\in J_s\}}\,ds
                             \le d\nu_{\mathbf y}(s).
$$
事实上左边恰是终点分布的连续部分。代入即得 (1)。

### 对鞅和漂移的使用

将 $B_j$ 换为任一从零开始的表值鞅
$$
              Z(\mathbf x)=\int\sum_i H_i(s,\mathbf x)\,dW_i(s).
$$
按 $A_j$ 的同一规则取 $D$ 和总范数 $A(Z)$，则对固定 $p>2$，
$$
        \|A(Z)\|_p\le C_p
            \left\|\left(\int_0^\tau\sum_{\mathbf x,i}
                          w_{\mathbf x}(s)|H_i(s,\mathbf x)|^2ds
                      \right)^{1/2}\right\|_p .                     \tag{2}
$$
只需在 Hilbert 空间 $\bigoplus_{\mathbf x} L^2(\nu_{\mathbf x})$ 内考虑每个 $(\mathbf x,r)$ 到 $r$ 为止的鞅。[逐元极大不等式](march.md#三阶及以上)同样适用于非离散指标，其证明中对终点 $r$ 再积分即可。最后用 Hilbert 空间鞅平方函数估计，恰得到 (2)。

对于从零开始的漂移 $\int H(s,\mathbf x)\,ds$，逐项用 Minkowski 给出
$$
        D(\mathbf x)\le
            \int_0^\tau \sqrt{w_{\mathbf x}(s)}
                                   |H(s,\mathbf x)|\,ds.           \tag{3}
$$
这里对时间积分以后才取其余指标的平方和。

## 递进估计

取[同时报告](transport.md#统一估计)里的 $d_2,d_3,d_4,h,\kappa,\gamma,u,L$，尤其
$$
     d_2<d_3<d_4<2d_3,\quad
     0<\kappa<\min(1,h/100),\qquad
     0<\gamma<\kappa/100,\qquad
     u=n^{-\gamma},\qquad 6\le L\le n^\kappa .
$$
初始条件取[该页 (2)](transport.md#统一估计)，其中三阶要先逐项取绝对值再取矩阵范数。在任一外部停时 $\sigma\le M$，用
$$
       H_j(F)=
        \left(\int_0^\tau\sum_{i\in J_s}\lambda_i
          \sum_{\mathbf x}w_{\mathbf x}(s)
                  |B_{j+1}(s;F,\mathbf x,i)|^2ds\right)^{1/2}
$$
表示用到的最高阶，暂时 $\tau=\sigma$。假设
$$
                 H_L(1)\le n^{-d_4-h/8}\sqrt{L!}\,u^L .
                                                                    \tag{4}
$$
则给定合格初始资料后，除概率 $O_P(n^{-P})$ 以外，在满足 (4) 的轨迹上，取 $\tau=\sigma$ 时同时有
$$
 \boxed{\quad
       A_j\le n^{-d_4}\sqrt{j!}\,u^j\quad(4\le j\le L),\qquad
       \|K_j(s)|_{F_s}\|_{S_4}\le n^{-d_j}
                           \quad (j=2,3,\ s\le\sigma).
       \quad}                                                      \tag{5}
$$
这里 $S_4$ 仍用单槽对全部余槽的四阶 Schatten 范数。可把 (4) 截至下文的公共停止门槛。

### 低阶及公共停止

对初始的三阶要求与[按面读取](march.md#依次观察和结论)一致，即
$\|\,|K_3(0)|\,\|_{S_4}\le n^{-d_3}/4$，先逐元素取绝对值。采用该页 $M_2^a$，$a\in(0,1]$ 表单位时段的相位。除去在 $\sigma$ 结束以外，以下各量任一达到对应值即停。

* $H_L(1)$ 达到 (4) 右侧的两倍，或某个 $A_j$ 达到 (5) 的右侧。
* $\sup_s\|M_2^1(s)\|_{S_4}+(\int_0^1\sup_s\|M_2^a(s)\|_{S_4}^2\,da)^{1/2}$ 达到 $n^{-d_2}/2$。
* $\big\|\sup_{s\le\min e_{x_j}}|K_3(s;\mathbf x)-K_3(0;\mathbf x)|\big\|_{\ell^2(\mathbf x)}$ 达到 $n^{-d_3}/2$，上确界逐元取。

各项均先截到当前时刻，连续且适应。以下用 $\tau$ 表这个公共停时。与[相位估计](march.md#由相位积分控制漂移)相同，$C^a=K_2(0)+M_2^a(M)$ 非负，$(\int\|C^a\|_{S_4}^2 da)^{1/2}\le n^{-d_2}$。$|K_3|$ 直到各自最早终点以前由一张非负表 $T_3$ 逐项支配，$\|T_3\|_{S_4}\le n^{-d_3}$。同样在 $s\le\tau$ 当前的 $F_s$ 上，二、三阶均有 (5) 的界。

三阶创新中的四阶就是 $B_4$。按 (1) 和 $w_{\mathbf x}\ge e^{-3}$ 至三枚中最早的终点，
$$
       \int_0^\tau\sum_{i\in J_s}\lambda_i
         \sum_{\mathbf x\in F_s^3}|K_4(s;i,\mathbf x)|^2ds
                         \le C A_4^2 .
$$

故逐项极大以后的平方和开根在 $p$ 阶矩范数中由 $C_p n^{-d_4}$ 支付。三阶漂移由相位估计中 $C^a$ 与 $T_3$ 作收缩，另付 $C n^{-d_2-d_3}$。二阶创新的两项由[积分后的矩阵鞅估计](march.md#积分后才取平方和)给 $C_p n^{-d_3}$。因而低阶任一门槛被触及的概率可比任意预定的负幂小。

### 一般阶

记 $c_b=n^{-d_{b+1}}$，$1\le b\le3$。在低阶表的支配中，$K_4$ 的逐项绝对值在所需时间内至多为 $e^2D_4$，这是 (1) 和四枚槽上权重各至少 $e^{-1}$ 的结果。因此它也有非负支配表 $T_4$，$\|T_4\|_{\rm HS}\le c_3$，由 $e^2\sqrt{4!}u^4\le1$。对固定 $p>2$ 写 $N_j=\|A_j(F)\|_p$，负下标置零。由[三阶校正的微分 (1)](transport.md#只除去前三阶)有
$$
 \begin{aligned}
      N_j\le{}&\|B_j(0;F)\|_{\rm HS}
                + C_p\|H_j(F)\|_p+C_p j^3 c_3 N_{j-3}\\
              &+C\sum_{b=1}^3 j^b c_b N_{j+1-b}
                     +C\sum_{b=2}^3 j^{2b} c_b^2 N_{j-2b}.
 \end{aligned}                                                      \tag{6}
$$
取初始条件矩。$F=1$ 时用于 $j\ge4$，一般的 $F$ 时用于全部 $j\ge0$。$j=0$ 时 $A_0(F)=\sup_{s\le\tau}|E_s F|$。

为证 (6)，创新中 $\partial_iG_F$ 给 (2) 的 $H_j(F)$。另一项每次选择三枚的平方函数至多为 $A_{j-3}(F)H_3(1)$，因为余槽上可用 (1) 的逐项支配。再用 $H_3(1)\le C A_4$。

在漂移 $U_b\cdot_\lambda\nabla G_F$ 的每个选择上用 (3)，把权的平方根在两张表之间分配。对含被收缩的活动槽 $i$ 的 $B_{j+1-b}(F)$，多乘 $w_i^{-1/2}\le\sqrt{\mathrm e}$ 后可用 $D_{j+1-b}(F)$。另一张表取前述 $C^a,T_3,T_4$。相位相同的各个时刻上，每个 $i$ 只出现一次，故把它们相加后，逐项至多为两张非负表对 $i$ 的完整收缩。取 Hilbert–Schmidt 范数并对相位积分，得 $C c_b A_{j+1-b}(F)$。在 $U_b\cdot_\lambda U_b$ 上同理，这次先用两个低阶表的四阶 Schatten 收缩，再乘不含活动槽的 $D_{j-2b}(F)$。于是漂移的两项均得到所写的界。

### 逐次吸收

在 $F=1$ 时取 $a_j=n^{-d_4}\sqrt{j!}u^j$，$4\le j\le L$。令 $B=\max(1,\max N_j/a_j)$，最大值限于这些阶。由 (1)，$j<L$ 时 (6) 中的 $\|H_j(1)\|_p/a_j$ 至多为 $\sqrt{\mathrm e}\,u B$。$j=L$ 时不超过 $2n^{-h/8}$。对应初值不超过 $n^{-h/8}$。凡下标仍在 $[4,L]$ 的其它项，除以 $a_j$ 后总共至多为
$$
                   C_p L^6 u^{-6}n^{-h} B .
$$

尚余 $N_0=1$ 的项只可能来自 $j=2b$，对应至多为 $C u^{-6} n^{d_4-2d_3}$。因 $N_1=N_2=N_3=0$，其余均已计入。因此 $B=1$，并且
$$
                       \max_{4\le j\le L} N_j/a_j\le C_p n^{-\gamma}.
$$
按全部次数用足够高的固定矩和并界，就得 (5)。

## 带标记的递进

现将[同时报告的初始正交性](transport.md#初始正交性足够的范围)用于顺序观察。令 $m\asymp n^\beta$ 为偶数，$0<\beta<\gamma/100$，$L\asymp n^\kappa$。取至多 $(C n^2)^m$ 个读数
$$
           F=\prod_{a=1}^m T_a,\qquad T_a=\ell_a\cdot Q,\qquad
                             \|\ell_a\|_2\le n^C ,
$$
每个 $\ell_a$ 只用被动位置。这里 $T_a$ 是读数，与前面用作支配表的 $T_3,T_4$ 分开。假定[同时报告的初始条件 (2)](transport.md#统一估计)及本页的三阶绝对值条件成立，并有
$$
 \begin{aligned}
       &\|B_j(0;F)\|_{\rm HS}\le n^{-m}
                                    && (0\le j<m/2),\\
       &E_0 \max_a |T_a|^{2m}\le n^{\gamma m/20}.
 \end{aligned}                                                      \tag{7}
$$
第二式的最大值遍及全部候选读数的所有因子。则除给定初始资料以后的概率 $O_P(n^{-P})$ 以外，在满足 (4) 的轨迹上同时有
$$
      \boxed{\qquad
            \sup_{s\le\sigma}|E_s F|\le n^{-\gamma m/12}
                         \qquad\text{对全部读数}.
             \qquad}                                               \tag{8}
$$

在前述停时上另加 $E_s\max_a |T_a|^{2m}$ 首次达到 $n^{\gamma m/10}$ 的停止。它发生的概率至多 $n^{-\gamma m/20}$。以下用 $j$ 个自由槽时只在原报告位置取值。此限制对 (6) 仍适用，因为创新及收缩只使用活动位置。取 $l=\lfloor L/3\rfloor$、$r_0=n^{-\gamma/2}$、$b_j=\sqrt{j!}\,r_0^j n^{-\gamma m/10}$，$0\le j\le l$。初始的 $j<m/2$ 各项由 (7) 给
$\|B_j(0;F)\|_{\rm HS}/b_j=o(1)$。对 $m/2\le j\le l$，直接用[初始的二阶矩 (8)](transport.md#对有标记的读数)，得
$$
        \frac{\|B_j(0;F)\|_{\rm HS}}{b_j}
                \le n^{\gamma m/8}(C u/r_0)^j=o(1).
$$

在最高一级要控制的是整个活动期的平方和。令 $w=\sum_a y_a\ell_a$，$z$ 只用报告位置。使用恒等式
$$
       G_F(z)=
        \left.\partial_{y_1}\cdots\partial_{y_m}
            \Big(G_1(z+w)\exp[T(z+w)-T(z)]\Big)\right|_{y=0}.
$$
再对 $z$ 求 $l+1$ 次导，出现一份 $B_r$ 和若干大小不超过三的块，每个这样的块至少含一个标记。故
$$
              l+1-2m\le r\le l+1+m\le L .
$$
在 $H_l(F)$ 的每项中，有一枚报告槽是当前活动的 $i$，其余报告槽带权 $w_x(s)$，被动槽的权恒为一。对 $B_r$ 先以 (1) 首式换成 $D_r$，若含这枚 $i$，多付 $\sqrt{\mathrm e}$ 即可。对标记用各自系数向量的逐项绝对值收缩。

不含 $i$ 的小块均可在每个时刻给出一致界。一次项是被动读数的预测，由新增的停时控制。二、三次项先从一枚标记开始收缩，余槽在 $F_s$ 上，故用单槽对其余槽的算子范数和标记系数二阶范数即可。若 $i$ 在 $B_r$ 内，对 $i$ 求和及时间积分只须用这枚位置至多活动单位时长。若 $i$ 在小块内，三阶用逐项支配表，二阶用 $C^a$ 的相位积分，见[最高一级的活动槽](predict.md#最上面的一次创新)。这一次仍只须一个活动槽。其余自由槽在不同因子内分别取平方和开根。

除去 $A_r$，每项因此至多付 $n^{C'm}$。分拆只须枚举至多 $2m$ 枚与标记同块的报告标签，以及这些标签和 $m$ 枚标记的分组，故至多 $(C L)^{C m}$ 个。由 (5)，
$$
        H_l(F)\le n^{C''m}
             \max_{l+1-2m\le r\le l+1+m}
                            \sqrt{r!}\,u^r=o(b_l).
$$
确实阶乘比最多付 $(C L)^{m+1}$，而 $(u/r_0)^l=n^{-\gamma l/2}$，$l/m$ 趋于无穷。

将 (6) 除以 $b_j$，按 $j=0,\ldots,l$ 取 $\max(1,\max N_j/b_j)$。非末级的创新以 (1) 只付 $C_p r_0$ 倍，漂移与较低的噪声至多付 $C_p L^6 r_0^{-6}n^{-h}$ 倍。故最大值为一。特别 $N_0\le n^{-\gamma m/10}$，按预定读数总数作 Markov，先取 $p$ 充分大，便得 (8)。
