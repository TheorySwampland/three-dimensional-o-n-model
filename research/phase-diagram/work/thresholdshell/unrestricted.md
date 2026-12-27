# 允许任意格频率的能量微分

研究推导，待复核。沿用[单键带动量](carrier.md)的模型和记号，有序紧区间 $J$。这里不再另作温度微分。写 $k_l$ 为任意格频率，所有频率加减在基本盒折回。每个固定 $j\ge1$，仍取 $q=\sum_l k_l$。对任意 $\epsilon>0$，
$$
 \boxed{\begin{aligned}
        |(E_v(q))_j|&\lesssim_\epsilon R^{-2+\epsilon},&
        |(\mathcal V E_v(q))_j|&\lesssim_\epsilon R^{-3+\epsilon},\\
        |(B)_j|&\lesssim_\epsilon R^{-1+\epsilon},&
           B&=\frac1{2V}\sum_x |a_x|^2 .
 \end{aligned}}                                                     \tag{1}
$$
$B$ 行只需总动量零。可对各独立缩放频率取任意固定次导数。这个扩展的关键是保留小频带显式微分所付的 $n^{-1/2}$。逐项用 $n\ge1$ 会失去半幂。

## 起点与实际场波

[变向实场矩](../thermal/tilt.md#结论)对小的实表没有空间正则性要求。[平滑频带](../thermal/packet.md#实倾斜下的可用估计)中实际均值的梯度只用了固定个实场波。高频率时仍然成立，因为截到 $C\log R$ 次只出现固定多对数个合计频率，红外界使用的是折回后的频率。旋转内轴以留正场的步骤不变。特别该页 (3) 的任意阶矩仍可用，能量一项直接带相位。沿[全频率的体量规则](../thermal/motion.md#体量与插值规则)，局部矩和频率导数的多项式粗界不改。

先用该页的场微分传递。放宽到任意频率时，缩放频率小的部分没有变化，对大的部分只需一枚大频率，见[外部动量的传递](carrier.md#频率传递的变化)。对于仅含场波的标量，其输入动量和恒为零模周期，若所有缩放频率都小，则无折回。保持未缩放频率向较大的场积分也只在此小频率区使用向零的 Taylor 公式。由此[平滑频带的第一轮](../thermal/packet.md#第一轮场微分)给
$$
 |(\mu_H X_n/V)_j|+|(E_v(q))_j|
                    \lesssim_\epsilon R^{-3/2+\epsilon},\qquad
             |B_j|\lesssim_\epsilon R^{-1+\epsilon}
                 \qquad(j\ge1).
$$
补一枚抵消频率的腿，仍有 $|(\mathcal V a_x)_j|\lesssim_\epsilon R^{-1+\epsilon}$，$j\ge0$，已剥离合计相位。对任意合计频率 $k_I$，均值导数用 $|a_I|\lesssim_\epsilon R^\epsilon$ 和 $|k_I|\,|a_I|\lesssim_\epsilon R^{-1+\epsilon}$。故
$$
  |A_n(k_I)a_I|\lesssim_\epsilon R^{-1/2+\epsilon},\qquad
  |A_n(k_I)(\mathcal V a)_I|\lesssim_\epsilon R^{-1+\epsilon}n^{-1/2}.
                                                                    \tag{2}
$$
第一式只用于非空 $I$。第二式的空集左边为零。尤其[加一或两枚单腿](../thermal/velocity.md#加一枚或两枚自旋)只用第一式，第一轮表仍可用。

也可把 $U_v(q)$ 换成真实正向键和 $\sum_x e^{-\mathrm i q\cdot x}s_x\cdot s_{x+\mathbf e_v}$。具体地先将相位取在键中点，$q$ 用场波合计的一个实提升，合并场波时一直保持这一提升。于是小频率区有同时反演，频率传递用以零为中心的提升；若相差一份倒格向量，各式同时多一个固定符号。对标量去掉中点的相位不影响上界，插值可在去掉相位后按格点相对位置作。这个办法不在基本盒边缘除以可能为零的余弦。

## 一枚小频带的费用

取 $r\ge2$，$\mathcal I$ 含 $U_v(q)$ 及 $r-1$ 个标号 $n_i$，$F_{\mathcal I}$、$d_r$ 如[带动量的频带](carrier.md#加入频带后的估计)。对 $r\ge3,j\ge0$ 或 $r=2,j\ge1$ 证明两轮估计，$\sigma=0,1/2$，
$$
 \boxed{\quad
       R^{-d_r}|(F_{\mathcal I})_j|
         \lesssim_\epsilon R^{-1-\sigma+\epsilon}
                   +R^{-1/2-\sigma+\epsilon}\sum_i n_i^{-1/2}.
       \quad}                                                       \tag{3}
$$
$r=2,j=0$ 仍用[原零频率估计](../thermal/velocity.md#结论)，按格轴对称取三分之一。

设在本轮已可使用[单腿表](../thermal/velocity.md#加一枚或两枚自旋)相应行。取 $0<\gamma\ll1$，$l$ 为不超过 $R^{1-\gamma}$ 的最大二次幂。大块项及任意一份 $n_i\ge R^{1-\gamma}$ 时的起点不变，分别沿用该文 (4)、(5)，允许把 $\delta$ 换成 $\gamma$。由 (2) 第二式，该文 (6) 的显式微分项至多为
$C_\epsilon R^{-1/2-\sigma+\epsilon}\sum_i n_i^{-1/2}$。故有
$$
 \begin{aligned}
 R^{-d_r}|(\mathcal V F_{\mathcal I})_j|
   \lesssim_\epsilon{}&
     R^{-1-\sigma+3\gamma+\epsilon}
        +R^{-1/2-\sigma+\epsilon}\sum_i n_i^{-1/2}\\
    &+R^{-1/2}\sum_{n<l}\sqrt n\,
                     R^{-d_{r+1}}|(F_{\mathcal I,X_n})_j| .
 \end{aligned}                                                      \tag{4}
$$

固定 $b<1+\sigma-7\gamma/2$。从粗界起，把 (3) 首项暂换为 $R^{-b_0+\epsilon}$，$b_0$ 从零起，第二项始终保留。则 (4) 末行中由新添的 $n^{-1/2}$ 引起的总费用仅为
$$
                   C_\epsilon R^{-1-\sigma+\epsilon}(1+\log R).
$$
其余各项都乘到 $O(R^{-\gamma/2})$。因此右边有同型估计且 $b_0$ 可升到 $\min(b,b_0+\gamma/2)$。将它传回 $F_{\mathcal I}$ 时，第二项是固定系数 $\sum_i n_i^{-1/2}$ 乘指数 $1/2+\sigma$，直接对两项分别积分。两指数均小于 $3/2$，故正归一化幂时足够；零归一化幂的情形也均小于二。小缩放频率的插值作用于两项之和，因为每一项至少是固定负幂量级，粗界相同。起点和所需更长的表按[原迭代](../thermal/velocity.md#场微分与下一阶)处理。只须有限次传递，预先将各处损失缩小。再取 $\gamma$ 充分小，得 (3)。

## 由两轮回到单键

取单枚能量的[均值方向微分](../thermal/velocity.md#第二轮所需的能量起始界)。对 $j\ge1$，
$$
        h^{-1}|(\mathcal V E_v(q))_j|
          \lesssim_\epsilon R^{5/2-\sigma+\epsilon}l^{-3}
                          +\sum_{n<l}\sqrt n\,|(F_{U_v(q),X_n})_j|.
$$
用 (3)，右侧至多 $C_\epsilon R^{-1/2-\sigma+3\gamma+\epsilon}$，已把多对数吸收。第一轮在 $j=0$ 另有 $O(1)$，由[载能量的零波式](carrier.md#结论)给出。于是第一次传递给 (1) 首式，目标指数可任取小于二。结合 (3) 在 $\sigma=0$ 时给的 $O_\epsilon(R^{-1/2+\epsilon})$，得到第二轮单腿表所需的全部起始界。第二轮即可得 (1) 余式。缩放频率微分用同一体量插值。
