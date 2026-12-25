# 分离两窗的长闭圈二阶矩

**研究推导，待复核。** 在[重叠正场的开迹界](arc.md)的有限图上，继续取 $\lambda\ge0$。用[有色表示](../endpoint/signed.md#带外腿的有色表示)的无色测度 $\nu_+$，其中原外端为 $B$，重叠场支撑与非负窗 $F,G$ 不交，两窗支撑互离。$D_F(\ell)$ 是闭圈 $\ell$ 对 $F$ 的单纯形份额，令
$$
 C_{FG}=\sum_\ell D_F(\ell)D_G(\ell)\operatorname{sech}^2 D_\lambda(\ell).
$$
给闭圈抽偶数枚剂量标记后的测度记为 $\widetilde\nu_+$，各圈标记数记为 $n_\ell$。所有测度均不除以有场总质量。

## 有限图的界

沿用[开迹式 (1)](arc.md#要扣除的闭圈)的 $Z,K,X,Y,S$，用下标 $zw$ 指明它们的新端位置。记
$$
    J_{zw}= K_{zw}+X_{zw}+Y_{zw}-2G_{zw}^2 Z+4G_{zw} S_{zw}.
$$
$J_{zw}^{[ab]}$ 表示**每个**读数都另插 $O_a O_b$，$O_i=\cos 2\delta_i$，不更动二点系数 $G_{zw}$。$J_{ab}^{(z,w;\sigma)}$ 表示改以
$$
     B\,U_\sigma(z) U_{-\sigma}(w),\qquad
       U_\sigma(z)=\sqrt2 e^{\mathrm i\sigma\alpha_z}\cos\delta_z ,
           \quad\sigma=\pm1
$$
为原外端。置
$$
     L_{zw;ab}=\tfrac12 J_{zw}^{[ab]}
                    +G_{zw}\sum_{\sigma=\pm1}J_{ab}^{(z,w;\sigma)} ,
     \qquad
     D_{zw;ab}=Z[e^{2\mathrm i(\delta_z+\delta_w-\delta_a-\delta_b)}] .
$$
则有
$$
 \boxed{
 \begin{aligned}
 \int C_{FG}^2\,d\nu_+
 &\le \int\left(\sum_{\ell:n_\ell=0}D_F(\ell)D_G(\ell)\right)^2
                                                          d\widetilde\nu_+\\
 &\le \sum_{z,w,a,b}F_zF_wG_aG_b
                \left[D_{zw;ab}+\min\{L_{zw;ab},L_{ab;zw}\}\right] .
 \end{aligned}}                                                      \tag{1}
$$
这里 $z,w$ 在第一窗，$a,b$ 在第二窗，允许 $z=w$ 或 $a=b$。$G_i$ 为窗权，双下标 $G_{ij}$ 始终为二点。第一式由不作标记的条件概率 $\operatorname{sech} D_\lambda$ 及条件 Jensen 得到。

## 从同圈到两次开迹估计

展开中间的平方，先看 $z,a$ 在一圈、$w,b$ 在另一圈，两个圈都无剂量标记。在各圈指定两标记接合，切开后沿每一条弧使两端同组的 $z,w$ 均为 $\delta$ 正双腿、$a,b$ 均为负双腿。逐圈的两个标记给相反双腿号，保持原外端及全部剂量标记不变。固定这个符号选择的定向总质量 $D_{zw;ab}$ 即为上界。具体地，在无向配对上，每个原圈两枚标记的相反号选择有两种，两份贡献相等，原 $O$ 标记各自带 $1/2$。只保留指定号并去掉这些 $1/2$，上界有余。标号同址仍如此，因单纯形计数同时包含同段上的所有标记次序。

只余四个标记在同一无剂量圈的贡献 $T_{zw;ab}$。以 $a,b$ 的两个 $O$ 作为附加的已给定标记，在 $z,w$ 使用[非直连差](../endpoint/signed.md#正剂量的标记) $\mathcal E_{zw}^{[ab]}$。则
$$
              T_{zw;ab}\le\mathcal E_{zw}^{[ab]}.
$$
确实，切开四枚标记后，若 $z,w$ 四个端口完全互配，就与 $a,b$ 分居不同的圈。另一方面每张切开图的权非负。对 $\mathcal E_{zw}^{[ab]}$ 沿用[删路内积 (2)](arc.md#同一组披露向量)，暂将两枚附加 $O$ 的位置和符号都列入已给定的表。所得 $X,Y,K,Z$ 皆为上标 $[ab]$ 的相应量。唯一须重新处理的是混合式中 $z,w$ 的两条新单腿没有直接相连的质量，记两种方向的平均为 $E^{[ab]}$。原 Cauchy 及余弦比较给
$$
     \mathcal E_{zw}^{[ab]}\le\tfrac12
         \big(K_{zw}^{[ab]}+X_{zw}^{[ab]}+Y_{zw}^{[ab]}
                        -2G_{zw}^2 Z^{[ab]}+4G_{zw}E^{[ab]}\big).
                                                                    \tag{2}
$$
余弦比较是在每个固定物理两层荷表上做的，因此两枚额外标记并不改变其适用性。

断言
$$
  E^{[ab]}\le S_{zw}^{[ab]}+
          \tfrac12\sum_{\sigma=\pm1}
                 \int M_a M_b\,d\nu_+^{(z,w;\sigma)} .               \tag{3}
$$
右侧第二项已把 $z,w$ 两枚新单腿改成**普通正折叠外腿**，场仍为原来的 $\lambda$。$M_i$ 是[条件一阶响应](../endpoint/signed.md#带外腿的有色表示)，包括这两枚新外腿所在开迹。由[开迹界 (1)](arc.md#要扣除的闭圈)及[条件二矩 (4)](../endpoint/signed.md#正剂量的标记)，各积分至多为 $J_{ab}^{(z,w;\sigma)}$。代入 (2) 即得 $T_{zw;ab}\le L_{zw;ab}$。再交换两窗得 (1)。

## 恰好两枚附加标记的比较

证明 (3)。在[拐点奇偶表示](arc.md#不在一枚重叠标签中间停下)中先固定基本图、单纯形份额及 $a,b$ 两枚附加标记选择的段或空位。两枚新单腿在 $\alpha$ 方向带 $\sigma(z-w)$，在 $\delta$ 方向也先带 $\sigma(z-w)$。若二者在不同基本开迹上，改变 $z$ 的方向至该迹的原外端，代价不变。翻转中途每一个剂量或附加标记的**两条**腿，故保留 $a,b$，这些项由 $S_{zw}^{[ab]}$ 的相应项控制。

若两枚新单腿在同一条基本开迹 $\gamma$，令 $u=D_\lambda(\gamma)\ge0$。按 $a,b$ 中落到 $\gamma$ 的枚数 $k$ 讨论。只看 $\gamma$ 上的剂量求和，不计已固定的附加标记份额。

| $k$ | 两腿异号且没有直接相连 | 两腿同号 |
|---|---|---|
| $0$ | $\cosh u-1$ | $\sinh u$ |
| $1$ | $\sinh u$ | $\cosh u$ |
| $2$ | $\cosh u$ | $\sinh u$ |

第一行须扣去没有任何拐点的情况，另外两行已有拐点。前两行左边均不超过右边。最后一行直接用 $\cosh u\le e^u$。在外端改为 $B U_\sigma(z)U_{-\sigma}(w)$ 的测度中，同一条基本线的两端固定第一实色，恰给 $e^u$。系数也一致，因两枚 $\sqrt2\cos\delta$ 展开使四种端头符号各带 $1/2$，两种异号与两种同号之和便为 $\cosh u+\sinh u$。其它基本线和空位照旧。附加标记两枚都落在这条开线上，计入该测度的开迹份额乘积 $T_a T_b\le M_aM_b$。这就给出 (3)。这里没有用带标记的 $O_aO_b$ 作逐样本非负的外权。

## 只插值那一条新开迹

式 (1) 中两个估计若都用满 $J$，同一方向会有两种单边平方，交换两窗还不能消去它们。这里保留 (3) 中的开迹限制。若扩张外端的两枚新腿相连，记该开迹为 $\gamma_{zw}$，并写 $D_H^{zw}$ 为任意非负探针 $H$ 分给这条开迹的单纯形份额；未相连时置零。置
$$
      A_{zw;ab}=\sum_{\sigma=\pm1}\int
            D_a^{zw}D_b^{zw}\,d\nu_+^{(z,w;\sigma)} .
$$
则可在 (1) 中使用更小的
$$
                  L'_{zw;ab}=\tfrac12 J_{zw}^{[ab]}
                                           +G_{zw} A_{zw;ab}.       \tag{4}
$$
这就是在 (3) 的最后一行保留两份附加标记**都在 $\gamma_{zw}$ 上**的限制。

一阶估计可完全省掉 $z,w$ 的直配，
$$
   \sum_{\sigma=\pm1}\int D_H^{zw}\,d\nu_+^{(z,w;\sigma)}
                                  \le 4 S_{zw}^{[H]},                 \tag{5}
$$
$S_{zw}^{[H]}$ 表示在 $S_{zw}$ 的两项中各插 $O_H$。确实，在 $S$ 的同号新腿间，指定 $H$ 标记也在此线，则其它剂量标记总数为偶数，代价 $\cosh u\ge e^u/2$。这恰是上表中间行的右项，其余项亦非负。每个 $S$ 项有系数 $1/2$，给 (5)。$S$ 在两个物理层分别只有 $z$ 或 $w$，没有 $z,w$ 的直接边。

于是对任意 $0<\epsilon\le1$，有
$$
 \begin{split}
   \sum_{a,b}H_a H_b A_{zw;ab}
       &\le (4 S_{zw}^{[H]})^{\epsilon/(1+\epsilon)}
           \left(\sum_{\sigma=\pm1}\int M_H^{2+\epsilon}
                              \,d\nu_+^{(z,w;\sigma)}\right)^{1/(1+\epsilon)} .
 \end{split}                                                       \tag{6}
$$
因为 $D_H^{zw}\le M_H$，这是一次 Hölder。所有式子都可在测度和各未归一读数共同除以某个正常数后使用。

## 两个短程平方都可积掉

说明 (4)–(6) 需要的几何输入。在连续场单位中，给每个 $O_i$ 及二点 $G_{ij}$ 乘场单位的平方，给每个普通磁腿乘场单位。用 $g_{ij}=1+\widehat G_{ij}$ 记一加定标的原二点。对原外端也按其单位定标，并允许所有测度和读数同除一个真空因子。用帽号表示这些定标，窗权 $F,G$ 此时按体积求和，可另外含固定常数。于是 $J_{zw}^{[ab]},D_{zw;ab}$ 各有四枚重叠，$S_{zw}^{[H]}$ 为一对普通腿和一枚重叠，扩张测度已有一对普通腿。$\widehat A_{zw;ab}$ 还含另外两枚重叠。

假设两窗彼此有固定正距，且均离原外端和剂量区有固定正距。设单层直接边以外的费用有相应的一致界。具体只需
$$
 \begin{aligned}
    &\widehat D_{zw;ab}\le C,\qquad
        \widehat J_{zw}^{[ab]}\le C g_{zw}\,g_{ab}^2,\\
    &\widehat S_{zw}^{[G]}\le C,\qquad
        \sum_{\sigma=\pm1}\int \widehat M_G^{2+\epsilon}
                             \,d\widehat\nu_+^{(z,w;\sigma)}
                              \le C g_{zw} ,
 \end{aligned}                                                      \tag{7}
$$
及交换两窗的相同界。第一项在每个物理层上两枚第一窗腿同号，第二窗亦同号。第二项用[实际直配扣除](arc.md#保留实际真空)，$z,w$ 至多一条直接边，$a,b$ 至多两条。第三项按 (5) 涉及的三位置彼此只要标记窗与 $z,w$ 有正距，$z,w$ 不必分开。第四项是普通扩张外端的开迹分数矩，额外的 $g_{zw}$ 只付一次。

现在在 $g_{zw}\ge g_{ab}$ 的部分使用 (4)，得
$$
       \widehat J_{zw}^{[ab]}\le C (g_{zw}g_{ab})^{3/2}.
$$
在余项中放开区域限制，按 (6) 先对 $a,b$ 求和，得
$$
    \sum_{a,b}G_aG_b\widehat G_{zw}\widehat A_{zw;ab}
                   \le C' g_{zw}^{1+1/(1+\epsilon)} .
$$
在 $g_{zw}<g_{ab}$ 的部分交换两窗。因此只须两窗各自对 $g$ 的 $3/2$ 次幂和 $1+1/(1+\epsilon)$ 次幂的双积分一致有界。若已有[全格距正则变化](../normalization.md)，取 $2\Delta\le3/2$，对任何固定小 $\eta>0$ 有 $g_{zw}\le C_\eta(\ell+|z-w|)^{-2\Delta-\eta}$ 于固定有界区域，$\ell$ 是格距。上述两个幂严格小于二，故对于有界体积窗，取充分小 $\eta$ 即可，包括同址。由 (1) 得所需的二阶矩，没有残留平方泡图。若在 (7) 的比较中另有涂抹后的小误差，可在第一行按区域求和后取极限，第二行在 (6) 中也可先对 $z,w$ 按权做一次 Hölder。
