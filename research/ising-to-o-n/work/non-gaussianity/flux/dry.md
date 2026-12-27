# 有限场的对数损失只能发生在小于任何固定幂的距离

**研究推导，待复核。** 取[活动点的平方权](../rise/reverse.md)的三维零场最近邻、$N=3,4$、偶周期磁化率端点原温度极限，$p=9/8$，$\lambda=15/8$，两窗 $w,f$ 及普通桥概率如该页。用 $I_t,q_t,T,d\ell_t,h_t$ 和 $A=\mathbb E\int h_t^2\,d\ell_t$。不要求 W。取满足 $A\ge R^{-1/8}$ 的任一列，置
$$
      d\nu(t,\gamma)=A^{-1} h_t^2\,d\ell_t\,d\mathbb P_{w,f}(\gamma).
$$

## 结论

在选中的 $t$，令 $x=I_t$、$a=q_t$，$S$ 是截至 $t$ 已见的位置，$D_*=S^+$。按[正交场的桥似然](drain.md)取
$$
 H_i=B\mathbf1_{D_*}(i)/\sqrt{a_i},\qquad
 F_s=\log\langle e^{X_H}\rangle_{q_s,0},\quad t\le s\le T .
$$
$H$ 固定在 $t$，既不再增点，也不再改变施于实际坐标的系数。给定任意 $0<\eta<1$，存在 $\kappa,\xi>0$，使下述结论具有至少 $1-O(R^{-\xi})$ 的 $\nu$ 概率。令 $\tau$ 为 $t$ 以后 $F_s-F_t$ 首次降到 $-\kappa\log R$ 的时刻，未降到时取 $T$。则
$$
 \boxed{\begin{aligned}
    F_\tau-F_t&=-\kappa\log R,\\
    \int_{t<s<\tau,\ |I_s-x|_\infty\ge R^\eta}
                |dF_s| &\le R^{-\xi}.
 \end{aligned}}                                                     \tag{1}
