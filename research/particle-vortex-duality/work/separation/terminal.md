# 把升温价格压到真二荷的末端包络

**研究推导，待复核。** 取[升温窗](warm.md)的量及适用范围。另固定任一 $3/2<\rho<3$，记
$$
   d_R=\max_{1\le s\le R}(s/R)^\rho b_s,\qquad
                  A_R=R^3 d_R .
$$
则该页两式在 $D$ 和指数保正右边均可将 $\Gamma_R$ 换成 $A_R$，包括有标记轨迹测度的全变差版 (1)。各窗仍使用原来的 $a_R,h_R$ 定标。$A_R\lesssim\Gamma_R$，在二荷增长纪录上两者可比。取 $\rho$ 充分靠近三时，[全格荷比幂降的末段](../../../ising-to-o-n/work/xy-cft/drift/power.md#取回所有半径)还给 $A_R\lesssim R^{-\delta}X_R$，$\delta>0$。因此同一个尺度上允许的变化对真二荷与一荷都有相对于 $1/X_R$ 的严格幂次增益，即使真二荷盒和主要来自很早的历史亦然。

## 重访换实际时间

在任意有限自由子图，$0\le J\le\beta_\chi$。令 $\mu_{uv}$ 是按真空归一的普通桥，$N_w$ 是桥在 $w$ 的访问数，含两端。$P(T)$ 是关于各点实际时间的非负系数多项式，总次数至多 $p$。有
$$
       \int N_w P(T)\,d\mu_{uv}
              \le C(p+1)\int T_w P(T)\,d\mu_{uv}.                  \tag{1}
$$
常数只依赖最大度与边强上界。采用[每次停留的时间密度](../../../ising-to-o-n/work/non-gaussianity/competition/stop.md#连续时间与改换终点)。把 $N_w=n$ 的 $P$ 积分记为 $W_n$。当 $n\ge p+2$ 时，
$$
             W_n\le \frac{C(p+1)}{n-1} W_{n-1}.
$$
事实上将 $P$ 看作至多 $p$ 个时间标记的积分。前 $p+1$ 段两次相继访问 $w$ 之间的行程中，至少一段的内部没有标记。按位置并界，删去该段，把两次 $w$ 的停留相接，一切标记留在剩余步列上。

反向作插入时，相接的那次等待时长 $s$ 给出切开的积分因子 $s$。固定剩余步列及全部实际时间后，从 $w$ 走出一步、回到 $w$ 的最后一步，各付至多 $\beta_\chi/2$，邻点各至多六种。在中间还原一条两邻点间避开 $w$ 的普通桥，包括两邻点相同时。以删段后轨迹的剩余平方半径作预算，真空比在此时间切口精确相消，所以该桥积分不超过一。给定删段后的步列及各点的总停留时间，$P$ 只看总量，$w$ 上 $n-1$ 次等待在单纯形内均匀，故 $s$ 的条件均值为 $T_w/(n-1)\le1/(n-1)$。这证明递推。乘 $n$ 求和，低项直接估计，得左边 $\le C(p+1)\sum_{n\ge1}W_n$。固定步列及其余位置的时间时，$T_w$ 的密度正比于 $T_w^{n-1}$ 乘有界比的真空配分，$P$ 不减，故条件下加乘 $T_w$ 至少保留固定比例，得 (1)。

对任意非空有限 $S$，记 $\ell=T(S)$、$\nu$ 为单圈强度，$N(D)$ 为圈在 $D$ 的离开步数。对 $k\ge1$，按 $\ell$ 取根于 $S$ 后使用 (1)，即
$$
      \int \ell^k N(D)\,d\nu
             \le C k\int \ell^k T(D)\,d\nu .                        \tag{2}
$$
有根链的访问数还多计根，方向符合。零步圈的左边为零。

## 同盒与远壳

对 $S=Q_{LR}$、$S'=Q_{(2L+2)R}$，令 $\ell'=T(S')$。有
$$
             \int(\ell')^{k+1}\,d\nu
                         \lesssim_{k,L} \Gamma_R^2 A_R^{k-1}
                                \quad(k\ge2).                       \tag{3}
$$
只须在[单圈的分格](../../../ising-to-o-n/work/xy-cft/winding/mass.md#对同一枚圈作分格)中用平滑指数 $\rho$，取充分大的偶数 $p$，使 $p(3-\rho)>3$。对两两间距 $\ge t$ 的 $p$ 个标记，按该文 $D$ 矩及[等长辅助偶极 (2)](../../../ising-to-o-n/work/xy-cft/drift/barrier.md#互离标记)证明内的角色矩估计取 $\le C_p b_{\lfloor c_p t\rfloor}^p$ 的界。该处删去两枚普通端即可，各次交换的分母仍由引入的本地普通腿权抵消，最后没有额外的一对普通端权。格距过小时上界用一。于是母盒及各子格边长 $s$ 的分离项均至多 $C_{p,B} (s^3d_s)^p$，$B$ 为分割数。分成 $O(B^3)$ 个边长 $\lesssim s/B$ 的子格时，因 $d_r/d_s\le(s/r)^\rho$，递推系数至多 $C_p B^{3-p(3-\rho)}$。固定足够大的 $B$，得到 $\int(\ell')^p d\nu\lesssim_p A_R^p$。再与二阶的 $C\Gamma_R^2$ 插值，用 $A_R\lesssim\Gamma_R$ 就得 (3)。

对 $t\ge(2L+2)R$ 的壳 $D_t$，有
$$
  \int\ell T(D_t)d\nu
    =\tfrac12\sum_{x\in S,y\in D_t}K_{\rm actual}(x-y)
                      \lesssim (t/R) A_R^2.                        \tag{4}
$$
因为[远比 (4)](warm.md#六面与步数)在第二项实际给的是 $b_t\lesssim d_R R/t$，用 Ginibre 放大到临界即可。故对任意 $p\ge2$，$k\ge2$，$m=t/R$，有
$$
 \begin{aligned}
   \int\ell^k T(D_t)d\nu
     &\le
      \left(\int\ell T(D_t)d\nu\right)^{1-1/p}
      \left(\int\ell^{1+(k-1)p}T(D_t)d\nu\right)^{1/p}\\
     &\le C_k (Cp)^{Ck}(m A_R^2)^{1-1/p}
                       \big(m^2\Gamma_R^{2+(k-1)p}\big)^{1/p}\\
     &\lesssim_k (Cp)^{Ck} m^{1+1/p} A_R\Gamma_R^k .
 \end{aligned}
$$
中间一步在第二个积分用 Cauchy，第一因子用原 $\Gamma_R$ 的[单圈高矩](../../../ising-to-o-n/work/xy-cft/winding/mass.md)，第二因子用壳上 $\Gamma_{2t}\lesssim m^2\Gamma_R$。取 $p=\lceil 2+\log M\rceil$，累加二进壳直至 $MR$，用 (2)–(3)，得到
$$
      \int (\ell/\Gamma_R)^k N(Q_{MR})\,d\nu
                 \lesssim_k (1+\log M)^{Ck} M A_R .                 \tag{5}
$$

## 回代升温窗

对普通桥，[内盒时间 (4)、(6)](../../../ising-to-o-n/work/xy-cft/drift/axial.md#各阶时间的常数)原本就用 $A_R$，远壳上一访亦直接使用 $b_t\lesssim d_R R/t$，故留盒步数的积分至多 $C M A_R$。对有标记圈，出盒部分沿用[六面根闭迹](warm.md#六面与步数)。以 (5) 直接估计留盒损失。若 $D=M^{-1}+\tau M A_R<1$，须避免让 $\log M$ 过大。可以先把实际采用的 $M$ 截至 $(\tau A_R)^{-1/2}$，这只用到可用区域的一部分。此时新的 $D$ 与原 $D$ 的关系是新值不超过原值，且新值介于 $1/M$ 与 $2/M$ 之间，故对数损失可吸收在新值的 $1+\log(1/D)$ 中。用 $x(1+\log(1/x))^{Ck}$ 在零附近递增即可换回原值。保正式只用固定足够大的 $M$，按 (5) 再对步数用 Markov，证明同前。
