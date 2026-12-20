# 正边界磁化的温区递推

取三维最近邻单位圆铁磁。记 $W_L(\beta)$ 为 $Q_L=[-L,L]^3$ 内部无场、外角全固定为零时的原点磁化，$M_\beta(h)$ 为全格自由极限加齐次纵场 $h$ 的磁化。以下结论只在 $\beta<\beta_m$ 陈述，不假设 $\beta_\chi<\beta_m$。证明待复核。

## 结论

对每个 $0<\beta<\beta_m$，
$$
 \boxed{\qquad
      \sum_{k\ge1}2^{3k/4} W_{2^k}(\beta)^2<\infty,\qquad
      W_L(\beta)=o_\beta\!\left(L^{-3/8}\log^{-1/2}(2L)\right).
        \qquad}                                                      \tag{1}
$$
若在某个 $b>\beta$ 有 $b<\beta_m$ 且 $G_b(r e_1)\lesssim r^{-p}$，$1\le p\le2$，则还得
$$
                            W_L(\beta)\lesssim L^{-3p/8}.             \tag{2}
$$
这些只是上界，尚未把 $W_L$ 控制到同尺度普通二点的平方根。

## 由两组场取得递推

固定 $0<a<b<\beta_m$。以下 $a\le s<t\le b$，$d=t-s$。对充分大的二进 $L$，有
$$
  \boxed{\quad
    W_L(s)\le M_b(h)+ C d^{-1/2} L^{-3/2}W_{L/32}(t)^2/h
                       \qquad (h>0).
   \quad}                                                            \tag{3}
$$
在 $Q_{L/2}$ 上取自由内边强度 $s$。外边接到角零，等同在边界内点 $i$ 加 $v_i$，其值为 $s$ 乘离开该盒的邻边数。再于 $Q_{L/8}$ 加 $u=h\mathbf1_{Q_{L/8}}$。令 $P(f)$ 为此自由图加场 $f$ 的对数配分增量。因为 $Q_{L/2}\subset i+Q_L$ 对每个 $i\in Q_{L/8}$ 成立，端点外钉的单调性及凸性给出
$$
   |Q_{L/8}|hW_L(s)\le P(u+v)-P(v),\qquad
   P(u)\le |Q_{L/8}|h M_b(h).
$$
端点外钉的单调性可在含两盒的大图中把待固定点用递增同向场钉住，应用 Ginibre。第二式只需增大普通边并补全齐次场。

由[正交旋转的混合压强 (1)](../../lee/phase/angle.md)，
$$
 P(u+v)-P(u)-P(v)\le 2\log(2)T_s,\qquad
 T_s=\sum_{i,j}u_i v_j\langle Y_iY_j\rangle_{s,u+v}.