$$
第二行可把 $|dF_s|$ 换成
$U_{I_s}^{q_s}(H,H)d\ell_s/q_s(I_s)$，这里 $U$ 是[同一实场下的横向两荷](drain.md#配分变化只用两枚场端)。故要排除此列，只须在带场比较中处理 $|I_s-x|_\infty<R^\eta$ 内的一次对数损失。此断言同时包括沿路已经改变半径的点。

## 选中的时刻

以下 $\delta>0$ 可取得充分小。以 $1-O(R^{-c})$ 的 $\nu$ 概率，
$$
    h_t\ge R^{-11/16},\qquad
    \int_{|I_s-x|_\infty\le 2d} h_s^2\,d\ell_s
                      \le R^\delta h_t^2 d^{9/8}                   \tag{2}
$$
对所用全部二进半径成立。事实上 $\mathbb E\int d\ell_t\lesssim_* R^{9/8}$，由[总对数时间](../rise/reverse.md#起端和末端的二次可积性)对位置求和，给第一项。这里 $\lesssim_*$ 允许任给小幂。

固定足够大的 $b$，可要求整条路在 $Q_{R^b}$ 内，并要求下列界对盒中所有位置和 $1\le d\le 8R^b$ 成立，
$$
     |V^+\cap Q_d(y)|\le R^{\delta/4}d^{9/8},\qquad
     \int_{I_s=i}d\ell_s\le C\log R,\qquad n_i\le C\log R .
                                                                    \tag{3}
$$
$V$ 为全路去重迹，$n_i$ 为到访次数。参见[真迹稀疏性](../rise/vector.md#三维临界的两种列界)、[留盒](../rise/wall.md#初值与末值)与[返回段的指数尾](../axispair/mutual.md#不许增加公共点的删段)。具体地先限制所选的 $x$，再以更大盒上的高概率事件和小盒内平方权的二阶矩移到 $\nu$；盒内各项均可预先取任意负幂的例外。固定满足 (3) 的路径，对 (2) 第二项的左边除以 $h_t^2$，再按 $h_t^2\,d\ell_t$ 积分，交换 $s,t$ 后至多得到
$C R^{\delta/4} d^{9/8}\log R\int h_s^2\,d\ell_s$。Markov 及二进合并给 (2)。

在 $t$ 开条件律时，续路仍为从 $x$ 出发的 $a$ 表零场归一普通桥，因选时密度只读前缀。这一步可先按确定 $t$ 作积分。由[末图改权](crosspin.md#给普通桥的直接后果)与[一星的额外半次](drain.md#把两枚场端接回前臂)，
$$
     \mathbb E_t e^{F_T-F_t}
          =K_a(x,f)/G_a(x,f)\le C G_{\mathbf1}(x,f)/h_t
                            \lesssim_* R^{-15/16}/h_t .
$$
由 (2) 及连续性，$\kappa$ 充分小则 (1) 首行成立。无限图的局部改权、续桥切口可按[活动点的平方权](../rise/reverse.md)处理。这里 $H$ 给定前缀后有有限支撑和有限系数。极限时也可直接把有限步桥上的配分比积分用 Fatou 上控，只需上述等式的上界。

## 两枚都离出发点远的场端

取 $d\le |j-x|_\infty<2d$ 一档，$j=I_s$，$d\ge R^\eta/2$。分
$$
        \alpha=19/24,\qquad r=d^\alpha,\qquad
        H_0=H\mathbf1_{Q_r(x)},\quad H_1=H-H_0.
$$
由 (3) 对此前的点及 $G_{\mathbf1}(i,j)\lesssim_* (1+|i-j|)^{-15/8}$，从 $r$ 起分档，[初值 (5)](drain.md#把两枚场端接回前臂)给
$$
       K_a(x,H_1)\le C a_x R^{\delta/2} r^{-3/4}.
$$
使用[换终点的超鞅 (2)](drain.md#改终点的非负超鞅)，除 $O(R^{-\delta})$ 条件概率外，在 $t<s<\tau$ 全程都有
$$
   \frac{K_{q_s}(j,H_1)}{q_s(j)}
       \le C R^{\kappa+2\delta} r^{-3/4} h_s/h_t .
$$
用 (2) 及 $q_s(j)\le1$，得到
$$
    \int_{t<s<\tau,\ j\text{ 在本档}}
        \frac{K_{q_s}(j,H_1)^2}{q_s(j)}\,d\ell_s
         \le C R^{2\kappa+5\delta}d^{9/8-3\alpha/2}
         =C R^{2\kappa+5\delta} d^{-1/16}.                        \tag{4}
$$

## 至少一枚场端离出发点近

在同一档设 $W_s=U_j^{q_s}(H_0,H)/q_s(j)$，由[配分变化 (1)](drain.md#配分变化只用两枚场端)及非负性有 $0\le W_s\le C$。把本档在 $\tau$ 以前的积分再截到首次违反下列两项之一为止，记所得积分区域为 $E$。第一项是从 $t$ 往后的本档累计平方权不超过 $R^\delta h_t^2d^{9/8}$，第二项是从 $t$ 往后的任一已访点的到访数不超过 $C\log R$。均用当时已见的记录。由 (2)(3)，在所需事件上没有任何损失。

在 $s$ 作真实时间切口。前臂用零场未归一的 $\mu^a_{x,j}$，续路连 $d\ell_s$ 中的分母给 $h_s$，按 $j$ 求和，故
$$
 \begin{aligned}
    \mathbb E_t\int_E W_s\,d\ell_s
       &\le \frac{1}{a_x h_t}
            \left(\sum_j\int_E W_s^{3/2}\,d\mu^a_{x,j}\right)^{2/3}
            \left(\sum_j\int_E h_s^3\,d\mu^a_{x,j}\right)^{1/3}.
 \end{aligned}                                                     \tag{5}
$$
这里前臂上的 $s$ 就是其切口时刻，$E$ 只要求此前还没有越过各阈值。最后一个括号不超过
$a_x h_t R^\delta h_t^2 d^{9/8}$，这是把平方权的定义接回。

第一个括号中，$W_s^{3/2}\le C W_s$。因 $F_s-F_t\ge-\kappa\log R$，改成带场前臂至多损失 $R^\kappa$。只保留前臂访问次数限制，按[三荷接回 (4)](drain.md#把两枚场端接回前臂)得
$$
 \begin{aligned}
    \sum_j\int_E W_s^{3/2}\,d\mu^a_{x,j}
      &\le C a_x R^\kappa\log R
        \sum_{j\text{ 在本档}} G(x,j)G(j,\mathbf1_{D_*\cap Q_r(x)})
                                     G(j,\mathbf1_{D_*})\\
      &\le C a_x R^{\kappa+2\delta} d^{-3/2} r^{9/8}.
 \end{aligned}                                                     \tag{6}
$$
这里全部 $G=G_{\mathbf1}$。第一、第二个因子分别至多 $C R^{\delta/8} d^{-15/8}$、$C R^{\delta/2}r^{9/8}d^{-15/8}$。最后一个因子在整档的和至多 $C R^{\delta/2} d^{9/4}$。距 $x$ 至多 $4d$ 的场端个数用 (3)，每个付 $C R^{\delta/8}d^{9/8}$；更远的场端从 $4d$ 起分档，每档半径 $l$ 给 $C R^{\delta/2} d^3 l^{-3/4}$。这里只用已见部分的 (3)。

代入 (5)，$a_x,h_t$ 都消去，得到
$$
    \mathbb E_t\int_E W_s\,d\ell_s
       \le C R^{\kappa+2\delta}
             d^{(2/3)(-3/2+9\alpha/8)+3/8}
       = C R^{\kappa+2\delta} d^{-1/32}.                           \tag{7}
$$
取 $\kappa,\delta$ 比 $\eta$ 充分小。将 (4)(7) 用[两枚场端的分拆 (3)](drain.md#改终点的非负超鞅)合并，按档用 Markov 再求和即得 (1)。

这里 (4) 要求 $\alpha>3/4$，(7) 要求 $\alpha<5/6$。两枚都远的部分仍在原续桥上使用局部平方权，近端部分只在一个 Hölder 因子上改场。本页尚未把 (3) 的 $R^\delta$ 和 (4)(6) 的似然代价降到足以覆盖所有小档。
