# 一次足够长的真实格长访问迫使低荷振幅指数增长

**研究推导，待复核。** 三维临界自由 XY，固定伸缩不动磁聚点 $P$。取任一非磁物理荷 $\chi$，其径向底能 $d=d_\chi<3$，正单位底态记 $v_\chi$。取一列原格实时间段 $I_j=[l_j,r_j]$，$l_j\to\infty$，$Y_t\to P$ 在 $I_j$ 上一致。对 $t\in I_j$ 以 $e^t$ 格为一份长度单位。在此列上直接选择壁振幅，不先取每一行的连续场。

## 真实格点上的一列标记

按[整行中位数的正制备](../pairball/median.md#每行的所有时刻)，先取小数 $\epsilon>0$ 和远距 $L\gg1$，制备宽 $\epsilon$ 与远点宽 $\epsilon$ 均按当前单位。在当前真格单位壁上令
$$
   \widehat F_\chi(t)=\epsilon^{-d} E_p[Z(A_{j,t})\mid S_{e^t}],
       \qquad
   \widehat G_\chi(t)=L^{2d}\epsilon^{-d}
           E_p[Z(A_{j,t}^*)(Le_3)\mid S_{e^t}],
       \qquad
   d\widehat\mu_\chi(t)=\widehat F_\chi(t)\widehat G_\chi(t)\,dp .
$$
$Z$ 是[逐核非负的整数切口](../fixed/bright.md#各个物理荷的真壁读数)，远点按最近格平移。选择内点制备的时间朝向使[径向向量](filter.md#厚壁插入和外端梯度)按正时间右槽读出 $v_\chi$，若沿用反向记号就在该处取共轭荷。$p$ 是全格自由律。总质量正时，用 $m_\chi(t)$ 表 $\widehat F_\chi(t)$ 在归一 $\widehat\mu_\chi(t)$ 下的一份中位数，有多值时取下中位数。

以大集合表示沿一份指定的自由超滤依次送 $j\to\infty$，$\epsilon\downarrow0$，$L\to\infty$。可取可数序列。存在常数 $\omega_\chi>0,c_\chi>0$，使在大集合上，同时对 $t\in I_j$ 有
$$
 \boxed{\qquad
       0.9\le\widehat\mu_\chi(t)(1)\le1.1,\qquad
              m_\chi(t)\ge c_\chi\exp(\omega_\chi(r_j-t)).
                \qquad}                                            \tag{1}
$$
若 $r_j=+\infty$，则这样的访问不可能。下文可先在任意长的有限段证明。

## 同一份访问中的任意两个固定倍率

说明所有时刻怎样共用实际制备。固定 $\epsilon$，把 $P$ 上的[保正制备](../fixed/fusion.md#可选保正的制备) $X_\epsilon$ 及其伴随作用真空，按[两孔乘积表 (4)](../copy/segment.md#两孔表同时表示一枚极限向量)在物理空间中各逼近到 $\eta=\epsilon^{d+2}$。表固定后，可以在每份真格和每个 $t$ 用当时单位、同一份角条件积与真空归一的两孔表读出。选择支在该单位 $2\epsilon$ 方片内的连续有限秩逐核非负量子算子 $A_{j,t}$，范数至多 $2\|X\|$，使两份真空向量与指定表的距离之和距下确界不超过 $1/j$。无需 $t$ 的可测性，下面只用逐点及有限链。

沿任意 $t_j\in I_j$，真格磁场趋于 $P$，真面条件积表示给上述**同一份**表。以[逐核非负强实现 (1)](../fixed/bright.md#结论)作比较，在所取超滤下 $A_{j,t_j}$ 的两槽真空向量与 $X_\epsilon$ 的准确实现相差至多 $6\eta$。这里真格超滤只有一层，正是[整行中位数 (2)](../pairball/median.md#每行的所有时刻)中将内层格距超滤省去的证明。选取两个时刻 $t_j,t_j+u$，$u$ 固定，两者均留在段内。改用 $t_j$ 的共同单位，令 $r=e^u$。两份物理空间在该真格超积中由[真实伸缩](../fixed/scale.md)识别，所选正制备成为宽 $\epsilon$ 和 $r\epsilon$ 的两份制备，允许上述两槽误差。物理伸缩的此种真格识别正是[两壁制备比较 (4)](../pairball/median.md#逐时刻的正分布与共同的比较)的用法。

写 $F_r,G_r,\mu_r$ 为[标准两端真壁](../pairball/wall.md#两端)按共同单位取的内外标记，$u_r$ 为在四倍盒外删边的壁密度。于 $r=1,e^u$ 分别有
$$
 \begin{aligned}
  E_p[u_r |\widehat F_\chi(t_j+\log r)-F_r|]&=o(1),\\
    \| (\widehat G_\chi(t_j+\log r)-G_r)/u_r\|_\infty&=o(1).
 \end{aligned}                                                       \tag{2}
$$
这是所引两壁制备比较的同一有限格证明。近端用真空向量经正热步后的误差 $O(\eta\epsilon^{-d})$ 及单镜到自由壁 (11)。再换缩点宽度和物理单位，最后在远端用[强对偶 (6)](../pairball/exterior.md#作为内壁上的强对偶界)。一切用到的时间列均可先固定 $L,\epsilon$ 再选。故 $o(1)$ 按前述迭代意义成立。特别在所有时刻都有 $\widehat G_\chi(t)\le C_\chi u_1$，质量趋一，对任一固定 $M>0$，$\widehat\mu_\chi(t)\{\widehat F_\chi(t)\le M\}\to0$。这三项都可对段内全部时刻取最坏值，否则逐次选取例外时刻。

## 逐步积累

在[两壁混合 (2)](../pairball/mix.md#结论)取 $\lambda=4$，乘积上限取 $1/16$，固定 $T>0$ 充分大使 $s/R=e^{-T}$ 满足要求。该估计允许阈值逐格选择。由 (2) 及[分位数的相对振幅比较 (5)](../pairball/median.md#逐时刻的正分布与共同的比较)，若
$$
                 m_\chi(t)<2m_\chi(t+T),
$$
则内端、外端的标准振幅各有至少 $1/2-o(1)$ 的质量满足
$$
               F_1\le (1+1/10)m_\chi(t),\qquad
               F_{e^T}\ge (1-1/10)m_\chi(t+T).
$$
在该处用 $M=0.8 m_\chi(t+T)$，两概率的乘积至少为 $1/4-o(1)$，矛盾。因可按 $j,\epsilon,L$ 任取反例时刻，这给大集合上同一段内**每一步**的 $m_\chi(t)\ge2m_\chi(t+T)$。末端中位数至少一，向内迭代 $\lfloor(r_j-t)/T\rfloor$ 次即证 (1)。这里只在每一步调用一次固定倍率比较，没有在增长数目的壁上同时交换极限，也不把逐步误差相加。