$$
决定幂次的是[单边温度响应的两场比较](../../infrared/sharpness/voltage.md#一种温区比较)。普通边强在 $[s,t]$ 变化，始终保持 $u,v$ 不变。对 $u$ 支撑上为一、$v$ 支撑上为零的任意 $\phi$，有
$$
 T_s\le\frac{t}{\sqrt{2\log(t/s)}}
       \sum_{i\sim j} m_i(t)m_j(t)|\phi_i-\phi_j|^{3/2},
 \qquad m_i(t)=\langle X_i\rangle_{t,u+v}.
$$
取 $\phi$ 只在最大范数半径 $L/4$ 与 $3L/8$ 之间线性过渡。一阶差至多 $8/L$，涉及两端点距两种场的支撑均大于 $L/32$。在各自中心的无场小盒外全钉零角，只会放大这里的磁化。故
$$
                   T_s\le C d^{-1/2}L^{3/2}W_{L/32}(t)^2.
$$
上述各式合用即得 (3)。相同的 $T_s$ 界也适用于这两个区域内任意非负强度、内部普通边不变的两组场，常数无需依赖场强。

## 对所有尺度求和

写 $V_L(s)=L^{3/4}W_L(s)^2$，$f(h)=[M_b(h)^5/h]^{1/2}$。由[齐次场的五次方界](../field.md#结论)，
$$
           \sum_{j\ge1} f(2^{-j})<\infty,\qquad
           f(h)=o(1/\log(1/h)) \quad(h\downarrow0).
$$
补入 $j\le0$ 也可和，因为 $M_b\le1$。对任意 $h_{2L}\le 2^{-3/2}h_L$ 的正序列，有 $\sum_L f(h_L)\le C_b$，这里及以下 $L$ 只在二进数上求和。用每个二进场区间至多落入两个值、$M_b$ 的单调性即可。

固定常数 $0<\lambda<1/4$。若 $V_L(s)>\lambda V_{L/32}(t)$，则 $W_{L/32}(t)\le C_\lambda W_L(s)$。对**全部** $L$ 定义
$$
                   h_L=C'_\lambda d^{-1/2} L^{-3/2} W_L(s) .
$$
它满足前述几何下降，因为 $W_L(s)$ 随半径不增。在刚才的不等式成立时，于 (3) 取此场，$C'_\lambda$ 充分大使第二项至多 $W_L(s)/2$，于是 $M_b(h_L)\ge W_L(s)/2$。因此无论哪一种情形，都有
$$
                 V_L(s)\le\lambda V_{L/32}(t)
                          +C_\lambda d^{-1/4} f(h_L).                \tag{4}
$$
取 $s_n=b-(b-a)2^{-n}$。在 (4) 取 $(s,t)=(s_n,s_{n+1})$，对 $1\le L\le 2^N$ 求和，固定的小尺度用常数吸收。记该有限和为 $U_N(s_n)$，便有
$$
              U_N(s_n)\le\lambda U_N(s_{n+1})+C\,2^{n/4}.
$$
先固定 $N$ 迭代，无论 $s_n$ 如何都可用 $W_L\le1$ 控制末项。几何求和后对 $N$ 一致，故 (1) 的第一项成立。

对第二项逐尺度迭代 (4)。初始取 $L=2^k$。头 $\lfloor k/10\rfloor$ 步中半径至少 $2^{k/2}$，场强至多 $C2^{k/20-3k/4}$。故 $f(h_L)=o(1/k)$ 在这些步上一致成立。乘 $\lambda^n C 2^{n/4}$ 求和仍为 $o(1/k)$。末项不超过 $\lambda^{\lfloor k/10\rfloor}\sup_N U_N(b)$，已证第一项可在稍大温区用到 $b$，故这也是 $o(1/k)$。于是 $V_{2^k}(a)=o(1/k)$，用单调性填充非二进半径。

最后在 (2) 的幂次假设下，先把 $b$ 略向左移，使[齐次场的幂次推论 (6)](../field.md#有幂次输入时)给出 $M_b(h)\le C h^{p/(p+4)}$，也适用于 $h\ge1$。在 (3) 优化 $h$，得到
$$
 W_L(s)\le C\left[d^{-1/2} L^{-3/2} W_{L/32}(t)^2\right]^{p/(2p+4)} .
$$
令 $B_L(s)=L^{3p/8} W_L(s)$，半径的幂次恰好抵消。沿同一温度列迭代，有
$\log^+ B_L(s_n)\le C(1+n)+[p/(p+2)]\log^+ B_{L/32}(s_{n+1})$。到固定小半径为止求和即得 (2)。

## 任意削弱的盒外增量

设只在 $Q_L$ 内保留任意一组不超过 $\beta$ 的非负内耦合，比较自由盒与再接入外部的任意零场铁磁图。假设所有接出边都从盒边界离开，内自旋之间没有额外非局部耦合。对任意 $i,j\in Q_{L/2}$，
$$
   0\le \langle C_{i-j}\rangle_{\rm ext}
                -\langle C_{i-j}\rangle_{\rm in}
                     \le 2 W_{\lfloor L/4\rfloor}(\beta)^2 .          \tag{5}
$$
Ginibre 给下界及把盒边界的最外层直接钉为零角的上界。用同向非负场逼近这层钉扎。横向二点随场下降，且
$$
 \langle C_{i-j}\rangle
            =2\langle Y_iY_j\rangle+\langle z_i z_j\rangle,\qquad
       \langle z_i z_j\rangle\le 2\langle X_i\rangle\langle X_j\rangle
$$
由[横向比较](../../lee/response.md)及[同号配对](../../switch/identity.md)得到，后一式把场连到共同鬼点。两处磁化均不超过以该点为中心支在深处的齐向小盒磁化，即得 (5)。此处盒内原有边均限最近邻，允许删边。特别在 (1) 的范围内，右侧为 $o_\beta(L^{-3/4}/\log L)$。
