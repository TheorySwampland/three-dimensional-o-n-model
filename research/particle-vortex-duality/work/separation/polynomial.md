# 原格窄窗内增长阶数的质量矩阵

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY，$0<b<\beta_\chi$，取 $R=1/m_{\rm ax}(b)\to\infty$。记[对数积分](budget.md)为 $S_R$。本页**不要求** $S_R$ 有界，始终有 $S_R\le C\log R$。以下物理能量动量为 $(E,p)=(RH,RP)$，$p$ 用主支，$\Sigma_R$ 是[三枚单键](motion.md)的物理谱矩阵。用实函数
$$
                  s(E,p)=E^2-|p|^2.
$$
它在原格高能处不需是正的。固定 $0<\delta\le1$ 和任意有限 $A>0$。对充分大 $R$ 和所有 $0\le n\le A\log R$，有
$$
 \boxed{\quad
       \int_{2\le E\le2+\delta}
                 a(s)^*\,d\Sigma_R\,a(s)
             \ge e^{-C_\delta(n+1+S_R)}\sum_{j=0}^n |a_j|^2,
         \qquad a(s)=\sum_{j=0}^n a_j s^j,\quad a_j\in\mathbb C^3 .
       \quad}                                                            \tag{1}
$$
$C_\delta$ 不依赖 $A$，格距门槛可以依赖 $A$。没有柱条件。按[运动壳的估计](boost.md)，还能选任意固定的运动壳窗及原格纵横极化。

## 在空间切口周围同时平滑

取[原格可移动的间距 (2)–(3)](distance.md#可移动的空间间距)所用两片及局部荷。取小 $\epsilon>0$，$d=1/2-\epsilon$，$D=2+\delta$，使 $dD>1+2\epsilon$。在边长 $LR$ 的格点单位下作该页证明。空间切口用 $\chi((x/R-y)/L)$，$\chi$ 固定，$y$ 为物理平移。对 $|y|\le c_\epsilon L$ 的所有平移，在 $|t|\le dL$ 仍有[局部荷恒等式 (1)](causality.md#真空交换子)。确实可让梯度和两片之间的各个间隙在作这些平移前留 $\epsilon L/4$ 以上的额外宽度。交换子右端不依赖 $t,y$，主项实部至少 $c_\epsilon e^{-(1+\epsilon)L}$，误差为 $O(R^{-\infty})$。这里和下文要求 $L_0\le L\le C_0\log R$，每个固定 $C_0$ 均可。

先取次数为 $n$ 的实多项式
$$
                 P(s)=\prod_{j=1}^n (1-s/s_j),\qquad
                            1\le s_j\le D^2.
$$
取实偶非负光滑概率窗 $v(t),k(y)$，各支在单位球内。取[高能的移动卷积](budget.md#一组移动时间窗) $v_R$，支撑半宽 $a_R\le C(1+S_R)$，$\int|\widehat v_R|^2d\sigma_R\le C$，因法向谱在二以下为空。取
$$
 \begin{aligned}
           U&=dL-a_R-2n-2>0,\\
        \widehat g(E)&=\widehat v_R(E)\widehat v(E)^{2n}
                   \frac{\cos(U\sqrt{E^2-D^2})}{\cosh(UD)},\\
          K&=k^{*(2n+1)} .
 \end{aligned}
$$
余弦比是支在 $[-U,U]$ 的实偶概率测度的 Fourier 变换，见[原格窄能窗](distance.md#原格窄能窗)的波方程迭代，初值也可取原点质量。设 $2n+1\le c_\epsilon L$，用下式在 $t,y$ 上积分交换子，
$$
             h(t,y)=P(-\partial_t^2+\Delta_y)\,[g(t)K(y)] .
$$
其积分一，且 $\|h\|_1\le C^{n+1}$。每个方向的一阶微分都可给卷积中单独的一份固定窗，总共至多 $2n$ 个微分，系数绝对和至多 $4^n$。故原格误差仍快于任意幂。

## 不把离散 Fourier 变换当作连续变换

令 $\Gamma_R$ 为 $\Sigma_R$ 的法向对角元。沿[真空端的荷乘子](front.md#取空间分隔的两片)作 Cauchy 估计。其能差截止、格步补偿及高斯合乘有界。对平移平滑，空间因子是
$$
      R^{-2}\sum_{x\in\mathbb Z^2}
              \chi((x/R-y)/L)e^{i p\cdot x/R}.
$$
由 Poisson 公式，连同 $h$ 的积分一起变成
$$
              L^2\widehat g(E)
               \sum_{q\in p+2\pi R\mathbb Z^2}
                  \widehat\chi(Lq)\widehat K(q)P(E^2-|q|^2).
$$
Fourier 正负号选正，换能量符号无影响。所有项都有
$$
          |\widehat g(E)\widehat K(q)P(E^2-|q|^2)|
                        \le C^{n+1}
$$
于实频率，直接由 $\|h\|_1$。故 $q\ne p$ 的总和除 $L^2$ 外至多 $C_N C^{n+1} R^{-N}$，任意固定 $N$ 均可。$\Gamma_R$ 总质量至多 $C R^4$，混叠项在真空范数中仍可删去。这一步避免用依赖 $n$ 的高阶 Riemann 误差。

于是
$$
       c_\epsilon e^{-(1+\epsilon)L}\le
          C_\epsilon L^2
             \left(\int|\widehat g(E)P(s)|^2d\Gamma_R\right)^{1/2}
                          +O(R^{-\infty}).                               \tag{2}
$$
在 $E\ge D$，由[原格全谱锥](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界) $|p|\le C E$，故 $|\widehat v(E)|^{2n}|P(s)|\le C^n$。这部分对右侧主项的贡献至多
$$
                   L^2 C_\epsilon^{n+1}e^{-UD}.
$$
取 $L=C'_\delta(n+1+S_R)$，先令 $C'_\delta$ 充分大以保证前面所有支撑条件，再用 $dD>1+2\epsilon$ 使上式至多左侧的四分之一。$L$ 仍处于允许范围。低能段只用 $|\widehat g|\le1$。由于左侧有固定负幂下界，(2) 给出
$$
            \int_{2\le E\le D}|P(s)|^2d\Gamma_R
                              \ge e^{-C_\delta(n+1+S_R)} .                \tag{3}
$$

## 正交多项式及极化

在 $E\le D$ 上由[保留质量的谱锥](../thermal/cone.md)，充分大 $R$ 时有 $1\le s\le D^2$。因此按 $s$ 推前的 $\Gamma_R$ 至少有 $n+1$ 个支撑点，否则以这些点作全部根会违反 (3)。到 $n$ 次为止把正交多项式在零点归一到一，各根在 $[1,D^2]$ 中，故在 (3) 的范围内，系数绝对和至多 $2^n$。按[正交基的系数估计](aperture.md#从指定根到全矩阵)得法向 (1)。

每个标量多项式 $a$ 给出的权 $|a(s)|^2$ 在空间反射和换轴下不变。[法切向的向量恒等式](../../../ising-to-o-n/work/infrared/normal.md#转移空间上的恒等式)于是给各切向分量的同一下界到固定倍数。对三个不同的多项式，按[静止矩阵的居中](../bound/polar.md#固定系数的静止矩阵)把切向键 $A_i$ 换为 $(1+S_i^{-1})A_i/2$，$S_i$ 是一步空间平移。所乘权在各自的奇偶子空间内不变，三项正交。居中误差至多各项原范数乘 $C_D/R$，故原组合的平方范数至少为各自平方范数和的一半。得 (1)。
