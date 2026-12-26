# 闭半圆外角下的反对称磁矩

**研究推导，待复核。** 在[闭半圆的实部估计](../risk/half.md)中，还可直接处理虚部。取有限铁磁 XY 图，外场分标签，每组给定任意方向。所有外角都在长度 $d\le\pi$ 的同一闭弧内。旋转到这些角 $\beta_j\in[-d/2,d/2]$，写 $X=\cos\theta,\ Y=\sin\theta,\ z=X+\mathrm i Y$。$E$ 表实际角的期望，$E_+$ 表各组全部对齐到 $X$ 正向的期望。令
$$
      m_i=E_+X_i,\qquad M_{ij}=E_+z_i z_j,\qquad
       G_{ij}=E_+ z_i\bar z_j,\qquad K_{ij}=E_+Y_iY_j .
$$

## 一条普通边两端

对任意两点，包括重合点，
$$
 \boxed{\quad
  |\Im E z_i\bar z_j|
     \le 2\min\{m_i m_j,\ \tan(d/2) M_{ij}\}.
 \quad}                                                           \tag{1}
$$
$d=\pi$ 时只取第一项。因[实部上界](../risk/half.md#只减一枚同号荷)，复二点与对齐读数之差的模还至多 $2M_{ij}+2m_i m_j$。特别在任意两个端角的全变化范围，此处没有柱曲率因子。

证明先处理 $E X_iY_j$。走[实际配偶的单色路](../arm/vacuum.md#记号与抽路)，显式的 $X_i$ 腿无法与 $Y_j$ 互配。它走到一枚场腿 $a$，收缩给 $\cos\beta_a\ge0$。在未归一余图上继续积分 $Y_j$ 即得原读数。用 $p$ 表余振幅，$\mu^+_{ih}$ 是对齐图从 $i$ 到场的实际路测度，$L(p)$ 为实际外角与对齐外角的配分比在余图上的值除以原图上的值。由[相位比较](../../lee/phase/rayleigh.md#任意偏移的比较)，$L(p)\ge1$。于是
$$
 E X_iY_j
    =\int \cos\beta_a\, L(p)\, E_p Y_j\,d\mu^+_{ih},\qquad
 E X_i
    =\int \cos\beta_a\, L(p)\,d\mu^+_{ih}.
$$
不需要未乘 $\cos\beta_a$ 的路权积分有统一上界。由[任意端角的模上界](../amplitude/table.md#对真实外部读数的后果)和 Ginibre，$|E_pY_j|\le m_j$，故
$$
                      |E X_iY_j|\le m_j E X_i\le m_i m_j .
$$

若 $d<\pi$，继续抽 $Y_j$，到场端 $b$ 时 $|\sin\beta_b|\le\tan(d/2)\cos\beta_b$。因此 $|E X_iY_j|$ 至多为 $\tan(d/2)$ 乘 $E X_i X_j$ 中两腿各自接场的质量。后一质量不超过 $M_{ij}$。事实上直接互配的质量为 $K^\circ_{ij}=\int L(p)\,d\mu^+_{ij}$，因此
$$
  K_{ij}\le K^\circ_{ij}\le E X_iX_j
       =\tfrac12\Re E(z_i\bar z_j+z_i z_j)
       \le \tfrac12(G_{ij}+M_{ij})=K_{ij}+M_{ij}.
$$
这里各次抽路都用当前振幅和当前角度的配分，连续抽取时这些因子相消。交换 $i,j$ 得 (1)。同样证明适用于任意先给的振幅削弱，再按 Ginibre 可把右端放回完整图。

## 高阶混合词

对带标号位置表 $A$ 写 $X_A=\prod_{i\in A}X_i$，允许重合。记 $P(A)=E_+X_A$。对两张任意表有
$$
             |E X_A Y_B|\le (E X_A) P(B)\le P(A)P(B).               \tag{2}
$$
先抽完 $A$ 涉及的路。它们在 $A$ 内互配或到达外场，均给非负投影；与 $B$ 互配给零。余图上的 $Y_B$ 期望的模至多为 $P(B)$，因为逐项展开成复荷后用模上界及 Ginibre，所有系数的绝对值就是 $X_B$ 展开的系数。对 $A$ 也用一次模上界即得 (2)。

若 $|A|,|B|$ 都为奇数，则进一步有
$$
 \begin{aligned}
   |E X_A Y_B|
     &\le \sum_{i\in A,\ j\in B}
                   m_i m_j\,P(A\setminus i)P(B\setminus j),\\
   |E X_A Y_B|
     &\le 2^{|B|-1}\tan(d/2)\sum_{i\in A,\ j\in B}
                   M_{ij}\,P(A\setminus i)P(B\setminus j)
                                    \qquad(d<\pi).
 \end{aligned}                                                       \tag{3}
$$
第一行因对齐磁矩中每个奇表至少一腿到场，先抽该腿再用余图单调性即可。第二行的角度损失只取一次。

证明第二行。固定 $B$ 的顺序，每次读尚未处理的第一枚 $Y$ 腿。若它与另一枚 $Y$ 腿互配，就同时删掉这两枚。到第一枚接场的 $Y_j$ 为止。设此前删掉的普通腿表为 $C\subset B\setminus j$。对固定 $C,j$，此前的所有允许直配段合计至多为 $P(C)$，因为这部分也是把 $C$ 全读为 $X$、要求直接互配的贡献，而 $E X_C$ 的所有其它贡献非负。这里只选取首个到场的 $j$，为使后面的有号偶词仍可按实际配分求和。

在此余图先抽 $j$ 再抽 $A$ 的全部段。设 $D=B\setminus(C\cup\{j\})$，在最后余图按模上界付 $P(D)$。剩余各段都非负，惟 $j$ 到场的投影可能有号。把它换成 $\tan(d/2)$ 乘相应 $X$ 投影。$A$ 中至少有一枚 $i$ 也接场，可对 $i$ 取并界。固定 $i,j$ 时先抽这两枚指定到场的 $X$ 腿，在当前图的总量至多 $M_{ij}$，见第一节。其它 $A$ 腿的和至多 $P(A\setminus i)$。最后用
$P(C)P(D)\le P(B\setminus j)$，这是将正向余弦积展开后逐项应用 Ginibre。对 $C$ 至多有 $2^{|B|-1}$ 种选法。这证明 (3)。

任意中性复荷词的虚部只用两组都为奇数的项，所以 (3) 给出两份带明确场费用的虚部上界。对二点若只在 $[0,\pi]$ 平均一组端角，还由 (1) 有
$$
        \int_0^\pi |\Im E_\phi z_i\bar z_j|\,d\phi
              \le C M_{ij}\left(1+\log\frac{m_i m_j}{M_{ij}}\right).
$$
当 $M_{ij}=0$ 时右侧按零读。估计方法是在 $\pi-\phi\asymp M_{ij}/(m_i m_j)$ 处分开两界。这里尚未得到与角位置无关的 $C M_{ij}$ 点态虚部界。
