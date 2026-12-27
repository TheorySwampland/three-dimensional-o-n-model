# 固定批互离位置附近可全部停报

**研究推导，待复核。** 将[高谱门槛](threshold.md#三个门槛)改成一批互离位置之间的响应。每张表都可以删去这些位置附近的全部报告，使被检验的点在真正的原图小盒内。用协方差的乘积对指定时刻的真实历史取一次均值，不需要在历史之间取最坏情况。

## 结论

三维最近邻零场单位球面，$N=3,4$，先在 $\beta_*$ 取偶周期热力学极限，$1<\rho<3/2$ 的二荷纪录。用[振幅创新](innovation.md#试验和结论)的 $I$、初值和记号，
$$
          Q_i=q_i/\sqrt{Y_*},\qquad
          Y_*=n b_R^2,\quad n\asymp R^3,\qquad
          Y_s=sQ+W_s .
$$
这里 $C_s$ 是给出 $Y_s$ 后 $Q$ 的协方差。令 $d\ge1$，$p\ge4$ 为固定整数。对 $p$ 元位置表 $\mathbf i$，要求任意两枚位置的最大模距离大于 $4d$。令 $B_{\mathbf i}$ 为各位置半径 $d$ 的格盒并，取
$$
          C_s^{\mathbf i}
                  =\operatorname{Cov}(Q\mid Y_{s,I\setminus B_{\mathbf i}}),
       \qquad
          T_p(s,d)=\sum_{\mathbf i\ \mathrm{互离}}
                 \mathbb E\prod_{j=1}^p(C_s^{\mathbf i})_{i_j i_{j+1}},
              \qquad i_{p+1}=i_1 .
$$
**同一张表**中的全部协方差在同一个删去报告的后验上读。假设
$$
     \frac{d^3}{Y_*}\le C,\qquad
        \left(\frac{d^3}{Y_*}\right)^{p-2} b_R^{-2}\le C .         \tag{1}
$$
任取 $0<\eta<(3-2\rho)/3$，令 $d=\lfloor R^\eta\rfloor$，都能用充分大的固定 $p$ 满足 (1)。对 $2C_0\delta\le a\le a_0$、$a>0$，$\delta$ 为[磁亏损参数](innovation.md#试验和结论)，有
$$
       \boxed{\qquad
           a^{p-1}\int_0^a T_p(s,d)\,ds\ge c_p\log(1/a) .
              \qquad}                                               \tag{2}
$$
因此只要有一份满足 (1) 的 $p,d$，使上述积分在某个固定正剂量处一致有界，就能推出严格亏损。若 $1<\rho<9/8$，可以取 $p=6$ 和任意 $0<\eta<(12-10\rho)/12$。

## 删除的代价

在同一个时刻，按需要把指定集 $B$ 上的报告放在最后读。设先给定 $B$ 以外的资料，之后只对 $B$ 报告额外时间 $s$。给定这份已知资料，记 $C_{ij}$ 为初始协方差，$C'_{ij}$ 是再给 $B$ 报告后的协方差。对任意 $p$ 份点对，有
$$
  \mathbb E\left[\prod_{\ell=1}^p C'_{i_\ell j_\ell}
                      \ \middle|\ Y_{s,I\setminus B}\right]
       \le \exp\left(\frac{C p^2 s |B|}{Y_*}\right)
                          \prod_{\ell=1}^p C_{i_\ell j_\ell} .
                                                                    \tag{3}
$$
确实在整个补报过程中均有 FKG 格条件，只乘了逐位置正因子。此时记 $K_{ijk}$ 为 $Q$ 的后验三阶累积量。由[双副本的符号](../cascade/switch.md#一份时钟)，
$$
                        |K_{ijk}|\le 2Y_*^{-1/2} C_{ij}.
$$
具体地，取两份后验样本，给出每个坐标的无序对。若由一个二值表决定每对中谁取较大值，则这份二值表的密度是原密度与全反号密度的乘积，各因子均有格条件。全反号对称和正关联使两差 $(Q_i-Q'_i)(Q_j-Q'_j)$ 在给定无序对后均值非负。其无条件均值是协方差的两倍。再乘两份 $Q_k$ 的中心化和，就得到三阶累积量的两倍，取绝对值即得。连续振幅可直接对有密度的有限图作证，再在固定表上取极限。

给 $B$ 报告时，$C_{ij}$ 的漂移为 $-\sum_{k\in B} C_{ik}C_{kj}$，创新系数为 $K_{ijk}$。对 $p$ 个协方差的乘积用 Itô 公式，单项漂移均非正，每对交叉项用上界，Gronwall 即得 (3)。不需除以可能为零的协方差。令 $B=B_{\mathbf i}$，(1) 使 (3) 的因子一致有界。也可按每张表另删去总数不超过固定倍数 $Y_*$ 的预定位置。

## 不必让同一标签多次出现

固定任一份完整后验，写 $C=C_s$。它半正定且逐项非负，$C_{ii}\le 1/Y_*$。在 $\operatorname{tr} C^p$ 中取相隔 $l$ 步的一对标签，$1\le l<p$。限制这对标签的位置 $i,j$ 相距至多 $4d$，则总量为
$$
       \sum_{|i-j|_\infty\le4d}(C^l)_{ij}(C^{p-l})_{ij}
                  \le \frac{C'd^3}{Y_*}\operatorname{tr} C^{p-1} .
                                                                    \tag{4}
$$
事实上用两份矩阵的半正定 Cauchy 后，在每个位置只需
$$
          (C^l)_{ii}(C^{p-l})_{ii}
                        \le C_{ii}(C^{p-1})_{ii},
$$
由对角谱矩的对数凸性成立。两位置再用算术几何平均即可。按至多 $p^2$ 对求和，用标量
$$
      C'_p h\,x^{p-1}\le\tfrac12 x^p+C''_p h^{p-2}x^2,
                 \qquad h=d^3/Y_*,\quad x\ge0 ,
$$
逐本征值吸收，结合 (3)，得
$$
       \mathbb E\operatorname{tr} C_s^p
             \le C_p T_p(s,d)+ C'_p h^{p-2}
                                     \mathbb E\operatorname{tr} C_s^2 .
$$
最后一项在时间上可直接积分，因协方差漂移给
$\int_0^a\mathbb E\operatorname{tr} C_s^2\,ds
     \le\operatorname{tr}\operatorname{Cov} Q\le C b_R^{-2}$。
这就是 (1) 所付的全部近点费用。

## 应用高谱

对 $x\ge0$ 有 $(x-1/a)_+^2\le a^{p-2}x^p$。由[高谱 (2)](threshold.md#三个门槛)，
$$
          c\log(1/a)
                \le a^{p-1}\int_0^a\mathbb E\operatorname{tr} C_s^p\,ds
                \le C_p a^{p-1}\left(1+\int_0^a T_p(s,d)\,ds\right).
$$
把 $a_0$ 再缩小即得 (2)。在这些互离小盒之间还须上控真实的剩余协方差。只用高谱上升前的初始核不能直接替换它。
