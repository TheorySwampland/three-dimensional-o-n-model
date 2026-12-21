# 有质量分支的静态高斯分量与有限历史预测公式

**研究稿，待复核。** 采用[有限时间预测](slab.md)的三维临界自由 XY、W、$R,X_R,P,L_l$。最初的三维极限谱若为 $a/(|p|_2^2+m^2)$，$a,m>0$，写 $H_*=a/(2m)$。固定 $0<\varepsilon\le1$，调整该文的横频选择，使
$$
      H_R(s_R,s_R)=(1+\varepsilon)H_*,\qquad S=1/s_R .
$$
同一证明给 $S/R\to\infty$，该文 (1) 的上界可取与 $\varepsilon$ 无关的常数。格点盒半径按取整理解。全篇先固定 $\varepsilon$ 再取尺度极限，允许所取子列依赖 $\varepsilon$。

## 公式

对 $b,A,b_n,f_v,U$ 使用[原文 (2)](slab.md)。写
$$
       X(t)=\sqrt{R/X_R}\sum_v f_v z_{\lfloor Rt\rfloor,v},
       \qquad \alpha=\frac{\int b(t)e^{-mt}dt}{\int b(t)dt}.
$$
$X(t)$ 是读数，与二点和 $X_R$ 以括号和下标区分。可再取子列使存在一个非负可测偶函数 $d(\xi)$，满足
$$
 \begin{aligned}
      0\le d(\xi)&\le C\varepsilon \max(1,|\xi|_\infty^{-1})
                                             &&\text{几乎处处},\\
      d(\xi)&\ge\varepsilon H_*               &&(\xi\in[1/2,1]^2).
 \end{aligned}                                                       \tag{1}
$$
这时 $X(t)$ 和 $PU$ 的有限维联合律趋于
$$
              X(t)\ \longrightarrow\ Z(t)+C_A,\qquad
                  PU\ \longrightarrow\ \alpha Z(0)+C_A ,            \tag{2}
$$
其中 $Z$ 为中心圆复平稳 Ornstein–Uhlenbeck 过程，协方差 $H_*\|A\|_2^2 e^{-m|t-s|}$。$C_A$ 为独立中心圆复高斯，方差为 $\int|\widehat A(\xi)|^2d(\xi)d\xi/(2\pi)^2$。对不同横向测试有相同的联合公式，协方差用极化取得。这里 $C_A$ 在宏观时间上是随机常数。

更精确地，当 $l=l_R$ 满足 $l/R\to T\in[0,\infty)$ 时，
$$
 \boxed{\qquad
  \lim_R \|(P-L_l)U\|_2^2=
    (1-\alpha)^2\int_{\mathbb R^2}
      |\widehat A(\xi)|^2
       \frac{H_*\,d(\xi)}{H_*+(1+mT/2)d(\xi)}
                                      \frac{d\xi}{(2\pi)^2} .
             \qquad}                                                 \tag{3}
$$
特别地，该极限与 $(\varepsilon^{-1}+1+T)^{-1}$ 可比，常数与 $\varepsilon,T$ 无关。若 $l/R\to\infty$，左侧为零，直接由单调性和 (3) 得到。$L_l$ 使用完整的微观自旋线性空间，故有限维分布收敛自身不足以得到 (3)。

## 控制额外的平面质量

