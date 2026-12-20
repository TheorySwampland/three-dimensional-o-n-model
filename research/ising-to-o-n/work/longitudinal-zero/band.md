# 有限宽层上的同步角输运

把[单点接口](serial.md)扩大到有任意多个独立角的分离层。以下结果对每个给定宽度在柱长、各处耦合的下界以及入口场强上一致，给出逐点的转速界。主要工具是[首击与单点条件角](passage.md)。

## 结论

设有限无场铁磁圆周图有一个入口 $o$ 和一串两两不交的接口 $B_1,\ldots,B_m$。删去 $B_j$ 后，$o$ 及全部早于它的接口与全部晚于它的接口分离，即不存在从前者到后者的路。任意两相邻接口之间及首尾外侧可有其它未读的点。假设
$$
        |B_j|\le d,\qquad
        \sum_z b_{iz}\le D\quad(i\in B_j),
                 \qquad d\ge1,\quad D<\infty .
$$
入口与所有非接口点的度数不作限制。固定 $\theta_o=0$，记接口角的律为 $\mu$，
$$
  B=\bigcup_{j=1}^m B_j,\qquad
  m_i=\mu\cos\theta_i=G_{oi} .
$$
这里 $G$ 是原全图无场点积二点函数。对任意 $0<\delta\le1$，可以同时给出 $B$ 上转速 $v_i$，使所有光滑测试 $\varphi(\theta_B)$ 有
$$
 \boxed{\begin{gathered}
      \mu\left(\sum_{i\in B}\partial_i\varphi\right)
               =\sum_{i\in B}\mu(v_i\partial_i\varphi),\\
       |v_i|\le
         \exp\big(C_D d(d+\log(2/\delta))\big)\,m_i^{1-\delta/2}
                         \qquad(i\in B).
 \end{gathered}}                                                      \tag{1}
$$
零磁化处的速度取零。空接口后的点所在一侧与入口独立且可整体转动，速度亦取零。以下只考虑非空接口。

## 添一层

将入口速度定为一。各次只添一层，其左、右最近的已读完整接口合在一起记为 $X$，无右端时只取左端，无左端时用 $o$。分离性质使新层的条件律给定 $X$ 后不再依赖其它已读角。设 $i$ 为本次要读的一个点，本层已读部分为 $Y$，记关于 $d\theta_i/(2\pi)$ 的条件密度为 $\rho_i$，条件集 $R=X\cup Y$。分离性质在部分读入本层后仍有效。置
$$
    v_i(\theta_i,\ldots)=-\frac1{\rho_i(\theta_i)}
          \int_0^{\theta_i}
             \sum_{x\in R}v_x\,\partial_x\rho_i(t)\,dt .               \tag{2}
$$
各 $v_x$ 均在读 $i$ 之前已定，分子在 $2\pi$ 为零，因而给出周期速度。对任一含新变量的光滑测试先作新变量的条件平均，按已给速度求导。落到密度上的导数由 (2) 分部积分，结果就是新添的 $\mu(v_i\partial_i\varphi)$。这样归纳，入口角的导数最终等于所有速度乘测试的相应偏导的平均。另一方面，入口角的变动等于全部读出角的共同转动，得到 (1) 第一行。

