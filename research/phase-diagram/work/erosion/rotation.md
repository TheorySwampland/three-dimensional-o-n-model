# 齐次正场相对于真空的角差输运

研究推导，待复核。三维最近邻 XY，写 $\pi_0$ 为全格零场自由态，$\pi_h$ 为沿实轴齐次场 $h>0$ 的态。自旋写成复数，$M=M_\beta(h)$ 为磁化，
$$
  \Delta=\langle\cos(\theta_0-\theta_{e_1})\rangle_h
          -\langle\cos(\theta_0-\theta_{e_1})\rangle_0 .
$$
这里所用距离只测相邻角差的改变，一整份样本共同旋转的费用为零。

## 只用零场二点的下界

取任意两个平移不变的单位复数场 $s,z$ 的平移不变耦合，令 $v_x=z_x\bar s_x$。假设
$$
     |\mathbb E s_0\bar s_x|\le C(1+|x|_\infty)^{-p},\qquad
                 0<p<2,\qquad |\mathbb E z_0|=M .
$$
记角差的二次费用为
$$
 W=\sum_{j=1}^3\mathbb E|z_0\bar z_{e_j}-s_0\bar s_{e_j}|^2
   =\sum_{j=1}^3\mathbb E|v_0-v_{e_j}|^2 .
$$
则有
$$
             \boxed{\qquad W\ge c(C,p) M^{4/p} . \qquad}            \tag{1}
$$
取遍耦合的下确界仍成立。不必把 $s$ 选成 Gibbs 场。

证明在耦合律的 $L^2$ 上令 $U_j$ 为格子平移，$L=\sum_j(2-U_j-U_j^*)$。$L$ 为有界非负自伴。对任意 $r\ge1$，
$$
    M^2\le\langle s_0,(r^{-2}+L)^{-1}s_0\rangle
                     (r^{-2}+W).
$$
第一项是质量格林核和 $s$ 的二点的配对，至多 $C' r^{2-p}$。直接验证是写成对 $t\ge0$ 的积分。在 $e^{-tL}$ 内出现格点连续时间简单随机游走，其热核的最大值至多 $C(1+t)^{-3/2}$，由 Fourier 反演及 $2-2\cos \xi\ge 4\xi^2/\pi^2$ 得到。在 $|x|_\infty\le\sqrt t$ 内用此上界并求和，在外部直接用二点幂界，合计至多 $C'(1+t)^{-p/2}$，再乘 $e^{-t/r^2}$ 积分即得。取 $r=(2C'/M^2)^{1/p}$ 证明 (1)，必要时先把 $C'$ 增大到一。$M=0$ 时显然。

更一般地，设平移协变的 Hilbert 空间向量 $A_x,B_x$ 满足 $\|B_0\|\le1$，$|\langle A_0,B_0\rangle|\ge M$，$|\langle A_0,A_x\rangle|\le C(1+|x|_\infty)^{-p}$。则 $\sum_j\|B_0-B_{e_j}\|^2$ 满足相同下界。上段的算子证明不改。故在建立上界时，可以不要求 $B$ 来自单位角，甚至不要求相应的 $A$ 来自真实自旋。

## 对温带的判据

以 $w_\beta(h)$ 记 $\pi_0,\pi_h$ 的全部平移不变耦合上 $W$ 的下确界。用[磁化起点的严格幂](../xy/endpoint.md)中的 $1<p<3/2$。若 $\beta_\chi<a<b<\beta_c$，则对几乎每个 $\beta\in[a,b]$ 及充分小二进场有
$$
    \boxed{\qquad
      \frac{w_\beta(h)}{\Delta_\beta(h)}\ \ge\
       c_\beta\frac{h^{-(4-4/p)/3}}{\log^3(1/h)} .
       \qquad}                                                        \tag{2}
$$
分母为零时比值取无穷。事实上 $\int_a^b \Delta/(hM)\,d\beta\lesssim\log(1/h)$，且 $M^3\gtrsim h$，见[增压预算 (4)](../../../ising-to-o-n/work/lee/pressure.md#压强预算)及[横向核的逐步削弱](../../../ising-to-o-n/work/lee/transverse.md)。对二进场按 $\log^3(1/h)$ 除后求和，几乎处处 $\Delta\lesssim_\beta hM\log^3(1/h)$。故 (1) 给 (2)。特别，若在假设温带的一组正测度参数上能构造角差费用至多 $\Delta h^{-o(1)}$ 的耦合，或能构造上节末的两组向量并满足此费用界，就能排除温带。还未给出这种上界。

## 一个不均匀外场的限制

不能指望对任意图、任意非负场，普遍地以总能量增量乘固定常数控制总角差二次输运费用。取长 $n$ 的链上每键强度 $J>0$，端点 $0,n$ 各加场 $H>0$，其余点无场。令 $q=I_1(J)/I_0(J)<1$。任意耦合中对相对角 $v$ 用 Cauchy，
$$
    n\sum_{i=0}^{n-1}\mathbb E|v_{i+1}-v_i|^2
         \ge \mathbb E|v_n-v_0|^2
         \ge (\langle C_{0n}\rangle_H-q^n)^2 .
$$
因正场下通过共同鬼点的三角乘积，$\langle C_{0n}\rangle_H\ge (I_1(H)/I_0(H))^2$。另一方面两场配分比为
$$
    I_0(H)^2
      \left(1+2\sum_{m\ge1}
       \left(\frac{I_m(H)}{I_0(H)}\right)^2
                       \left(\frac{I_m(J)}{I_0(J)}\right)^n\right).
$$
对 $J$ 的对数微分得到总能量增量 $O_{H,J}(n q^{n-1})$，用 $I_m(J)\le I_1(J)$ 对所有 $m\ge1$ 以及 Bessel 导数有界即可。故两者比值至少指数增长。此障碍用了只在两端加场，没有检验齐次正场。