沿用[逐横频的转移谱](slab.md#逐横频的转移谱)的 $F,C_j(k),\nu_{R,k},H_R(k)$。首先由坐标谱比值界及[原文 (10)](slab.md#控制横向面积)，在开象限内沿子列局部一致地有
$$
                        H_R(\xi/S)\to h(\xi).
$$
定义 $d=h-H_*$。$|\omega|R\ge\delta$ 在 $H_R$ 中的积分，固定 $\delta>0$ 后趋于
$$
       H_*^\delta=\int_{|x|\ge\delta}\frac a{x^2+m^2}\frac{dx}{2\pi},
$$
与 $\xi$ 无关。用的是轴谱夹逼与[原文 (6)](slab.md)。所以 $d\ge0$。又由逐坐标单调性在 $[1/2,1]^2$ 有 (1) 的下界。

为得上界，令 $q=|k|_\infty$。对 $s_R<\delta/R$，轴谱下界及固定倍率比较给
$$
 s_R F(s_R)+\int_{s_R}^{\delta/R}F(v)\,dv
      \le C\int_0^{\delta/R}\!\big(1+\widehat G(\omega,s_R,s_R)\big)d\omega .
$$
事实上下界是 $F(\omega+2s_R)-C$，分别在 $[0,s_R]$ 和 $[s_R,\delta/R]$ 用 $F(3s_R)$ 与 $F(3\omega)$。另一方面由 $\widehat G(\omega,k)\le F(\max(\omega,q))$ 及 $F(v)\le C(s_R/v)^2 F(s_R)$（$0<v\le s_R$），
$$
 \int_0^{\delta/R}\widehat G(\omega,k)d\omega
  \le C\max(1,s_R/q)
          \left(s_R F(s_R)+\int_{s_R}^{\delta/R}F(v)\,dv\right).
$$
取 $k=\xi/S$，乘 $R/X_R$ 并取极限，得
$$
    h(\xi)-H_*^\delta
     \le C\max(1,|\xi|_\infty^{-1})\big((1+\varepsilon)H_*-H_*^\delta\big).
$$
送 $\delta\downarrow0$ 即得 (1)。又由[原文 (9)](slab.md#两个保持正质量的谱带)的带相位差证明，在开象限中有
$$
             \nu_{R,\xi/S}\Longrightarrow
                         H_*\delta_{e^{-m}}+d(\xi)\delta_1.           \tag{4}
$$
取等价的几乎处处代表即可。沿所取的可数个 $R$ 同时排除零测集。

固定 $K<\infty$，有以下实空间结论，
$$
 \boxed{\qquad
      \lim_{L\to\infty}\limsup_R
        \frac R{X_R}\sum_{LR<|v|_\infty\le KS}G(0,v)
                                                 \le C_K\varepsilon .
        \qquad}                                                      \tag{5}
$$
取非负非零 $A_0\in C_c^\infty(\mathbb R^2)$ 使自相关 $w(u)=\int A_0(v) A_0(v+u)dv$ 在 $|u|_\infty\le K$ 上有正下界。$w_S(v)=S^{-2}\sum_y A_0(y/S) A_0((y+v)/S)$ 一致趋近 $w(v/S)$。由横向 Fourier 变换，
$$
 \frac R{X_R}\sum_v w_S(v)G(0,v)
       \ \longrightarrow\
       H_*w(0)+\int |\widehat A_0(\xi)|^2 d(\xi)\frac{d\xi}{(2\pi)^2}.
$$
在 $\xi=Sk$ 变量下，格点 Fourier 和除以 $S$ 被 $C_N(1+|\xi|)^{-N}$ 支配，可用分部求和，故[原文 (10)](slab.md)足以支配。末项由 (1) 给出 $O_K(\varepsilon)$。在尺度 $R$ 上，同样的平面二点测度
$$
                  \frac R{X_R}\sum_v G(0,v)\delta_{v/R}
$$
在紧集上弱收敛到密度 $a e^{-m|u|_2}/(4\pi |u|_2)$，总质量 $H_*$。确实用 $\xi=Rk$ 和[原文 (7)](slab.md)的 $j=0$，得到乘子 $a/(2\sqrt{m^2+|\xi|_2^2})$，仍由 (10) 的 $C\max(1,|\xi|_\infty^{-1})$ 支配。也可将三维 Yukawa 核的时间置零得此公式。故在 $|v|_\infty\le LR$ 上，先取 $R$ 再放大 $L$，加权和已贡献 $H_*w(0)$。由非负性得到 (5)。

## 预测极限的求解

用[转移矩阵 (12)](slab.md#有限过去的线性代价)，在每个 $k$ 上除去公共系数 $\sqrt{R/X_R}\,\widehat f(k)$。单位系数时所求误差为
$$
 E_R(k)=\inf_{c\in\mathbb C^{l+1}}\int
     (b_R(u)e_0-c)^* B_l(u)(b_R(u)e_0-c)\,d\nu_{R,k}(v),
 \qquad v=u^R ,
$$
其中 $b_R(u)=\sum b_n u^n$，$B_l(u)_{ij}=u^{|i-j|}$。于是整体误差等于 $\int |\widehat f(k)|^2 E_R(k)\,dk/(2\pi)^2$。下界由逐频取下确界直接成立。上界可在每个固定的 $R,l$，从包含零的有限有理系数表中逐点选最优向量，然后增大此表。这些有界可测系数乘公共因子后可用三角多项式在权 $1+C_0(k)$ 下二阶逼近，费用用 $B_l(u)\le(l+1)I$ 控制。故横向有限支撑的真实线性组合已经给出同一下确界。

令 $k=\xi/S$，$I_T=1+mT/2$。由[逆矩阵公式](slab.md#有限过去的线性代价)，每个 $c$ 的二次型至少为
$$
       \frac{|b_R(u)-\sum_j c_j|^2}{1+l(1-u)/(1+u)} .
$$
$u=v^{1/R}$ 时，$v$ 离零的紧区间上分母一致趋于 $1-\tfrac12 T\log v$，$b_R(u)$ 一致趋于 $\int b(t)v^t dt/\int b(t)dt$。对 $\sum c_j$ 可限制在 $[0,1]$ 内取下确界，因投影至该区间只会降低上式。故由 (4)，
$$
   \liminf E_R(\xi/S)\ge
       \min_{x\in[0,1]}
         \left\{\frac{H_*}{I_T}|\alpha-x|^2+d(\xi)|1-x|^2\right\}.
                                                                    \tag{6}
$$
这里可先丢去零附近的积分，极限测度不在此处带质量。

反过来以 $x$ 为右侧极小点，取
$$
   c=\alpha e_0+(x-\alpha)w_R,\qquad
   w_R=\frac{B_l(e^{-m/R})^{-1}\mathbf 1}
                     {\mathbf 1^* B_l(e^{-m/R})^{-1}\mathbf 1}.
$$
$w_R$ 的元素非负且和为一，由三对角逆矩阵或 $l=0$ 的标量式即可。于是被积二次型作为 $v$ 的函数一致有界，在 $v$ 离零的紧区间等度连续，因 $|i-j|/R$ 一致有界。在 $v=e^{-m}$ 处，$b_R(u)\to\alpha$，$w_R^*B_l(u)w_R\to1/I_T$。在 $v=1$ 处只读总和 $x$。所以 (6) 取等。用 $E_R(k)\le H_R(k)$ 对横频积分作支配收敛，计算极小值即得 (3)。比较的下界用 $[1/2,1]^2$ 上的谱质量及 $\widehat A$ 的实解析性，上界分别用 (1) 和 $H_*/I_T$。

## 把静态分量写成自旋读数

由 (4) 及同一支配，$X(t),X(s)$ 的协方差趋于 (2) 的值。对随 $R$ 变化且有有限极限的 $t,s$ 同样成立，直接对 $v^{|\lfloor Rt\rfloor-\lfloor Rs\rfloor|/R}$ 使用 (4)。将每个时刻先用宽 $\eta R$ 的时间平均代替，二阶误差上极限随 $\eta\downarrow0$ 消失。固定 $\eta$ 及有限个时刻时，[长方体 Wick 误差](rectangle.md)适用于这些平均，因时宽 $O(R)$、横宽 $O(S)$ 的盒子行和至多为 $C X_R$。故 $X$ 的有限维极限为 (2) 中的高斯过程。

再取 $J$ 个过去时刻的平均 $C_J=J^{-1}\sum_{j=1}^J X(-j)$。由 (4) 及反射公式，$PU$ 的方差及其与 $X(-j),j\ge0$ 的内积分别收敛到
$$
             \alpha^2 H_*\|A\|_2^2+\mathbb E|C_A|^2,\qquad
             \alpha H_*\|A\|_2^2e^{-mj}+\mathbb E|C_A|^2 .
$$
因此
$$
        \limsup_R \|PU-\alpha X(0)-(1-\alpha) C_J\|_2^2\le C/J ,
$$
右侧来自 $J$ 项平稳指数协方差的平均。送 $J\to\infty$ 即得 (2) 的联合结论，未假设格点条件均值自身服从高斯分布。

## 五次弱报告和真实薄层的分离

固定 $0<\lambda<\infty$。给定 $K$，只在 $-R\le n\le0,\ |v|_\infty\le K S$ 中选任意点，独立观测 $Y=W+\sqrt{\lambda/X_R}\,z$，$W$ 为标准圆复高斯。用 $\mathcal P_5,\mathcal L$ 表示[五次估计 (8)](fifth.md#对五次报告的含义)的投影。取固定倍数的大盒包住源和报告，$B\asymp_K X_R$，$\|u\|_2\le C_K/\sqrt B$，故由 (5)、该文 (2) 及[四点算子 (1)](cubic.md)，
$$
           \limsup_R\|(\mathcal P_5-\mathcal L)U\|_2
                                      \le C_{K,\lambda}\varepsilon .
                                                                    \tag{7}
$$
另一方面 (3) 在 $T=1$ 给出 $\liminf_R\|(P-L_R)U\|_2^2\ge c\varepsilon$，$c$ 与 $K,\varepsilon$ 无关。$\|\mathcal L U\|\le\|L_R U\|$，因加入独立噪声不会改善线性预测。先固定 $K,\lambda$，再取 $\varepsilon$ 充分小，由正交性得
$$
           \liminf_R (\|PU\|_2^2-\|\mathcal P_5 U\|_2^2)
                                      \ge c\varepsilon/2 .
                                                                    \tag{8}
$$

实际格点的非线性预测可用相同大小的区域逼近。这里给出 $K$ 的取值对 $\varepsilon$ 一致的理由。取[镜面窗口](../mirror/window.md#穿过窗口与绕开窗口)的观测证明，以 $\Pi_{-k}$ 为镜面，$0\le h\le k\le R/2$，空间宽度 $KS$。源可先对各项绝对值作估计，所引证明的路径界直接对每对端点使用，$\|PU\|^2-\|P_k U\|^2\le C k/R$ 用 $b_n$ 的光滑差分和行和估计。远立方体六个面的每个反射项至多为
$$
    C\,\frac{R S^2}{X_R}\,g(\lfloor KS/2\rfloor)
          \le \frac C K\,\frac{R S^2}{X_R}g(\lfloor S\rfloor),
$$
取 $K$ 大于源支撑所需的固定常数，末步用[轴向比较 (6)](../../continuity/prediction.md#逐点的尺度比较)。$S/8$ 至 $S/4$ 的平面一范数环带与 (5) 给出末因子上极限至多 $C\varepsilon$。故若 $Y'$ 给出该窗口内以 $-k$ 为中心、半厚 $h$ 的每点实二维精度 $t$ 的独立高斯报告，则
$$
   \|PU-\mathbb E[U\mid Y']\|_2^2
       \le C\big(k/R+\varepsilon/K+
                    e^{-c'(2h+1)\min(t,1)}\big)+o(1).
$$
正文的 $b,A$ 可为复横向权，反射双方使用相同系数并取实部，逐项取绝对值时用宽窗行和。先选固定 $K$ 充分大，再按 (8) 选 $\varepsilon$，取 $k=h=\lfloor c''\varepsilon R\rfloor$、$t=A_\varepsilon/R$，$c''$ 充分小而 $A_\varepsilon$ 充分大，右侧小于 $c\varepsilon/4$。故该真非线性预测优于 (8) 的全部弱报告五次读数。这里只比较两种不同的精度。仍须处理真实薄层的较高精度或全部非线性函数。
