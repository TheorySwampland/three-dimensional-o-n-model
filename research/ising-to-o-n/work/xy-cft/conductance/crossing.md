# 一层内的交点与两层之间的交点

**原格推导，待复核。** 在[横向响应余量](excess.md)的磁极限及场列 $q=hms^3\to0$ 下，继续用实际开迹 $\gamma$、按条数的期望 $\mathbb E_*$ 和 $D_\gamma,F_\gamma$。记另一份配对在 $i$ 的全部场端间开迹的总份额为 $R'_i$。令
$$
            G_\gamma=\frac{hm_V}{U_V}\sum_i R_{\gamma,i}R'_i.
$$
这次允许两份配对所读的场端标号重复。例如 $G_\gamma$ 中两层可同时在 $i$ 读到以相同一对标号为端点的迹。令
$$
      L_{ij}=\langle\sin2\theta_i\sin2\theta_j\rangle_h,
      \quad P_{ij}=\langle\sin2\theta_i\sin\theta_j\rangle_h,
      \quad \Theta_h=\frac{hm}{U^2}\sum_i L_{0i}.
$$
先取环面极限，必要时对轨迹项取上下极限，随后取场列。则
$$
 \boxed{\begin{aligned}
      \mathbb E_*G_\gamma&=1,\qquad
               \mathbb E_*G_\gamma D_\gamma=2+o(1),\\
      \mathbb E_*G_\gamma^2&\le \Theta_h/2,\qquad
               \mathbb E_*G_\gamma F_\gamma=\Theta_h/2+o(1).
 \end{aligned}}                                                     \tag{1}
$$
混合矩的误差是绝对小量，无须先有 $\Theta_h$ 的常数上界。进一步，
$$
      \mathbb E_* (F_\gamma-G_\gamma)^2
           \le o(1)+\frac{hm}{2U^4}\sum_{|i|_\infty>s} L_{0i}^2 .    \tag{2}
$$
故若 $\Theta_h$ 有界，(2) 的右边趋零。

## 由实色收缩得到的上界

暂取有限图并略去体积下标。给定无向重数表 $n$，两份无向配对及份额条件独立同律。物理角为 $\theta=\alpha+\delta$、$\theta'=\alpha-\delta$，第一层用 $\delta$。在另一层一枚 $\cos2\alpha_i$ 给 $R'_i$ 的条件均值，故
$$
           E\sum_\gamma R_{\gamma,i}R'_i
                     =\langle\cos2\delta_i\cos2\alpha_i\rangle=U .
