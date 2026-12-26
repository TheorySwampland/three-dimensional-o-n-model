# 一条层边上逐点的奇异值与各色临界宽度

**研究推导，待复核。** 继续[单边角度积分](edge.md)的设定。三维最近邻单位球面，固定有限 $N\ge3$，在偶周期磁化率端点先取周期热力学极限，沿 W、可积二荷纪录和共同磁根、磁谱子列。$A,L_{ij}$ 如[层与空间](layer.md#层和空间)，特别 $L_{ij}$ 逐项非负，双向保持 $v$。取一条固定正权层边 $e=ij$。以下结论不要求任何方向在逐点的颜色变换下保持不变。

## 全部奇异值

在层边 $kl$ 的空间位置 $x,y$ 取实矩阵 $O_{kl}(x,y)$，令
$$
     W(O)=\sum_{k<l}\sum_{xy} A_{kl}(L_{kl})_{xy}
                            Y_k(x)^{\mathsf T}O_{kl}(x,y)Y_l(y).
$$
取任意 $0\le d_1\le\cdots\le d_N\le1$，可随图变化。存在固定 $c_*>0$ 使如下估计成立。假设所有矩阵算子范数至多 $\lambda=1+c_*\tau$，且在边 $e$ 上按降序排的奇异值满足
$$
          \sigma_a(O_{ij}(x,y))\le\lambda(1-d_a)
                             \qquad(1\le a\le N).
$$
则
$$
    \boxed{\qquad
         \mathbb E e^{W(O)}\lesssim
                        \prod_{a=1}^N(\tau+d_a)^{-1/2}.
       \qquad}                                                      \tag{1}
$$
常数不依赖各处矩阵、$d_a$ 及空间收缩的选择。对只有边 $e$ 改为 $\operatorname{diag}(1-d_a)$、其它层边恒等的情形，下面还给 $d_N\to0$ 时所有过渡尺度的精确极限。

先将内部边和层边一起作球面配对展开。每个闭圈经过 $e$ 共 $p\ge1$ 次时，剔除已知标量因子后，用 Schatten Hölder，$e$ 的每次出现取 $p$ 范数，其余取算子范数。故绝对迹至多为
$$
             \lambda^{\#\{\text{经过层边的次数}\}}
                         \sum_{a=1}^N(1-d_a)^p .
$$
$p=0$ 时最后的和换成 $N$。这个上界恰是只在 $e$ 作上述对角衰减、全体层边乘 $\lambda$ 后的闭圈权。按层内外的所有配对合计即可，先在任意充分大的偶周期图上作有限图的绝对收敛展开。故只需对这个对角情形作上界。以下写
$$
        T=\tfrac{A_{ij}}2
           (Y_i^{\mathsf T}L_{ij}Y_j+Y_j^{\mathsf T}L_{ji}Y_i),
         \qquad w=\operatorname{tr} T,\qquad W=W(I).
$$

## 不同对角元用不同宽度

在[正交基的对角估计 (2)](edge.md#随机正交基的对角元)中，令 $b_2,\ldots,b_N$ 是任意非负数，独立于 Haar 正交阵 $U$。对非零 $T$ 有
$$
       \Pr_U\{|(U^{\mathsf T}TU)_{aa}|\le b_a\quad(2\le a\le N)\}
                  \lesssim_N\prod_{a=2}^N
                         \min(1,\sqrt{b_a/\|T\|_{\rm op}}).
                                                                    \tag{2}
$$
事实上取 $\|T\|=1$，把最小的 $b_a$ 放在最后。它大于固定小常数时可直接用一作界。归纳如所引证明，$N=2$ 是原单元估计。若剩余压缩范数 $r$ 有固定正底，对最后一元付 $C_N\sqrt{b_N}$，再条件归纳。若 $r\in(u/2,u]$ 是小的二进档，按该文 (3) 先付 $C_N b_N u^{N-2}$。条件归纳只付
$$
               C_N u^{-(N-2)/2}
                    \prod_{a=2}^{N-1}\min(1,\sqrt{b_a}).
$$
合计即可。$r=0$ 在这些限制下为零测集，同样由该文 (3) 得到。

## 总量和小能量

对 $0\le d\le1$，有
$$
          \mathbb E e^{\lambda(W-dw)}
                         \lesssim(\tau+d)^{-N/2}.
                                                                    \tag{3}
$$
$d=O(\tau)$ 时用配对单调性及全耦合处[末端指数矩 (9)](turn.md#一个有小超额的水平)，选 $c_*$ 充分小。$d\gg\tau$ 时沿用[减弱一条层边 (4)](edge.md#只动一条边的全部颜色)，再乘 $\lambda$ 只把主特征值改为原来的 $1+c_*\tau$ 倍，离一的差仍与 $d$ 同阶。$d$ 有固定正下界时按单调性只看一个固定小的正值。

记 $t=\tau+d_1$，$V_*=\lambda(W-d_1 w)$。在 $\|T\|\le h$ 的事件上把 $d_1$ 增至 $\min(1,d_1+1/(1+h))$，指数差绝对值有界。按 (3)，
$$
       \mathbb E[e^{V_*}\mathbf1_{\{\|T\|\le h\}}]
                      \lesssim \min\{(1+h)^{N/2},t^{-N/2}\}.
                                                                    \tag{4}
$$
相同不等式对 $1\le\lambda\le1+c_*\tau$ 均成立。

## 由符号还原

置 $b_a=d_a-d_1$，$b_1=0$。在对角图上，删去 $e$ 的第 $a$ 轴后，其余符号键仍非负。于是[删边非负概率 (6)](edge.md#单边各轴的符号)给
$$
  \mathbb E e^{V_*-\lambda\sum_a b_a T_{aa}}
       \lesssim_N
             \mathbb E\left[e^{V_*-\lambda\sum_a b_a |T_{aa}|}\right].
$$
确实在 $a\ge2$ 对角元全非负的事件内求值，两份权恰相同。$V_*$ 保持共同旋转，故在 $\|T\|\in[h,2h)$ 的二进档，用 (2) 积分。具体地，对 $b_a>0$，用独立均值一指数变量 $E_a$ 把权 $e^{-\lambda b_a |T_{aa}|}$ 写成 $|T_{aa}|\le E_a/(\lambda b_a)$ 的概率。得到该档贡献上界
$$
          C\min(h^{N/2},t^{-N/2})
                           \prod_{a=2}^N(1+b_a h)^{-1/2}
                                  \qquad(h\ge1).
$$
当 $1\le h\le 1/t$，此式至多
$$
           C\sqrt{ht}\,\prod_{a=1}^N(t+b_a)^{-1/2}
$$
因为第一项没有额外衰减。更大档无需再求和，在 $\|T\|\ge1/t$ 上直接用 (2) 中的统一下界 $\|T\|\ge1/t$ 和 (3) 即付 $C\prod (t+b_a)^{-1/2}$。
在 $\|T\|<1$ 上用 (4)，合计即为 (1)。

## 对角图的过渡系数

对逐点共同的对角图取 $\lambda=1$。设 $d_N\to0$，各 $\tau/(\tau+d_a)\to p_a\in[0,1]$，记 $D=\operatorname{diag}(\sqrt{p_a})$。有
$$
  \boxed{\begin{aligned}
   &\lim \left(\prod_{a=1}^N\sqrt{\tau+d_a}\right)
            \mathbb E e^{W-\sum_a d_a T_{aa}}\\
   &\quad=
       \frac{D_0(1)D_1(1)}{(2\pi)^{N/2}}
          \int_{\mathbb R^N}
          \exp\!\left(-A_{ij}a_i a_j\sum_a(1-p_a)u_a^2\right)
                                \prod_k\mathcal L(a_k D u)\,du .
   \end{aligned}}                                                   \tag{5}
$$
这里 $D_0,D_1$ 用[全色层图](layer.md#层和空间)的记号，其中 $a_i,a_j$ 属于层主列，求和下标 $a$ 表颜色。若有多个 $p_a=0$，这些坐标只用边 $e$ 引起的高斯衰减，不损失常数。

先看共同衰减 $d_a=d_1$ 的权 $e^{V_*}$。在 $t^{N/2}e^{V_*}$ 的有限测度下，下式各项都紧，
$$
        J=\sum_{k<l} A_{kl}\|(P Y_k)^{\mathsf T} L_{kl}P Y_l\|_{\rm F}
             +\sum_k |M_k-a_k\bar M|^2+t|\bar M|^2,
       \qquad \bar M=\sum_k a_k M_k .
                                                                    \tag{6}
$$
当 $d_1=O(\tau)$，全耦合权下有此结论，见[单边余重叠](edge.md#在单轴主模律下取极限)。再乘 $e^{-d_1w}$，相对全耦合律的二次矩由 (3) 取 $2d_1$ 有界。若 $d_1/\tau\to\infty$，按 (3) 的证明令 $q$ 为衰减后的层权主特征值，$\widetilde a$ 为对应正主列，$\|\widetilde a-a\|=O(d_1)$。以 $(1-q)^{N/2}$ 为单位，配分趋于 $D_0(1)D_1(1)$，用[内部区间式 (5)](fixed.md#内部区间的导数)在 $u=0$ 的值。把 $q|\sum_k\widetilde a_k M_k|^2/2$ 线性化后，各层分别独立加实场 $\widetilde a_k y$，其中 $y$ 的参考高斯协方差为 $q I/(1-q)$，各层另乘 $l_R(\widetilde a_k y)$。此时 $\eta y\to0$ 依概率，根因子趋一，各层的中心磁读数及余重叠有[高斯极限](layer.md#只给主模耦合)。补上其它二次项的指数有一致可积性，其极限高斯积分恰为刚才得到的配分极限。因 $d_1 |y|$ 依概率趋零，将 $\widetilde a$ 换回 $a$ 后仍得 (6) 的紧性。

令 $t_a=\tau+d_a$。现在换成 $\prod_a\sqrt{t_a}\,e^{W-\sum_a d_aT_{aa}}$ 的有限测度。首先 $\sum_a d_a |T_{aa}|$ 紧，事实上有一致小指数矩。把绝对值按符号分开，系数 $d_a$ 改为 $(1\pm1/2)d_a$，重新排序后仍可用 (1)。因此可限于 $\sum_a d_a |T_{aa}|\le K$，$K$ 固定任大。

在此限制下，先排除 $t\|T\|<\epsilon$。权至多 $e^K e^{V_*}$，并且 $b_a |T_{aa}|\le K$。按 (2)、(4) 和前节的小档估计，排除的质量至多 $C_K\sqrt\epsilon+o(1)$。在剩余档，(2) 对 $b_a|T_{aa}|\le K$ 给出的上界为
$$
                C_{K,\epsilon}\prod_{a=2}^N(t/t_a)^{1/2}.
$$
因为 $J$ 对共同旋转不变，保留 $J$ 的事件再平均就把 $\prod_a\sqrt{t_a}$ 换成常数倍 $t^{N/2}$。由 (6) 得到当前测度下 $J$ 紧。又
$$
         T_{aa}=A_{ij}a_i a_j \bar M_a^2+
                       O( \sqrt J\,|\bar M_a|+J),
$$
故 $\sum_a t_a\bar M_a^2$ 也紧。

在原权中只线性化未衰减主项 $|\bar M|^2/2$，令 $y_a=u_a/\sqrt{t_a}$，其余权仍保留。将 $W_0=W-|\bar M|^2/2$，则 (5) 左侧未取极限时等于
$$
       (2\pi)^{-N/2}\int
          \prod_k l_R(a_k y)\,
                   \mathbb E_{a y}
                e^{W_0-\sum_a d_a T_{aa}}\ du .
$$
这里 $\mathbb E_{a y}$ 用逐层独立实场。反过来给定自旋，$y$ 的条件律是以 $\bar M$ 为中心的单位高斯，故 $u$ 在此积分下紧。$|W_0|\lesssim J$，指数的绝对值在所用加权测度下也紧。因此只需在 $u$ 的紧集上、对有界连续截断的指数作极限。

固定 $u$ 时 $\eta y\to D u$。$W_0$ 在独立实场中有与 $u$ 无关的中心高斯二次型极限，由[层主模计算](layer.md#只给主模耦合)可知。$\bar M-y$ 紧，$J$ 紧，故 $\sum_a d_a T_{aa}$ 趋于 $A_{ij}a_i a_j\sum_a(1-p_a)u_a^2$。用上一段的截断撤除及高斯积分即得 (5)。
