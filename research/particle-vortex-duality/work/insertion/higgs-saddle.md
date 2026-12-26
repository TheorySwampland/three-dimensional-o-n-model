# 有隙 GG 磁通的逐点密度和尾比值

**研究推导，待复核。** 采用[原稳定区的复管](higgs-series.md)和[全频特征函数](entire.md)，固定模型和允许的中性点荷表 $q$。取有限组模梯度线性无关的实光滑紧支窗 $F_j$，
$$
         Z_{L,j}=J(F_j(\cdot/L)),\quad
         \Sigma_{ij}=\chi\int\operatorname{curl}F_i\cdot
                                      \operatorname{curl}F_j,\quad
                        p_j=F_j(0)\cdot P_q .
$$
$\Sigma$ 正定。$s$ 取在[所证实剂量内区](pulse.md#结论)的任意紧子集，联合窗或点荷时按[联合展开](higgs-series.md#结论)预留相应比例。记 $f_{q,L}$ 为 $Z_L$ 的实密度，$f^0_L$ 为 $N(0,L\Sigma)$ 的密度。

## 结论

对任意固定整数 $n\ge1$，
$$
 \boxed{\quad
      \frac{f_{q,L}(L\Sigma s)}{f^0_L(L\Sigma s)}
       = e^{-p\cdot s}
          \left(\sum_{j=0}^n L^{-j}D_{q,j}(s)
                       +O_n(L^{-n-1})\right).
       \quad}                                                     \tag{1}
$$
系数按下段给出，$D_{q,0}=1$。$s$ 导数的任意固定阶同样允许。对第一项，记 $F_s=\sum s_j F_j$，则
$$
 \begin{aligned}
      B_q(s)&=\sum_{ij}\partial_j(F_s)_i(0)(D_q)_{ij}
       -\tfrac12\chi_2\int |\nabla\operatorname{curl}F_s|^2
       +\tfrac1{24}a_4\int |\operatorname{curl} F_s|^4 ,\\
      D_{q,1}(s)&= B_q(s)-\tfrac12 p^{\mathsf T}\Sigma^{-1}p .
 \end{aligned}                                                     \tag{2}
$$
第一行 $i,j$ 是空间坐标，矩阵 $D_q$ 为[外荷第一矩](moment-shift.md#结论)。无荷时 (1) 的多项式与[有隙 XY 密度公式](saddle.md#密度反演)形式相同，二阶及更高系数使用各自的模型。这里没有证明它们的数值相同。

## 全阶规则

按[累积量级数](higgs-series.md#结论)，在有限复紧集写
$$
     K_L(z)=\tfrac12 L z^{\mathsf T}\Sigma z-p\cdot z
                                   +\sum_{r\ge1} L^{-r} P_{q,r}(z).
$$
这是渐近级数，$P_{q,1}=B_q$。令 $G$ 为实高斯，协方差 $\Sigma^{-1}$，则
$$
     D_{q,j}(s)=[a^{2j}]\ E_G
        \exp\left\{-\mathrm i a\,p\cdot G+
               \sum_{r\ge1}a^{2r}P_{q,r}(s+\mathrm i a G)\right\}.
                                                                    \tag{3}
$$
取系数只涉及有限高斯矩。奇次幂在高斯平均后消去。其实按 $s$ 的各次偏导换回，等价于在 $e^{-p\cdot s}\exp(\sum a^{2r}P_{q,r})$ 上用算子
$\exp[-a^2\nabla_s^{\mathsf T}\Sigma^{-1}\nabla_s/2]$ 逐阶读取。因此可从密度系数反求对数矩系数。

为证，对实 $s$ 作指数倾斜后反演，$v$ 为原频率。由[同一全频上界](entire.md#结论)，$|v|\ge (\log L)^2/\sqrt L$ 部分除去实轴的矩母值后，连任意固定次的 $v,L$ 多项式乘积都是任意次幂小量。内区令 $v=w/\sqrt L$，用上述复展开，首个大相位 $i\sqrt L\,w^{\mathsf T}\Sigma s$ 和反演相位相消，余下高斯为 $e^{-w^{\mathsf T}\Sigma w/2}$。按 $a=L^{-1/2}$ 展开至 $2n+1$ 次，余项至多 $C a^{2n+2}$ 乘一个 $w$ 的固定多项式及可积的 $e^{-w^{\mathsf T}\Sigma w/4}$，故可积分，得 (1)–(3)。需要导数时，可在每个实 $s$ 固定其反演偏置，坐标导数只给频率多项式。等价地对 $s+u$ 取 $|u|\le L^{-2}$，反演时偏置仍固定在 $s$，内区的高斯平移公式逐阶积分，外区的 $e^{O(|v|/L)}$ 也由 (1) 的全频界吸收，再用任意预留阶数的 Cauchy 估计。这不要求在一个固定宽度的非实坐标邻域保持逐点的高斯相对误差。

## 单窗尾

令 $k=1,\ \Sigma=Q$。对 $0<s_1\le s\le s_2<s_*$，
$$
 \frac{\Pr_q(X_L>LQs)}
      {\overline\Phi(s\sqrt{LQ})}
   =e^{-ps}
        \left[1+\frac1L\left(B_q(s)-\frac{p^2}{2Q}
                                      -\frac{p}{Q s}\right)
                           +O_{s_1,s_2}(L^{-2})\right].             \tag{4}
$$
其中 $\overline\Phi$ 为标准正态右尾。对任意固定阶，取 $s_3$ 在 $s_2$ 与 $s_*$ 之间。高于 $L Q s_3$ 的真尾用该处指数矩上界，在 (4) 的归一上指数小。其余区域在 (1) 置 $s'=s+y/(LQ)$，高斯权变成
$e^{-s y-y^2/(2LQ)}$ 乘起点常数。用 $e^{-s_1 y}$ 支配，各次幂积分即得 (4) 及高阶式。对 $0\le s\le s_2$ 包括零端点，可保留截到 $s_3$ 的高斯条件期望，
$$
 \frac{\Pr_q(X_L>LQs)}
           {\overline\Phi(s\sqrt{LQ})}
   = E\!\left[e^{-pU}\sum_{j=0}^n L^{-j}D_{q,j}(U)
                     \ \middle|\ U>s\right]+O_n(L^{-n-1}),
       \quad U\sim N(0,1/(LQ)).
$$
把 $s_3$ 外的多项式和固定线性指数也延长积分只付指数小量。无荷时第一项修正没有 $1/s$ 问题，和[实区间尾](interval.md#结论)一致。
