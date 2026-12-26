# 只用行和经体窗串接两条磁腿

**研究推导，待复核。** 取三维零场自由 XY，$\beta_\chi$。在[任意两外腿的乘积下界](relay.md#两枚任意外腿)中，可去掉非零全格距极限，只须有体窗的普通二点上下界与行和。以下用复二点单位，有限图可以预先任意减边及削弱平方振幅 $q$。

## 一座窗

令 $Q$ 为边长 $l$ 的体窗，$f_0$ 为均匀概率。假设对某个 $g>0$ 及固定常数有
$$
  \inf_{u,v\in Q} G_\infty(u,v)\ge c g ,\qquad
  \sup_{u\in Q} G_\infty(u,f_0)\le C g,\qquad
  (G_\infty-G_q)(f_0,f_0)\le\epsilon g .
$$
取
$$
    Q'=\{u\in Q:(G_\infty-G_q)(u,f_0)\le\sqrt\epsilon g\},
        \qquad f=f_0|_{Q'}/f_0(Q').
$$
则 $f_0(Q')\ge1-\sqrt\epsilon$。对 $\epsilon$ 充分小及任意非负端权 $a,b$，
$$
     \boxed{\qquad
         G_q(a,b)\gtrsim\frac{G_q(a,f) G_q(f,b)}g .
     \qquad}                                                        \tag{1}
$$
常数只依赖 $c,C$。例如[二荷合格](margin.md#合格性所给的局部估计)的半径 $h$ 上，$l\asymp h$ 时可取
$g=g_h=h^{-3}\sum_{Q_h}G_\infty(0,x)$。无需平方行和，两个响应也可任意小。

对 $x\in Q'$ 有 $q_x\gtrsim1$，因为 $G_q(x,f_0)\le\sqrt{q_x} G_\infty(x,f_0)$。取大固定 $C_1$，令
$$
        I_x=\{z\in Q': cg/2\le G_q(x,z)\le C_1g\}.
$$
由好行条件和行和上界，各 $I_x$ 均占全窗九成以上。写 $A_z=G_q(a,z)$。先用[任意背景的一访二访 (1)](../../switch/background.md#定理)，背景取零，端点为 $x,a$。对每枚真实端标签的测度乘其两端振幅，再按 $a$ 求和，总质量为 $A_x$。$N$ 为该开迹访问到的 $I_x$ 点数，则
$$
   \int N\gtrsim g\sum_{z\in I_x} A_z,\qquad
   \int N^2\lesssim g^2 |Q|\sum_{z\in I_x} A_z .
$$
确实一访为 $G_q(x,z)A_z/q_z$。二访一项为 $G_q(x,z)G_q(z,w)A_w/(q_zq_w)$ 的固定倍数，另一项对称，故只用普通行和。Cauchy 给 $A_x\gtrsim |Q|^{-1}\sum_{z\in I_x}A_z$。对这些 $z$ 再用一次，利用 $|I_x\cap I_w|\ge0.8 |Q|$ 及核的对称性，得
$$
                 A_x\gtrsim A:=G_q(a,f)\qquad(x\in Q').
$$
同理 $B_x=G_q(b,x)\gtrsim B:=G_q(b,f)$ 于 $Q'$。

可设 $A B>0$。取
$E=\{x\in Q': A_x\le4A,\ B_x\le4B\}$，由 Markov 至少占 $Q'$ 一半。对 $a,b$ 两端作同样的开迹正混合，总质量 $G_q(a,b)$。以 $N_E$ 计到访 $E$ 的不同点数。一访和二访给
$$
      \int N_E\gtrsim |Q| A B,\qquad
      \int N_E^2\lesssim A B\sum_{x,y\in E}G_q(x,y)
                               \lesssim |Q|^2 g A B.
$$
由 Cauchy 得 (1)。所有外端振幅仅在混合的权中相乘，除法只涉及 $Q'$ 上振幅。

## 两座窗的尺度相差任意倍

记 $b_l$ 为真二荷轴值平方根。采用[历史上包络](inherit.md#传递上界)的 $\mathcal A_l,\mathcal B_l$，固定 $3/2<\rho<3$。若 $h$ 是合格半径，$U,V$ 是两座窗或单点，所有 $u\in U,v\in V$ 的距离为 $[c h,C h]$ 中的数，则以它们的概率平均测试
$$
                     J(q)=G_q(U,V)/g_h
$$
有如下两项同图速率估计。$\mathcal R_{B,q}$ 采用[大跳速率的定义](jump.md#测试)，含 $\Gamma_s=s^3 b_s$ 的分母，$s$ 是合格半径。
对某个 $\nu>0$，
$$
 \boxed{\begin{aligned}
   \mathcal R_{B,q}(J(q)-J(q-T))&\lesssim(h/s)^\nu
                             &&(h\le s),\\
   \mathcal R_{B,q}(J(q)-J(q-T))&\lesssim s/r
           &&(s\le r\le h,\quad\operatorname{dist}(B,U\cup V)\ge r).
 \end{aligned}}                                                      \tag{2}
$$
第二行只要求 $h,s$ 合格，$r$ 任意。第一行还允许 $U=V$ 是边长 $\asymp h$ 的体窗。若 $U,V$ 距 $B$ 都至少 $c h$，此时第二行也适用于同一体窗的自配并给出 $C s/h$。

事实上左侧按[时间衰减](damping.md#有场的随机削弱)等于
$$
             \frac1{2g_h\Gamma_s}
                      \sum_{z\in B}C_q(2z-U-V).
$$
第一行由[二端时间一阶式 (2)](margin.md#合格性所给的局部估计)，在本文应用中只须 $B$ 离 $U,V$ 至多 $C s$。更远时直接用[单远端上界 (1)](../../embedding/association/residence-power.md#结论)及向外衰减。第二行中 $z$ 距至少一端 $\gtrsim h$，另一端至少距 $r$。单远端上界给 $C_q(2z-U-V)\lesssim g_h\mathcal B_r$，而 $\mathcal B_r/b_s\lesssim s/r$，由[单向历史比](margin.md#合格性所给的局部估计)。这就证明 (2)。
