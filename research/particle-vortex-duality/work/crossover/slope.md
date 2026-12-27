# 用两个时间窗恢复正质量区间的原格导数

**条件定理，研究推导待复核。** 取[质量幂律](wider.md)的临界四项前提，不假设 $d<2$。设
$$
          m_R(t)=R m_{\rm ax}(\beta_c-t/T_R),\qquad y=3-d .
$$
若 $M>0$，则对正剂量紧段 $J\Subset(0,\infty)$，
$$
    \boxed{\quad
        (m_R)'_\pm(t)\ \longrightarrow\ \frac M y t^{1/y-1}
                                \quad\text{在 }J\text{ 上一致} .
        \quad}                                                      \tag{1}
$$
特别在 $\tau\downarrow0$，
$$
         \frac{-\tau m_{\rm ax}'(\beta_c-\tau)}
                    {m_{\rm ax}(\beta_c-\tau)}
                           \longrightarrow \frac1y ,
$$
允许任一单侧导数。尚未证明 $M>0$，也未从本页得到 $M=0$ 时的逐点质量导数。

证明沿[周期质量和单侧实变分](../thermal/lipschitz.md)，改变对短时间转移的估计。在两个固定本征向量之间，只改一段时间窗内部的温度，相邻两份窗之间保留真空区。这样有发散的团直径减项不会跨两份复共轭复制。再用长短两窗的组合把所有近处项精确恢复。

## 在一段时间的中部改温

下文可在任一 $0<c_0\le m_R(t)\le C_0$ 一致成立的紧区间上工作。取 $n$ 为大二幂，横截面为边长 $nR$ 的二维周期方格。写 $b=\beta_c-t/T_R$，
$$
        T(z)=T_{b-z/T_R},\qquad
        a_n(t)=R\log(\lambda_0/\lambda_1).
$$
这里 $T_b$ 是面内键各留一半的[对称转移](../../../ising-to-o-n/work/lee/spectrum.md)，$\lambda_q$ 是 $T(0)$ 在第 $q$ 荷的最大本征值。令 $\psi_q$ 为单位首态，$q=0,1$。在每个固定截面及格距，首态单重，因[层 Fourier 基的严格正性](../../../ising-to-o-n/work/lee/potential.md#零压区与一个温度判据)及紧性。于是沿实温度在当地解析。只用[有源双盖](../mass/cover.md)及[横向同号增压 (1)](../thermal/lateral.md)，有
$$
                    |a_n(t)-m_R(t)|\le C e^{-c n}.                 \tag{2}
$$
由[立方周期的真空迹 (4)](../thermal/bend.md#一个薄层的算符范数)，
$$
               1\le\operatorname{Tr}(T(0)/\lambda_0)^{nR}
                                    \le1+C e^{-cn}.                 \tag{3}
$$
此处只用实际质量上下界、临界柱上盖和双盖。特别 $T(0)/\lambda_0$ 在真空的正交补上范数至多 $e^{-c'/R}$。

给 $R$ 个转移步一张实表 $|u_j|\le1$，仅在 $R/4\le j\le3R/4$ 非零。置
$$
       B_u(z)= \lambda_0^{-R}\left(\prod_{j=1}^R T(z u_j)\right)
                                                  e^{-C_u(z)} .
$$
用 $z v_u(e)/T_R$ 表此乘积相对于原温度的实际键增量，时间键 $v_u=-u_j$，面内键取相邻两个 $-u$ 的平均，端部为零。在边长 $nR$ 的立方环面上只放一份这样的时间窗，横向均匀，令
$$
       C_u(z)= \frac{z\bar E}{T_R}\sum_e v_u(e)
                +B_R^\circ(-t\mathbf1+z v_u)-B_R^\circ(-t\mathbf1)
$$
按[团直径 (2)](local.md#只在团直径小于截断时减除)，$\bar E$ 用临界全格值。相位不变，减项是实系数多项式。

有
$$
                 \|B_u(z)\|\le C \qquad(|z|\le n^{-3}).            \tag{4}
$$
以 $(B_u(z)^*B_u(z))^{n/2}$ 的迹上盖 $\|B_u(z)\|^n$。迹中时向交替使用原窗和时间反射后的共轭窗，两份非零增量相隔至少 $R/3$，所有减项因而严格相加。所取反射也把半份的面内键正确交换。故此迹等于 (3) 的迹乘
$$
            D(-t\mathbf1+h_z)/D(-t\mathbf1),
                          \qquad \|h_z\|_\infty\le |z|,
$$
$D$ 为[大环面 (1)](large.md)的量，$h_z$ 为上述复制表。用该文 (2) 的复方向版本，对数模至多 $C n^3 |z|\log(2/|z|)\le C'\log(2n)$。取 $n$ 次根得到 (4)。

于是两个固定首态矩阵元的对数二阶差满足
$$
 \left|
     \frac{d^2}{dz^2}\Big|_{0}
          \log\frac{\langle\psi_0,B_u(z)\psi_0\rangle}
                        {\langle\psi_1,B_u(z)\psi_1\rangle}
          \right|\le C n^6 .                                      \tag{5}
$$
确实二者在零点分别为一及 $e^{-a_n(t)}\gtrsim1$，用 Cauchy 即可。对于任一首态的**单个**对数，未扣除的矩阵元二阶对数导数和 $C_u''(0)$ 之差也至多 $C n^6$。

## 时间协方差

这一节固定 $R,n,t$，一切导数只在零点取，$\psi_q$ 不随窗的参数变化。记 $A_q=T(0)|_q/\lambda_q$，$P_q$ 为该荷首态投影。定义
$$
 \begin{aligned}
      k_q(0)&=\langle\psi_q,T''\psi_q\rangle/\lambda_q
                 -\big(\langle\psi_q,T'\psi_q\rangle/\lambda_q\big)^2,\\
      \eta_q&=(1-P_q)T'\psi_q/\lambda_q,\qquad
      k_q(s)=\langle\eta_q,A_q^{s-1}\eta_q\rangle\qquad(s\ge1).
 \end{aligned}
$$
$k_q(s)$ 在 $s\ge1$ 非负、不增且可和，因 $T(0)$ 正，固定截面每个荷首态有隙。无需一荷内部谱隙的一致下界。逐位微分给
$$
      (\log\langle\psi_q,\textstyle\prod_j T(z u_j)
                                         \psi_q\rangle)''\big|_0
                   =\sum_{i,j}u_i u_j k_q(|i-j|).                 \tag{6}
$$
两次微分在不同步上时，首态部分恰由对数消去，即使相邻步共用一个时间面，此式仍按实际的半键权计算。对**齐次**的一步最大本征值 $\lambda_q(z)$，则有
$$
           (\log\lambda_q)''(0)=k_q(0)+2\sum_{s=1}^\infty k_q(s).  \tag{7}
$$
在固定荷中微分首态方程，取垂直首态的部分为 $(1-A_q)^{-1}\eta_q$，再对本征值微分一次，按几何级数即得。

令 $L=\lfloor R/8\rfloor$。有
$$
                         R\sum_{s\ge L} k_0(s)\le C n^6 .          \tag{8}
$$
在步骤中部取两份长度 $\lfloor L/8\rfloor$ 的指标窗，起点相差 $\lfloor L/2\rfloor$。置于 (6) 时用两窗之和及各单窗相减，得到两倍跨窗和。每对距离不超过 $L$，故和至少 $c L^2 k_0(L)$。另一方面按 (5) 后的单窗估计，跨窗和至多 $C n^6$ 加上两份减项的混合二阶导数。该混合项恰为零，因为不同窗的受影响键中点相距至少 $3L/8-O(1)>R/32$，超过团直径截断。故 $L^2 k_0(L)\le C n^6$。由 (3)，$k_0(L+j)\le e^{-c' j/R} k_0(L)$，得 (8)。

## 两窗的组合

以 $S_q(l)$ 表 (6) 在一个长 $l$ 的指标窗上除以 $l$，其中 $l=L$ 或 $2L$，两窗分别放在步骤中部。于是
$$
 \begin{aligned}
     S_q(l)&=k_q(0)+2\sum_{s\ge1}(1-s/l)_+ k_q(s),\\
     2 S_q(2L)-S_q(L)
           &= k_q(0)+2\sum_{s\ge1}w_L(s)k_q(s),\\
     w_L(s)&=2(1-s/(2L))_+-(1-s/L)_+ .
 \end{aligned}
$$
$w_L$ 在 $s\le L$ 恒为一，在其余处介于零和一之间。由 (5) 中减项在两荷间精确相消，
$$
       R |S_0(l)-S_1(l)|\le C n^6.
$$
用 (7) 减去两窗组合时，$s>L$ 的一荷项带负号，可丢掉，真空项用 (8)。故
$$
                       a_n''(t)\le C n^6 .                        \tag{9}
$$
全程未对 $k_q(0)$ 或近距离的 $k_q(s)$ 额外假定有界，更没有将未减的正负温度阶跃放在同一接缝。

在正质量紧段略扩大后结合 (2)、(9)，取 $n\asymp B\log(e/h)$ 的大二幂，$B$ 充分大，得到
$$
           m_R(t+h)+m_R(t-h)-2m_R(t)\le C_J h^2\log^6(e/h).
$$
由[单侧割线 (5)–(7)](../thermal/lipschitz.md#单侧导数)的证明，把各对数平方换成六次幂即可，二进误差仍可求和。故两单侧导数存在，在任意移动的正质量点收敛到可微极限的导数。按[全列质量律 (1)](wider.md)，$M>0$ 时任一正紧段都适用，得到 (1)。最后取 $R=\lfloor 1/m_{\rm ax}(\beta_c-\tau)\rfloor$ 和移动剂量 $t_R=\tau T_R\to M^{-y}$，即得原格导数结论。