对 $x\in X$ 用[单点角导数 (1) 与 (6)](passage.md#单点条件角)，其中若 $o\in R$ 则取 $z=o$。对 $x\in Y$ 直接微分条件密度的分子与分母，得 $|\partial_x\log\rho_i|\le2D$。又 $\rho_i\ge e^{-2D}$ 而 $|R|\le3d$，于是
$$
     |v_i|\le e^{C_Dd}\sum_{x\in X}G_{xi}|v_x|
                              +C_D\sum_{x\in Y}|v_x| .                \tag{3}
$$
特别地，如果已有与角度无关的界 $|v_x|\le a_x$，令
$$
                     q_i=\sum_{x\in X}G_{xi}a_x
$$
并按 $q_i$ 递增次序读这一层。用 (3) 逐个求和即得
$$
                      |v_i|\le A q_i,\qquad A=e^{C_D d}.              \tag{4}
$$
确实，在第 $k$ 点以前 $q$ 都至多为该点的 $q$，只需付出 $(1+C_D)^{k-1}$。递增排序在同层内避免反复使用大范围的角导数界。

## 两点比较

以下两式都在原图上使用，不冻结任何角。首先
$$
                 G_{ox}G_{xi}\le G_{oi}.                              \tag{5}
$$
这是[圆周的方向比](../infrared/sharpness/ratio.md#圆周情形)在实对称边表上的结论，把 $o$ 当作两方向相等的鬼点。其次，对 $x\in B_k$、$i\in B_l$、$k<l$ 有
$$
            G_{xi}\le 2(1-e^{-2Dd})^{\,l-k}.                          \tag{6}
$$
为证后式，按接口序号逐层观察。给定前一层后的条件核，在任意两个前一层角下均含有质量 $e^{-2Dd}$ 的同一概率分量。事实上删去前一层后，取后一侧的自由边缘律，乘回接到已知层的边时，未归一密度在 $e^{\pm Dd}$ 之间。前一层的内部边及左侧配分在归一时消去。由分离性质，接口序列是非齐次 Markov 链。故从任意两份初始角出发，末层有界向量读数 $s_i$ 的平均之差至多为 (6) 右端。把其中一份初值按真实无场律积分，其末层均值为零，再用 $|s_x|=1$ 即得。

## 先疏读，再补齐

写 $\alpha=1-\delta/2$。若最近已读端点 $X$ 上有 $|v_x|\le M m_x^\alpha$，由 (4) 及 (5)，新层各点可取
$$
              |v_i|\le A M\,m_i^\alpha
                                \sum_{x\in X}G_{xi}^{\,\delta/2}.     \tag{7}
$$
这里即使 $m_i=0$ 也无需除法。从 $o$ 起先读 $B_1$，可取 $|v_i|\le A m_i^\alpha$。再每隔 $L$ 层读一个完整接口，取
$$
       L=\left\lceil e^{2Dd}
                 \left(\log2+\frac{2}{\delta}\log(2Ad)\right)
                                                  \right\rceil .
$$
每次只用前一个已读层，(6) 使 (7) 的 $A\sum G_{xi}^{\delta/2}$ 至多为一。因此所有已读层都保持 $M=A$。

对每个空档先补中点接口，把余下部分递归二分。最右侧若有不足 $L$ 的尾段，同样在这段二分，允许缺少右端。每一轮使用 (7) 的粗界 $2d A$，同一轮在不同空档添层互不影响。轮数至多 $1+\lceil\log_2(L+1)\rceil\le C_D(d+\log(2/\delta))$。合并即得 (1)。

## 球面上的适用范围

给定 $T,Y$ 平面外全部坐标，令 $T_i+\mathrm iY_i=r_i e^{\mathrm i\theta_i}$，如[删边转速](cut.md)所述。若 $B$ 满足本页的接口假设，且原图接口处的入射耦合总和有统一上界，条件图仍满足同一上界。对于只读 $B$ 自旋的光滑测试，$\left|\partial_i\varphi\right|\le r_i|\nabla_i\varphi|$。由 (1) 取 $\delta=1$ 后两次 Cauchy，得到
$$
        |\mathbb E D_{T,Y}\varphi|^2
        \le e^{C_D d^2}\left(\sum_{i\in B}\mathbb E T_i\right)
                           \sum_{i\in B}\mathbb E|\nabla_i\varphi|^2 .
$$
这里 $T$ 方向场来自入口，$Y$ 无场，其余方向场任意。用了 $r_i^2 m_i\le r_i m_i$，条件平均后 $\mathbb E(r_i m_i)=\mathbb E T_i$。即使入口场无上界，也可从离开场支撑后的接口开始。这个结论对[中段球面输运](../infrared/hodge.md)的两个平面分别适用。三维固定中心样本中每层有 $d\asymp n^2$ 个点，(1) 的常数尚不能控制这样的截面。
