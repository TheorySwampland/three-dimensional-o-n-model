# 对面同号团固定时的局部加场费用

**原格推导，待复核。** 沿用[只缩一部分腿](mediate.md)的 W、三维最近邻零场自由 XY、$\beta_\chi$、$D,h$ 和对面 $k$ 枚负标签 $Y$。在宽窗 $U=U_D$ 中加任意非负纵场。把对面表的费用始终按 $C(kU-Y)$ 计，所得相对上界只随总剂量多项式增长。这里只给加场后的读数，没有给任意外角的逐点上界。

## 保留对面表

令 $A=\sum_i U(i)z_i$，$Z=C(kU-Y)>0$。设 $f,g$ 为非负权，支在 $Q_D$，$F=\sum_i f_i z_i,\ G=\sum_i g_i z_i$。记 $s_f=\sum_i f_i$、$s_g=\sum_i g_i$。对 $0\le m\le k$ 置
$$
              L_m(V)= E[A^{k-m}\bar z^Y V]/Z .
$$
这里 $L_0(1)=1$，但不视作概率期望。有
$$
 \boxed{\quad
    0\le
       \frac{L_m\big(e^{F+\bar G}\big)}
            {E e^{F+\bar G}}
        \le C_k s_f^m(1+g_D s_f s_g)^{k-m}.
 \quad}                                                            \tag{1}
$$
分母实正，因展开各项非负。$m=0$ 时右端可取 $1+C_k\sum_{l=1}^k(g_D s_f s_g)^l$。若 $g=f$ 且 $m=0$，左端可取一。特别，任一非负纵场 $u$ 支在 $Q_D$ 时有
$$
     1 \ \le\ \frac{C_u(kU-Y)}{C(kU-Y)}
        \ \le\ 1+C_k\sum_{l=1}^k
                      \left(a_D\sum_i u_i\right)^{2l}.              \tag{2}
$$
$C_u$ 为原格自由态乘 $\exp(\sum_i u_i\Re z_i)$ 后重新归一的荷矩。若 $W$ 是 $Q_{\lfloor D/16\rfloor}$ 内的任意概率表，则
$$
        C_u((k-1)U+W-Y)\asymp_{k,B} C(kU-Y)
               \quad\left(a_D\textstyle\sum_i u_i\le B,\,
                     G_\infty(W,u)\le B a_D\right).
                                                                    \tag{3}
$$
结论允许 $Y$ 按任意非负权联合求和，位置可以重合，$h/D$ 任意大。

## 真实配偶计数

对 $n\ge0$，场的幂级数中只需
$$
                    L_m(F^{n+m}\bar G^n)/[(n+m)!n!] .
