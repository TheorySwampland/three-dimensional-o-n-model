# 有序相慢变场下单条近邻键的局部能量

研究推导，待复核。沿用[带外部动量的能量](carrier.md)的三维模型，$N\ge2$ 固定有限，逆温度在有序集内的任意紧区间 $J$。$D=\partial_\beta$，$m=m_*(\beta)$，$\rho$ 为零场刚度，$M=\mu_h(e\cdot s_0)$。写 $h=R^{-2}$，$p_l=R k_l$，
$$
     g(y)=\sum_l t_l b_l e^{\mathrm i p_l\cdot y},\qquad
                          H_x=h(e+g(x/R)).
$$
只取关于 $t$ 的固定阶系数。令 $n(y)$ 是[慢变外场](../thermal/texture.md#变分式的系数)的单位方向，解
$$
                   \rho\Delta n+m(e+g)=\Lambda n,\qquad n|_{t=0}=e .
$$
在 $g=0$ 逐阶求解时允许任意频率，不需要共周期。

## 结论

有光滑实系数 $d_{v\alpha}$，只依赖 $\beta,N$ 及 $v=\alpha$ 与否，满足
$$
   \sum_{v=1}^3 d_{v\alpha}=D\rho .
$$
定义
$$
   \mathcal E_v(y)=
       \frac{Dm}{3}\,(e+g(y))\cdot n(y)
                -\frac12\sum_{\alpha=1}^3 d_{v\alpha}
                                      |\partial_\alpha n(y)|^2 .
$$
复波用双线性平方。对任意固定 $j\ge1$，下标 $j$ 表按 $j$ 个参数各取一次导数。给定 $a\ge0$、$\epsilon>0$，取 $\delta>0$ 充分小。在 $P=\max_l|p_l|\le c R^\delta$，
$$
 \boxed{\quad
   D^a\left[\mu_H(s_x\cdot s_{x+\mathbf e_v})
         -h\mathcal E_v\big((x+\tfrac12\mathbf e_v)/R\big)\right]_j
                             = O_\epsilon(R^{-3+\epsilon}).
       \quad}                                                       \tag{1}
$$
原点的居中键 $U_{v,0}$ 同式用 $\mathcal E_v(0)$。在 $P$ 有界时，剥离共同相位后允许任意固定阶缩放频率微分。各项不先作空间平均，也不要求场波动量之和为零。系数有真实格点表达。若 $Y$ 为一根横轴，
$$
 \boxed{\quad
    d_{v\alpha}
      =\lim_{h\downarrow0}
       \frac{h^2}{2}\sum_{u,z}u_\alpha^2
                \operatorname{Cov}_h(Y_0Y_u,s_z\cdot s_{z+\mathbf e_v}) .
       \quad}                                                       \tag{2}
$$
该极限的误差为 $O_\epsilon(R^{-1+\epsilon})$，允许任意固定次 $D$。这里没有假设各向异性无场相图的可微性。

## 局部能量的微分方程

先限 $P$ 有界。以 $F_j$ 记 $(E_v(q))_j$，$F_j^*=[h\mathcal E_v(0)]_j$。暂可任取光滑且有界的 $d_{v\alpha}$。在未缩放坐标，后者来自局部式
$$
             \frac{Dm}{3} H\cdot n
                   -\frac12\sum_\alpha d_{v\alpha}|\nabla_\alpha n|^2,
                    \qquad \rho\Delta n+m H=\widetilde\Lambda n .
$$
这里 $\nabla_\alpha$ 为连续坐标偏导。沿场方向 $h m n$ 作一阶变化时解 $n$ 不动，因为只需调整乘子 $\widetilde\Lambda$，且切向线性化在基点可逆。故变分侧的 $\mathcal V^*$ 将局部式送到常数 $h m Dm/3$，所有正阶场导数均为零。

记 $\Gamma_j=F_j-F_j^*$。在较小正阶的差及第 $j$ 阶的较低温度导数已满足目标时，有
$$
       (h\partial_h-B_j)D^a\Gamma_j=S,
       \qquad
       B_j=\sum_{l=1}^j(1-h Q_{b_l}(k_l)/M)\ge0,\qquad
                       S=O_\epsilon(R^{-3+\epsilon}).                \tag{3}
$$
$Q_b$ 是单轴中心化二点谱。$h\partial_h$ 保持未缩放频率不动。确实对[均值方向微分 (1)](../thermal/motion.md#单位长度给出的微分)的两套方程作差，再对 $\beta$ 求导。实际方向微分由[带动量能量 (1)](carrier.md#结论)控制。较短表的末腿为一批场波作用下的均值导数 $a_I$。补一枚反动量单腿，用[慢变场系数 (2)](../thermal/texture.md#结论)知它与变分侧之差为 $O_\epsilon(R^{-1+\epsilon})$。同样控制 $M$ 和 $hQ_b$ 的差，乘 $F^*$ 及其导数只付 $O(h)$。这些估计均允许任意固定阶 $D$。微分作用在 $B_j$ 而留下较低温度阶的 $\Gamma_j$ 时用归纳。对 $S$ 在缩放变量上取固定阶导数也保留精度，由[相位插值](carrier.md#频率传递的变化)及变分系数的光滑性。得到 $D^a\Gamma_j$ 的目标界以后，(3) 还给 $h\partial_h D^a\Gamma_j$ 的同一界。

## 一枚场波及二次系数

以下按 $j$ 再按 $a$ 归纳，单独说明确定 $d$ 的步骤。一枚横向场波由对称性为零。单枚纵向波在零频率处有
$$
              \Gamma_1(0)=h(D M-Dm)/3=O_\epsilon(R^{-3+\epsilon})
$$
及其各阶温导。对一般频率，$B_1\ge1-C_\epsilon R^{-1+\epsilon}$，由[纵向单腿 (1)](../thermal/reading.md#结论)。从 (3) 减去零动量式，右侧因同时反演多一个 $P^2$，包括 $(B_1(k)-B_1(0))D^a\Gamma_1(0)$。保持 $k$ 从固定大的 $R_0$ 积到 $R$，传播因子至多 $C(r/R)^2$。起点差 $O((P R_0/R)^2)$，积分项至多
$$
     C_\epsilon\int_{R_0}^R (r/R)^2(P r/R)^2 r^{-3+\epsilon}\frac{dr}r
                      \lesssim_\epsilon P^2 R^{-3+\epsilon}.
$$
这给单腿结论。两枚纵向波时 $B_2\ge2-O_\epsilon(R^{-1+\epsilon})$，直接积分即可。两枚不同内轴而至少一枚横向时为零。

考虑两枚同轴横向波。此处先令 $a=0$，用 $d=0$ 表示暂取全零刚度系数。任一动量为零时，共同旋转把 $F_2$ 换为余下一枚纵向腿的 $F_1$，变分式也成立。于是二次以内的 Taylor 多项式中，只有 $k_{1,\alpha} k_{2,\alpha}$ 的系数尚未控制，交叉格轴项由各自反射消失。按**未缩放**频率取该未知系数，记为 $d_{v\alpha}(h)$。取 (3) 的相同系数。因 $B_2(0)=0$，一次项为零，$B_2$ 的二阶导数至多 $O_\epsilon(R^{2+\epsilon})$，乘上 $O_\epsilon(R^{-3+\epsilon})$ 的常数项即得
$$
                      h\partial_h d_{v\alpha}(h)
                                    = O_\epsilon(R^{-1+\epsilon}).
$$
积分到零得一致极限 $d_{v\alpha}$，误差同阶。在 $F^*$ 中采用这一极限，恰在上述混合系数补上 $d_{v\alpha}$，因为一枚横向波的 $n$ 响应乘子为 $m/(m+\rho|p|^2)$，其零频率值为一。故在缩放变量下二次以内多项式已达 (1) 精度。

对 $a>0$，仍先用零刚度系数提取同一 $D^a d_{v\alpha}(h)$。温度导数若作用在 $B_2$，该因子在全零处仍无常数项及一次项，所以不乘到未确定的混合系数。零阶动量值的各次温导已有单腿比较。故相同微分上界逐阶成立，无需预设极限的可微性。由紧区间上一致收敛及温差积分，得到 $d_{v\alpha}$ 光滑以及每阶温导的同一精度。

取 $k_1=-k_2$ 沿第 $\alpha$ 轴。$h(Dm/3)(e+g)\cdot n$ 对两波微分得到
$h(Dm/3)(2t-t^2)$，$t=m/(m+\rho |p_1|^2)$，二次项消失。真实式的负二次系数即 (2) 的和，纯平方项对它的误差已由单腿结论控制。对 $v$ 求和得真实 $\rho(h)$ 的温导，故极限和为 $D\rho$，用[有序光滑性 (2)](../thermal/smoothness.md#结论)。等价格轴的对称性直接由 (2) 得到。

## 余项和更高次

任意 $j\ge3$，若一枚 $k_l=0$，纵向时用 $(h\partial_h-j+1)F_{j-1}$，横向时用全局转动作用在其余每枚内轴上的和。$F^*$ 有相同的两式。由较低阶结论及 (3)，这些限制上的差满足 (1)，可在各自子空间插值。每个次数不超过二的动量单项式至少漏掉一枚场腿，因此所有二次以内系数在缩放变量下均有同样的误差。

对 $j=2$ 横向同轴及 $j\ge3$，以 $\mathcal T$ 表示取到二次的 Taylor 多项式，这个运算与固定 $k$ 的 $h\partial_h$ 对易。$Z=(1-\mathcal T)D^a\Gamma_j$ 满足
$$
        (h\partial_h-B_j)Z
                 =(1-\mathcal T)(S+B_j\mathcal T D^a\Gamma_j).
$$
右侧由反演及四阶微分至多为 $C_\epsilon P^4 R^{-3+\epsilon}$。用 $B_j\ge0$ 从 $R_0$ 积分，初值为 $O((P R_0/R)^4)$，余项以
$\int_{R_0}^R(P r/R)^4 r^{-3+\epsilon}\,dr/r$ 支付。这就完成有界频率上的归纳。

将 $P$ 放宽至 $c R^\delta$ 时，先把[慢变场的方程 (5)](../thermal/texture.md#场波系数满足的方程)从 $P=1$ 积到所需处。其一二阶输入在此范围由[低频二点](../thermal/smoothness.md#结论)及纵向单腿给出，均值平方误差由该页 (5) 及[零阶 (3)](../thermal/slope.md#一对场波作用在均值平方上)控制。方程系数下界为 $-1$，故传播至多损失 $P^2$。较低阶系数及各变分系数均至多多项式增长，较低阶误差归纳至多为 $C_\epsilon(1+P)^C R^{-1+\epsilon}$，这里亦计入起点 $r=R/P$ 所付的因子 $P$。同样在 (3) 从 $P=1$ 积起，右侧及解至多损失 $(1+P)^C$，次数只依赖有限阶数。预先缩小损失再取 $\delta$ 即可。

最后，居中能量相位与实际正向键中点相位只差 $\cos(q_v/2)$，其中 $q_v$ 是合计动量的第 $v$ 分量。除掉它的代价为 $1+O(R^{-2+2\delta})$，证明 (1)。全部论证只处理给定有限阶的场波微分，不声称对非零变向场已有一致可微展开。
