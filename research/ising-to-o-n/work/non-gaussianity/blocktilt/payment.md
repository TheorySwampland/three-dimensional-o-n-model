# 以正半定的两访累计值绕过不合格内层

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度周期热力学极限 $\pi$，设 W。沿用[三色稳定检验](testcharge.md#结论)的 $g_R,b_R,k_R$、普通概率窗 $f$ 及宽二荷纪录。对内层不假设统一的三荷、二荷相对大小。

## 结论

设沿某个 $r\to\infty$ 的序列和某对实数 $\kappa,\beta$ 有
$$
      k_r\gtrsim r^{-\kappa},\qquad b_r\gtrsim r^{-\beta},
                     \qquad \kappa+3(\beta-1)<4.                  \tag{1}
$$
$\beta$ 只表示幂次。则有某个 $3/2<\rho<2$ 和一批**正对数上密度**的二进宽纪录 $R$，满足
$$
  \boxed{\qquad
     k_d\lesssim (R/d)^{4-\delta} k_R\quad(1\le d\le R),\qquad
        \pi[z_0^3\bar z_f^3]\asymp\sqrt{k_R}\,g_R^{3/2}
                 \qquad}                                          \tag{2}
$$
其中 $\delta>0$，第二式对任意固定的壳界、高度界一致。正对数上密度指下标集合在 $\mathbb N$ 具有正上密度。特别只需
$$
                 \liminf_{r\to\infty}\frac{-\log k_r}{\log r}
                                   <\frac72 .                      \tag{3}
$$
确实由[同号次数对数凹](../slow/quartic.md#在剩余背景上移动次数)有 $k_r\lesssim b_r^3$，取 $\beta=\kappa/3$ 即可。该结论不要求 $R g_R$ 有正底或磁极限是单个质量。

## 计入坏段的纪录

选 $\rho<2$ 充分接近二，$\nu>3$ 充分接近三，$\delta,\epsilon>0$ 充分小，使
$$
            4-\delta-\kappa
                       >\nu\frac{\beta-1+\epsilon}{\rho-1+\epsilon}.
                                                                    \tag{4}
$$
$b_r\lesssim g_r\lesssim r^{-1}$ 给 $\beta\ge1$。取充分大的固定二幂整数 $L$，令 $r_j=L^j$。将 (1) 的 $r$ 向下取到 $r_J$，两轴值不增，故假设仍成立，隐含常数可依赖 $L$。

写 $a_j=\rho j+\log_L b_{r_j}$，称达到其历史最大值的下标为好，其余为坏，记 $E_j$ 为 $(0,j]$ 中坏下标个数。好下标上 $r_j$ 都是同一常数下的宽纪录，取整到相邻 $L$ 进格只多付 $L^\rho$。充分大的好下标满足
$$
                    b_{r_j}/b_{r_{j-1}}\le L^{-1+\epsilon}.
$$
这是[紧倍率二荷比](../frame/rigid.md#分离词)及[单点滑动上界 (6)](../../continuity/prediction.md#逐点的尺度比较)。具体地，在好下标取极限时，左边是 $(1+o_j(1))g_{r_j}/g_{r_{j-1}}$，而普通轴值之比至多 $C/L$，$C$ 与 $L$ 无关。取大 $L$ 后再送下标。未对坏下标使用同样的结论。

因此 $a_j$ 的历史最大值只在好下标增加，且每步增量至多 $\rho-1+\epsilon$，略过固定初段。在 (1) 的 $J$ 上最大值至少为 $(\rho-\beta)J-O(1)$，故
$$
                     E_J\le
            \frac{\beta-1+\epsilon}{\rho-1+\epsilon}J+O(1).         \tag{5}
$$
令
$$
                  D_j=(4-\delta)j+\log_L k_{r_j}-\nu E_j .
$$
在同一序列上 $D_J\gtrsim J$，由 (4)、(5) 即得。在坏下标，由相同的滑动上界用于单点三荷，$k_{r_j}/k_{r_{j-1}}\le C/L$，从而 $D_j-D_{j-1}\le 3-\delta-\nu+\log_L C<0$。所以 $D$ 严格刷新纪录的点都是好点，每步增量至多四。它们在 $L$ 进、因而也在二进下标中有正上密度。以下只在这一批 $J$ 上取 $R=r_J$，由定义有
$$
                  \frac{k_{r_j}}{k_R}
                     \le L^{(4-\delta)(J-j)-\nu(E_J-E_j)}
                             \qquad(0\le j\le J).                  \tag{6}
$$
舍去第二项并用轴向单调即得 (2) 的第一式。也可只用坏下标的定义和 $D$ 的纪录选取，(1) 用于保证这批点的数量。

## 坏段直接放大累计和

用[两盒读数](testcharge.md#一条桥上的两个非负读数)的任一盒，令 $I$ 为其格点集。记 $w$ 为同页选的普通远端，$T$ 为 $w\to w$ 单桥的时间。令
$$
  A_{xy}=\int T_xT_y V_{1-T}(x,y)\,d\mu_{ww},\qquad
  F_j=\frac1{R^6 k_R}
          \sum_{\substack{x,y\in I\\|x-y|_\infty\le r_j}} A_{xy}.
$$
每张有限图上 $A$ 逐项非负且正半定，因为时间是非负对角乘子，$V$ 是余图的实磁协方差。求和项有热力学极限，可直接由[两时序的切口](diamond.md#逐级相乘)读出。

在每个坏下标有
$$
                    F_j\le (2L+3)^3 F_{j-1}\le L^\nu F_{j-1}.       \tag{7}
$$
事实上以边长 $r_{j-1}$ 的格盒分割，每格只须计至多 $(2L+3)^3$ 个伙伴。把 $A$ 写成向量的 Gram 矩阵，放开两格间的距离限制后，交叉和至多是两格向量和的范数平方的平均。对称计数，每格内的所有点对都已由 $F_{j-1}$ 支付。仍用 $\nu>3$ 先取大 $L$。

在好下标 $j$，只要 $r_j\le cR$，用[两访的一次幂 (1)](diamond.md#结论)及 $O(R^3 r_j^3)$ 个点对，有
$$
               F_j-F_{j-1}
                       \lesssim (r_j/R)^4 k_{r_{\max(0,j-a)}}/k_R . \tag{8}
$$
此处 $a$ 是固定整数，$c>0$ 充分小。该档中全部距离都在 $[r_j/L,r_j]$，可在所引页取 $d=r_j$，比较常数以及所需的内缩档数 $a$ 均可依赖 $L$。$j=0$ 以 $F_{-1}=0$ 读，取有界尺度版，含对角。

将 (8) 的每一份增加额用 (7) 传到 $m$，再用 (6)。令 $s=\max(0,j-a)$，则
$$
 \begin{aligned}
       F_m
          &\lesssim\sum_{\substack{0\le j\le m\\j\text{ 好}}}
                L^{\nu(E_m-E_j)}L^{-4(J-j)}
                   L^{(4-\delta)(J-s)-\nu(E_J-E_s)}\\
          &\lesssim_{L,a}\sum_{j\le m}L^{-\delta(J-j)}
                           \lesssim_{L,a} (r_m/R)^\delta .
 \end{aligned}
$$
所以 (7) 经过多少段都不会留下未付的系数。只在用到 (8) 的档要求二荷向内比较。

对边长 $\eta$ 的宏观分格，取覆盖单格直径的最小 $r_m$，则 $r_m/R\lesssim L\eta$。在[短距判据](testcharge.md#短距判据)的簇上 Cauchy 后，只需同一子格内 $A_{xy}$ 的累计和，所以上式恰给所需的 $O(\eta^\delta)$，不要求每个格点对都满足该页 (9)。照该页 (8) 后的截断，排除其 (2) 的零投影假设，得到本文 (2)。