$$
在零场真实配偶里，恰有 $l$ 枚负的 $G$ 腿接到 $A$ 的标签，$0\le l\le\min(n,k-m)$。于是有 $m+l$ 枚 $F$ 腿接到 $Y$。按[真实配偶分组](../stress/ring.md#保留真实配对)将不同组分别上盖。每条 $A\to G$ 的普通桥按全格二点行和至多为 $C g_D s_g$。接至 $Y$ 的全部 $k$ 枚正腿保留在一组，不指定它们分别接到哪一枚负标签。它们的总质量至多为 $C_k Z s_f^{m+l}$，由[同号窗逐腿比较 (1)](width.md#一根内腿)。余下所有场标签放在一组，值为 $E[F^{n-l}\bar G^{n-l}]$。可先在大有限自由盒按实际配偶分组，再用 Ginibre 让各组回到全格，最后才用全格的逐腿比较。

指定两组已用场腿及 $A\to G$ 的对应关系有
$$
              {k-m\choose l}{n\choose l} l!
                                      {n+m\choose m+l}
$$
种。除以级数分母后成为
$$
                \frac{\binom{k-m}{l}}{(m+l)!((n-l)!)^2}.
$$
故固定 $l$ 再对 $n$ 求和，给出的剩余场配分正是 $E e^{F+\bar G}$。$m=l=0$ 无需任何逐腿比较，系数为一。得到 (1)。同向实场时按 Ginibre 直接有 (2) 下界。要得 (3) 上界，先对每一项将固定一枚 $W$ 也按是否接到场分类。若它接到 $Y$，仍用原来的同号团上界。若它接到 $\bar G$，则这条配偶不再能用均匀窗 $U$ 的普通行和。由 (3) 的局部卷积前提，这一条付 $B a_D/2$，同时有一条额外的 $F$ 腿接到 $Y$，付 $s_f\le B/(2a_D)$。其余求和不变，合并即得所需上界。下界先撤场，再用[单枚指定标签 (1)](mediate.md#标签和结论)。局部卷积条件允许例如逐点受 $C/(D^3a_D)$ 上盖的场，不包括贴着指定点的任意集中强场。

## 一枚正、负标签的扰动

去掉场时另有相对误差。对任意 $x,y\in Q_D$，
$$
     \left|L_0(z_x\bar z_y)-G_\infty(x,y)\right|\le C_k g_D .
                                                                    \tag{4}
$$
确实先按新增的负腿是否接到宽窗分类。接到 $x$ 的部分至多为 $G_\infty(x,y)$，否则其在宽窗上的配偶付 $C g_D$，接 $Y$ 的一组按[同号窗比较](width.md)付 $C_k Z$ 后约去分母。反向由实余弦的 Ginibre 得
$$
          L_0(z_x\bar z_y)+L_0(z_y\bar z_x)
                                 \ge2G_\infty(x,y),
$$
对第二项用刚得的上界即可。$G_\infty(x,y)\gg g_D$ 时，相对误差一致趋零。这只用宽窗一侧的位置平均，无需对面标签分散。

## 所有中性读数与真实路的损失

取 $P=(x_1,\ldots,x_n), Q=(y_1,\ldots,y_n)$ 为 $Q_D$ 内各 $n$ 枚标签。用荷表写 $z^{P-Q}$。有
$$
 \begin{split}
  \big|L_0(z^{P-Q})-C(P-Q)\big|
   \le C_k\sum_{l=1}^{\min(k,n)}
     \binom{k}{l} l!\,(C g_D)^l
        \sum_{|I|=|J|=l}
          C\left(\sum_{i\notin I}x_i-\sum_{j\notin J} y_j\right).
 \end{split}                                                        \tag{5}
$$
这里 $I,J$ 在两张标签表中分别选。上偏差再用上节分组，只须计算至少一枚 $y$ 直接接到宽窗的项，$l=0$ 的质量至多 $C(P-Q)$。下偏差按 (4) 的方法先取整表的反号，(5) 右侧不变。这说明即使 $P,Q$ 有同址异号对，左端仍可估。若各位置独立按同一半径 $d$ 的体窗平均，$d\le D$ 且窗在 $Q_D$ 中，以 $a_d$ 作每根磁腿的单位，(5) 的费用至多为 $C_{k,n} g_D/g_d$。确实删去的 $l$ 对每对付 $g_D/g_d$，余下的归一化矩由复 Wick 有界。任意固定数目的此类窗亦然，允许它们重叠。

在大有限自由盒内，用 $A^k \bar z^Y$ 的全部真实配偶抽 $k$ 条路，按该盒磁矩归一为概率 $\pi$。$p$ 为扣去全部真实时间后的平方振幅。对初表和余表分别记
$$
           D_{\mathbf1}(u)=E e^{\sum_i u_i\Re z_i},
          \qquad D_p(u)=E_p e^{\sum_i u_i\sqrt{p_i}\Re z_i}.
$$
则
$$
 \boxed{\quad
  \limsup_{\rm box}
           E_\pi\!\left[1-\frac{D_p(u)}{D_{\mathbf1}(u)}\right]
       \ \le\ C_k\min\!\left\{1,\ g_D
                        \left(\sum_i u_i\right)^2\right\}.
 \quad}                                                            \tag{6}
$$
上极限是在固定位置表和有限场下令大盒穷竭，常数不依赖这些位置及场。左侧非负，因为 $p\le\mathbf1$，按 Ginibre 或正场展开有 $D_p\le D_{\mathbf1}$。为证 (6)，先在有限盒以本图读数使用 (2) 下界。在展开新增场后，上节 $m=l=0$ 项恰为 $E_\pi[D_p(u)/D_{\mathbf1}(u)]$，由真实配偶次序交换，将全部 $A\to Y$ 的路先读，此后场的未归一配分由余图给出。$l>0$ 的项总和在上极限中至多为 (2) 右边减一，分母随大盒趋于全格值。故当 $a_D\sum u_i\le1$ 时有右边的二次上界，大于一时直接用一。

同一证明给出零场的逐词式。在大盒余图以 $C^p$ 表含读数振幅的复矩，则
$$
 \limsup_{\rm box}
       E_\pi\left[C_{\rm box}(P-Q)-C^p(P-Q)\right]
           \le \text{式 (5) 的右侧}.                              \tag{7}
$$
这里的 $l=0$ 项为 $E_\pi C^p(P-Q)$，倒号后原配偶限制的该项不变，整表反号的 Ginibre 下界处理两种方向的平均即可。若 $P,Q$ 都是小体窗，(7) 也有归一化后 $C_{k,n}g_D/g_d$ 的费用。上述损失均对**同一份**带 $k$ 条指定路线的余图计费，不含 $C((k-1)U-Y+y)/C(kU-Y)$ 之类可能很大的相邻比。它们还没有给不加权的命中概率上界。