$$
在给定 $n$ 的实色收缩中，$\sin2\delta_i\sin2\delta_j$ 至少给第一层同一条开迹的两次份额之和，$\cos2\alpha_i\cos2\alpha_j$ 至少给 $R'_i R'_j$。异点由[正弦收缩](excess.md#混合矩)及[带号的环](../amplitude/share.md#不同开迹和两种重叠)可知。对同点，若总开迹时间为 $R$、异迹接合为 $S$，则同迹时间平方和是 $R^2-S$。余弦平方条件积分为 $(1+E[S\mid n])/2$，由带号的环上界 $E[R^2\mid n]$，所以正弦平方也有上述下界。

由 $\sin2\delta_i\cos2\alpha_i=(\sin2\theta_i-\sin2\theta'_i)/2$，得到
$$
 \begin{aligned}
     E\sum_\gamma R_{\gamma,i} R_{\gamma,j} R'_i R'_j
             &\le L_{ij}/2,\\
     E\sum_\gamma R_{\gamma,i} R_{\gamma,j} R'_i
             &\le mP_{ij}.
 \end{aligned}                                                       \tag{3}
$$
第二行保持第二层在 $i$ 的一枚标记即可。还记 $J_{\gamma,i}=R_{\gamma,i}\sum_{\xi\ne\gamma}R_{\xi,i}$。对 $i\ne j$，
$$
      2 E\sum_\gamma J_{\gamma,i} R_{\gamma,j} R'_j
              \le\langle\sin4\delta_i\sin2\delta_j\cos2\alpha_j\rangle
              = U L_{ij}.                                           \tag{4}
$$
用[一处四腿一处两腿](excess.md#混合矩)的同一收缩，第二层在 $j$ 的一枚余弦读数非负。

## 将两份配对同时标记

取 $i\ne j$，记 $V=\langle z_i^2 z_j\rangle_h$、$W=\langle z_i^2\bar z_j\rangle_h$，这里 $V$ 暂只表示这一磁矩。再记 $H=\langle z_i^2\bar z_j^2\rangle_h$、$N=\langle z_i^2 z_j^2\rangle_h$，有 $H-N=2L_{ij}$，$W-V=2P_{ij}$。

取第一层在 $i$ 的一枚开迹标记和第二层在同点的一枚开迹标记。分别将两条迹各自的两个场端方向改成从标记向外。以第一层为和方向，第二层为差方向，物理荷为 $2i,0$。两次操作只读各自的方向与接合，权的核对同[交点分支](../antibubble/affinity.md#从有场开迹到自由幽灵点)的单段版。保留第一层在 $j$ 的份额时，用[场端往返 (1)](return.md#结论)取 $A=2i,B=0$，得
$$
   E\sum_\gamma R_{\gamma,i} R_{\gamma,j} R'_i
      \ge \tfrac12(VW/U+Um^2)-Vm
      =mP_{ij}-\frac{(Um-V)(W-Um)}{2U}.
$$
由 Ginibre 和同汇点次乘，$0\le Um-V\le P_{ij}$，且 $0\le W-Um\le2P_{ij}$。故与 (3) 的差至多 $P_{ij}^2/U$。

现改为第一层 $i$ 的两枚异迹标记、第二层 $j$ 的一枚开迹标记，方向都向外。第一层在 $j$ 处未加外腿，仍保留四条分支在 $j$ 的总时间。两层标记的总质量为 $VW$，因为物理荷是 $2i+j,2i-j$。在场端往返式取 $A=2i+j,B=-2i+j$，得到
$$
  2 E\sum_\gamma J_{\gamma,i}R_{\gamma,j}R'_j
         \ge \frac U2\left[\frac WV N + \frac VW H-2N\right]
         \ge \frac VW U L_{ij}.                                    \tag{5}
$$
末步丢去非负的 $N(W/V+V/W-2)$。因 $W\ge Um$，与 (4) 的差至多 $2P_{ij} L_{ij}/m$。

## 求和

用[正交余量中的混合矩估计](excess.md#混合矩)，$h\sum_j P_{ij}=2U$，$\sum_j P_{ij}^2=o(U^2\chi)$，故 (3) 和第一个下界给 $\mathbb E_* G_\gamma D_\gamma=2+o(1)$。同点只须用上界。对 (4) 与 (5)，取固定大 $A_0$。距离在 $A_0s$ 内的异点由 $\sum_{|j-i|\le A_0s} L_{ij}\lesssim_{A_0}s^3 b_s^2$ 可整个丢入误差 $O_{A_0}(q)$。同点的实际读数至多 $E\sum_\gamma J_{\gamma,i}=U^2$，乘回单位 $hm/U^3$ 后趋零，同点的物理项也趋零。更远时归一后的误差至多
$$
       \frac{h}{U^3}\sum_{|i-j|>A_0s}P_{ij} L_{ij}
                    \lesssim A_0^{-1},
$$
用[横向远端](../antibubble/remote.md#两个远端)的 $L_{ij}\lesssim b_s^2/A_0$。固定正场的和式均可用普通横向核的指数尾过环面极限。这证明 (1)。

最后，在[同迹两次接合 (5)](excess.md#交点量的二阶矩)中，距离大于 $s$ 时保留 $C_{ij}^{(2)}\le U^2+L_{ij}$ 而不再放大第二项。近区按原来局部矩估计，得
$$
     \mathbb E_* F_\gamma^2\le \Theta_h/2+O(q)
               +\frac{hm}{2U^4}\sum_{|i|_\infty>s} L_{0i}^2.
$$
代入 (1) 即得 (2)。若 $\Theta_h$ 有界，平方和仍按 $A_0s$ 分段，近段在所用单位内付 $O_{A_0}(q)$，外段付 $O(\Theta_h/A_0)$。特别在此附加条件下，由[同终点量的消失](alternate.md)得到 $\mathbb E_* p_\gamma G_\gamma=o(1)$。尚未证明 $\Theta_h$ 有界，也未从本页比较推出同终点量的相反估计。
