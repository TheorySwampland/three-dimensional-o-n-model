# 只测真空法向二点，就能识别两倍真实质量的流阈值

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY，$0<b_R<\beta_\chi$，
$$
             Rm_{\rm ax}(b_R)\longrightarrow\mu,\qquad
                              0<\mu_0\le\mu\le\mu_1<\infty .
$$
不要求任何柱界，也不要求磁归一、带荷端可见、周期正弦模或流的高阶矩。记时间方向为 $0$，$j_0=b_R\sin\nabla_0\theta$，采用真实温度下格点正转移 $T=e^{-H}$。以 $B_t$ 表[一份跨层键](../thermal/band.md#输入和格点结论)，$B_t^*=-B_t$。置
$$
    N_R(n)=-E[j_0(0)j_0(ne_0)],\qquad
    \sigma_R(dE)=R^4\|\mathbf 1_{dE}(RH)B_t\Omega\|^2 .
$$
于是 $R^4 N_R(n)=\int e^{-(n-1)E/R}\,d\sigma_R(E)$。本页以[原格两片局部荷](causality.md)代替对任意两外态的点流算子界。

## 结论

第一种输入只需以下任一项。

* 同一枚光滑紧支实有旋窗 $h$ 在两个倍率下有[方差差上界 (6)](../current/subtraction.md#只读同一窗的两个倍率)，即对某个 $s>1$，
  $$
          \limsup_R\left(s\,\mathbb E_0 I_R(h_s)^2
                                 -\mathbb E_0 I_R(h)^2\right)<\infty,
               \qquad h_s(x)=s^{-1}h(x/s).
  $$
  $\mathbb E_0$ 指当温真空整数净流。这允许原始方差发散。特别也可给[一枚有旋窗的原始方差上界](../match/pair.md#一个窗读出尺度)。
* 更一般，可只给下文的法向谱尾上界和一份[离点 Yukawa 表示](../current/subtraction.md#收敛和一次减除)，记其正质量测度为 $\rho$。这里只需离点核和各固定物理距离的收敛。

则任一这样的二点极限都有
$$
            \boxed{\qquad \inf\operatorname{supp}\rho=2\mu .\qquad} \tag{1}
$$
两种单键的正时间分离谱下端也都等于 $2\mu$。更精确的阈宽和[全部质量多项式](aperture.md)另述。

甚至只要求某个 $0<\alpha<1$ 有
$$
      \boxed{\qquad \sigma_R([0,U])\le C e^{C U^\alpha}
                                  \qquad (U\ge1).\qquad}             \tag{2}
$$
则每个有限能量模糊聚点 $\sigma$ 满足
$$
       \inf\operatorname{supp}\sigma=2\mu,\qquad
       \sigma([2\mu,2\mu+\delta])\ge
               \exp[-C'(1+\delta^{-1/2}\log(e/\delta))]
                                \quad(0<\delta\le1).                 \tag{3}
$$
这里不加离点 Yukawa 表示。只用当温法向二点，对应的格点积分条件例如
$$
       R^4N_R(n)\le C\exp(C(R/n)^D)\qquad(1\le n\le R)
$$
中任意固定 $D>0$ 就够。确实在 $\sigma_R([0,U])\le e^{(n-1)U/R}R^4N_R(n)$ 取 $n\asymp R U^{-1/(1+D)}$，小于一步时用 $n=1$。由[两动量差 (1)–(2)](../current/difference.md#结论)，两倍率方差输入时 $R d(R)$ 有界且 $d(l)\lesssim(R/l)^4 d(R)$，故有更好的 $\sigma_R([0,U])\le C(1+U)^7$。全文的 $C'$ 可只依赖两质量界和 (2) 的常数。

## 取空间分隔的两片

按[时间零片的横向下界 (1)](transverse.md#两根轴保留同一份质量投影)固定充分小的 $\delta_0$，选有界角片 $A,B$，空间中心在原点和 $L e_1$，取整如该页。这里 $L$ 任意大但固定，$\|A\|,\|B\|\le K$，$K$ 与 $L$ 无关。取实光滑紧支平面函数 $\chi_L$，在第一片附近为一、第二片附近为零。沿第一轴在 $[-L,L/2-1]$ 为一，在 $[-2L,L/2+1]$ 之外为零，沿第二轴再乘一份在 $[-L,L]$ 为一、$[-2L,2L]$ 外为零的截断。各因子模至多一。$\operatorname{supp}\nabla\chi_L$ 的每一点在某坐标上距两片均至少 $L/2-2$。故[真空局部荷 (1)](causality.md#真空交换子)可用于 $|t|\le L/2-3$，必要时先把 $L$ 门槛提高，保证原格小时间的支撑比例。

对支在此开时间段的实偶光滑 $g$，要求 $\int g=1$ 且 $|\widehat g(E)|\le C_g e^{-c_g |E|^{\alpha'}}$，$\alpha<\alpha'<1$。把该页 (1) 按 $g(t)$ 积分，取真空 Cauchy，把交换子的两个次序都按 $K^2$ 乘**一端真空的荷范数**来估计。由于两片配对有横向下界，得到
$$
      c\,e^{-\mu L}/L
           \le C L^2
                \left(\int |\widehat g(E)|^2\,d\sigma(E)\right)^{1/2}.
                                                                    \tag{4}
$$
具体地，[原格局部荷 (1)](../thermal/discrete.md#结论与谱约定)作用于真空时，相对 $-\mathrm i B_t\Omega$ 的因子为
$$
      \frac{1+e^{E/R}}2\,\psi(E/R)\,
              \widehat g(E)e^{-a_t^2 E^2/2}
                 \sum_{x\in\mathbb Z^2}\chi_L(x/R)e^{\mathrm i p\cdot x/R}.
$$
$E,p$ 为物理能量、动量。原格能差截止 $\psi$ 支在小固定格点频带，第一因子有界且在有界物理能带趋一，$a_t\to0$ 为局部荷的时间平滑宽度。空间因子的模至多 $C L^2 R^2$，$R^2$ 由 $\sigma_R$ 的单位抵消。由 (2) 可去任意高能尾，把上述上盖传给模糊极限。没有在读数中使用流的两端带间估计。

## 固定时间宽度的余弦

取一份支在 $(-1,1)$、实偶非负、积分一的光滑窗 $v$，$|\widehat v(E)|\le C e^{-c |E|^{\alpha'}}$，由[紧频窗的无穷卷积](../thermal/commutator.md#乘子和辅助波方程)取 Fourier 对偶。固定 $0<\delta\le1$，置
$$
            D=2\mu+\delta,\qquad
            U=L/2-5,\qquad
            \widehat g(E)=\widehat v(E)
               \frac{\cos(U\sqrt{E^2-D^2})}{\cosh(UD)} .
$$
这是 (4) 所需的时间窗。余弦由整幂级数定义，作为时间 Fourier 乘子是方程 $w_{uu}=\partial_t^2w+D^2 w$ 在 $u=U$ 的位移解，初值 $v$、速度零。有限传播速度一给出支撑在 $[-U-1,U+1]$，零频值为一。实频率 $E\ge D$ 乘子模至多 $2e^{-UD}$，在 $2\mu\le E\le D$ 至多 $2 e^{-UD+U\sqrt{D^2-4\mu^2}}$。

由[原格反号偶部](../mass/threshold.md#谱的下限)，每份聚点的能量都至少是 $2\mu$。代回 (4)，用 (2) 支付 $\widehat v$，得到
$$
  c\ \le\
     C L^3 e^{-\delta L/2}
      \left(1+ e^{C L\sqrt\delta}
                         \sqrt{\sigma([2\mu,D])}\right).
$$
取 $L=C_1\delta^{-1}\log(e/\delta)$，$C_1$ 固定充分大，括号第一项不足左边一半，于是有 (3)。本式对每个 $\delta$ 先作格距极限。若要在原格读取，则对任何固定 $0<\epsilon<1$，
$$
   \liminf_R R^4
       \|\mathbf1_{[2m_{\rm ax}(b_R),\,2m_{\rm ax}(b_R)+\epsilon/R]}(H)
                          B_t\Omega\|^2>0
$$
由 (3) 取 $\delta=\epsilon/2$ 和原格真隙即可。

## 有质量表示时

按[轴向正谱 (5)](../thermal/band.md#只给一枚非梯度窗的方差)，法向和切向的密度分别为
$$
       \frac1{4\pi}\int_{[0,E]}(E^2-M^2)\,d\rho(M),\qquad
       \frac1{8\pi}\int_{[0,E]}(E^2+M^2)\,d\rho(M).
$$
这个换元只用离点 Yukawa 核在正时间的绝对收敛。即使有二次、四次接触，公式不变。法向 (3) 于是给 (1)，切向亦有同一下端。若 $\rho$ 在紧段上有重数或紧靠端点存在原子，单独 (3) 没有排除它们。
