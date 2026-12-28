# 消去磁低层后，准确非磁行等于一次局部计数

**原格研究推导，待复核。** 采用 [Z98](../sixshell/octave.md#共同参数) 同一份正比例对数窗口，$\gamma=\rho/2\ge1,\ a=d^{\gamma+o(1)}$。在所选的一层实际字母上写
$$
 R\asymp d^{-\alpha},\qquad
 H_w=\mathbf1_{\{1+z_w\le d^{J_*}\}},\qquad J_*>1+\rho .
$$
$P$ 表实际联合律。选择按 Z98 进行，Ga7 的目标幂先取 $H>100(J_*+\rho+10)$。本层格胞为一，$t(r)$ 为半宽 $r$ 的原格对数时刻。$\lambda_{h,r}$ 写 [同一实际末壁 (1)](../extended/terminal.md#一张固定的远壁)在此时刻读数的行。所用全部低行可以增加有限高截止，至三的行保持指同一份，差异在末端距足够大时可按任意预定幂吸收。

## 结论

可取 $0<x'<x<\sigma/4$，令
$$
        s=R d^x,\qquad l=s d^{-x'},\qquad
                         J_l=\sum_{|w|_\infty\le l}H_w .
$$
$\sigma$ 是 Z98 的共同指数。存在固定有限高截止 $D_*>3$ 和 $\delta>0$ 使下述断言成立。设 $G$ 为真实、实对称读数，在 $s/16$ 以内，$\|G\|_\infty\le C$，并满足
$$
          |P_{\rm m}\lambda_{h,s}G|\le C d^{3\gamma/2}
                                 \qquad(h\le D_*) .                 \tag{1}
$$
则
$$
 \boxed{\begin{aligned}
     (R/s)^3 m_R\big(G(1-J_l)\big)&\le C d^{\gamma+\delta},\\
        \max_{h\le3}(R/s)^{3-h}
             |\lambda_{h,s}G-\lambda_{h,s}(G J_l)|
                                 &\le C d^{\gamma+\delta/2}.
 \end{aligned}}                                                     \tag{2}
$$
两项均允许读数依赖所选的共同原格参数。可含仅在支撑内的地方私有数，取行或作真壁预测时才积分，特别 $G J_l$ 读联合样本。第一行是整个实际列的自由壁一阶。本文允许将各半宽改固定倍数，只须留出所列严格分隔。

## 先压低不作计数的列

令 $\delta_0\in(0,1)$ 为[去尽至三各层后的衰减 (3)](../extended/terminal.md#扣尽全带后的衰减)可取的指数。先取 $x$，然后取
$$
    0<x'<\delta_0 x/20,\qquad D_* x'>4(\gamma+1),\qquad
                   0<\delta<\delta_0 x/20 .
$$
$\delta_0$ 由至三的步骤决定。高截止只用于额外的分解。对所有 $l/1000\le r\le R$，
$$
                    m_r(G)\le C d^{\gamma-\epsilon} ,              \tag{3}
$$
$\epsilon>0$ 在本文可预取 $0<\epsilon<\min(\delta/10,1/100)$。
确实至 $D_*$ 的非磁行由 [Ac15](../activation/row.md#结论) 以 $d^{\gamma-\epsilon/4}$ 控制。用 (1) 和[准确带的高截止 (2)](../extended/small.md#一组真一阶很小的初端制备)，在 $r$ 的单位各低层系数为
$$
             (s/r)^h T_h(t(s),\log(r/s))\lambda_{h,s}G .
$$
各换算及逆至多 $d^{-o(1)}$。其余付 $C(s/r)^{D_*}$，得 (3)。同样在 $R$ 的单位使用[真实交叉块](../activation/block.md#对真实列和换算的结论)，各 $T_h$ 的磁非磁块至多 $d^{\gamma-\epsilon}$。对任一至三磁检测所用的固定有界磁外测 $B$，有
$$
           |P[B G]|\le C_B d^{3\gamma/2},\qquad
      m_R\left(G-\sum_{h\le3} W_h(t(R))\lambda_{h,R}G\right)
          \le C\big((s/R)^{3+\delta_0}d^{\gamma-\epsilon}
                                            +d^{2\gamma}\big) .    \tag{4}
$$
第一式对每个非磁点用 [Ac15 的单点真一阶](../activation/row.md#结论)，另一次 $d^{\gamma-\epsilon}$ 来自其系数。第二式对 $3<h\le D_*$ 逐层使用严格能隙，可预先把 $\delta_0$ 取得比三以上最近能量差的一半还小。注意这里只在 (4) 第二行的误差上保留了半阶以外的幂。

## 增添局部计数的列

[单枚极小因子 (1)–(2)](../sixshell/octave.md#结论)与[原格概率](../closure/monomer.md#一枚的位置)给
$$
    m_{c r}(H_w)\le C_c a r^{-3},\qquad
                         P H_w\le d^{2\gamma-\epsilon}.             \tag{5}
$$
前式壁心为 $w$，$s\le r\le R$，任一固定 $c>0$，常数可依赖 $c$。后式只需原来的一份小精度，例如也可用 [C111 (8)](../closure/calibrate.md#内侧只留一枚) 的见证给 $P H_w\le C d^{3\rho/4-3\xi}$，对下文足够。

在半宽 $32l$ 处，$GJ_l$ 及其模的 $m$ 至多 $C a$。确实以 $G$ 的上确界直接去掉 $G$，再给每个 $H_w$ 用自己的 $c l$ 小壁及共同切盒。这直接适用于真角和共同私有数。故令
$$
         Y=(R/s)^3 G(1-J_l),\qquad z_h=\lambda_{h,R}Y ,
$$
则结合 (4) 与 (5)，
$$
 \begin{aligned}
      m_R\left(Y-\sum_{h\le3}W_h(t(R))z_h\right)
           &\le C d^{\gamma+\delta},\\
                |P[B Y]|&\le C_B d^{\gamma+\delta} .
 \end{aligned}                                                     \tag{6}
$$
第一行的增添部分付 $C (R/s)^3(l/R)^{3+\delta_0} a$，额外幂 $\delta_0(x-x')-3x'$ 足够。第二行只付 $C_B(R/s)^3 l^3 d^{2\gamma-\epsilon}$ 或相应的较弱概率费用。$B$ 在 (6) 中均为有界的原格外测。

## 以保正的长行检验

对每一三次正底轨道取 [Ga7](filter.md) 的几何，$F_j\in[0,1]$。本节用 [Ga8 (4)](source.md#在每枚活动的外侧停下) 的 $R_j=R K^j,\ U_j,\ \Lambda_j,\ b_j$。记 $D=\lfloor d^{-\alpha-2y}\rfloor$，$N=\lceil3y L/\log K\rceil$。$\Lambda_0$ 为 (1) 所需的轨道行，$J_D$ 定义与 $J_l$ 相同。先有
$$
       |b_N\Lambda_N(U_N G(1-J_D))|\le C d^{\gamma+3x+\delta}.
                                                                    \tag{7}
$$
给出估计。对 $k=\#\{w\in B_D:|z_w|> d^{1/10}\}$，逐值有
$$
            |1-J_D|\le 2 d^{-J_*} V_D+2\binom{k}{2}.
$$
$k\le1$ 时，若有极小权，左边为零。否则 $V_D\ge d^{J_*}(1-d^{1/10})^{|B_D|}\ge d^{J_*}/2$。$k\ge2$ 时用 $J_D\le k$。
因此舍 $G$ 的模及 $U_N$ 中的后段，用 Ga7 估计含 $V_D$ 的项，只付 $C b_N d^{H-J_*}$。两处及以上的大活动，按[见证对估计](../closure/partner.md#正向真空行给出一枚位置)，在 $R_N$ 壁收费至多 $C D^6 d^{3\rho/4}$。乘 $b_N\le K^{4N}$，用 $12y+6(\alpha+2y)+3x+\delta<\gamma/2$ 即得 (7)。$U_N$、$G$ 可与计数相关，非负上盖均在预测前使用。$\Lambda_N$ 的负部按任意高幂处理。

把 $J_D$ 换成 $J_l$。若 $l<|w|_\infty\le R/100$，则按归一行的准确递推
$$
                   b_N\Lambda_N(U_N G H_w)=\Lambda_0(G H_w).
$$
以 $r=|w|_\infty$，在原点和 $w$ 各切出 $r/100$ 的壁。由 (3)、(5)，全部这批位置的绝对费用至多
$$
              C d^{\gamma-\epsilon}a(1+\log(R/l)).
$$
若 $R/100<|w|_\infty\le D$，先把 $G$ 预测到原点 $R/1000$ 壁，$U_N$ 及 $H_w$ 均在壁外。取预测的模以后才舍 $U_N$，再给 $H_w$ 取自己的 $R/1000$ 壁。全部费用至多
$$
                   C b_N (D/R)^3 d^{\gamma-\epsilon}a .
$$
两项都可并入 (7)，故 $|\Lambda_0 Y|\le C d^{\gamma+\delta}$。在此处只有 $G$ 与小标记之间隔有严格空隙时才分别付两份壁预测。切入 $J_l$ 后从未在两者重叠时作这样的分开。

$Y$ 的上确界至多 $d^{-C}$，在 $S_R$ 作条件预测后仍然如此。对 (6) 和上段的所有轨道行用[至三全带的联合检验](test.md#同时保留三以下的各层)，即得 (2) 第一行及 $|z_h|\le C d^{\gamma+\delta}$。最后按[同一末壁的准确换算](../extended/terminal.md#一张固定的远壁)传回 $s$，各层 $T_h^{-1}$ 只付 $d^{-o(1)}$，证得第二行。
