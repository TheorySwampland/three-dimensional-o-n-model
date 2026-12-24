# 分离报告的散度允许小幂增长

**研究推导，待复核。** 对[双图反射](double.md)，可以让 Rényi 散度本身按 $1/z$ 的一个小正幂增长。使用固定宽度的低频截断，再以高斯乘子限制其空间范围。这样无需逐阶跟踪消矩权的常数。本页尚未证明所需的报告散度界。

## 结论

沿用[一对分离盒](double.md#一对分离盒的充分条件)的三维模型和记号，$N=3,4$ 在周期磁化率端点 $\beta_*$，也可取该文的 XY 态。固定 $0<\xi<1/8$，取
$$
      \xi<\theta<1/8,\qquad 0<\kappa<\theta-\xi ,
      \qquad \rho=1+\eta .
$$
$\eta>0$ 取充分小，使 $\eta\le10^{-3}$，并有
$$
            11/4-(5/2+\theta)\rho-\eta-(3\eta+2\theta\rho)/2>0.
                                                                    \tag{1}
$$
仍取 $h=\lfloor c_0 R z^{1+\kappa}\rfloor,\ l=\lfloor c_1 R z^{1+\theta}\rfloor$，预选 $c_0$ 足够小。如果固定 $\tau_0,c_1>0$ 使 $l\ge1$ 时的一对镜像长方体报告满足
$$
    \boxed{\qquad
       \log\int \left(\frac{dp_2}{d(p_1\otimes p_1)}\right)^4
                             d(p_1\otimes p_1)\lesssim z^{-\xi},
         \qquad}                                                     \tag{2}
$$
则这列二荷纪录上 $\liminf D>0$。这里也可替换为[两项乘积参考](double.md#更一般的两项条件)中的 $\log(J_A+J_B)\lesssim z^{-\xi}$，由该处的 Hölder 估计知 (2) 蕴含此条件。仍允许在假设成立后缩小 $c_1$。

## 一个格点截断

固定 $0<\delta<1/10$，下文使它还小于分离四点解析半径常数的十分之一。取实偶光滑函数 $\chi$，支在 $(-\pi/2,\pi/2)^3$，在 $[-\pi/4,\pi/4]^3$ 上为一。记
$$
          \psi(x)=(2\pi)^{-3}\int_{\mathbb R^3}
                                      e^{\mathrm i p\cdot x}\chi(p)\,dp .
$$
对整数 $1\le r\le h$ 定义
$$
            w_r(x)=r^{-3}\psi(x/r)e^{-|x|_2^2/(hr)}
                             \mathbf 1_{\{|x|_\infty\le\delta h\}},
                 \quad x\in\mathbb Z^3,\qquad w_0=\delta_0 .
$$
有 $\|w_r\|_1\lesssim1$，并对任意固定 $a$ 有
$$
                |w_r(x)|\lesssim_a r^{-3}
                                  (1+|x|_\infty/r)^{-a},\qquad r>0. \tag{3}
$$
此外对某 $c,c'>0$ 有
$$
        \sup_{\zeta\in\mathbb C^3,\ |\zeta|_\infty\le c/r}
        \left|\sum_x w_r(x)e^{-\mathrm i \zeta\cdot x}-1\right|
                                      \lesssim e^{-c'h/r}.           \tag{4}
$$
确实在没有高斯及空间截断时，格点 Fourier 级数为 $\chi(rp)$ 的 $2\pi$ 周期化，由系数积分即见。乘高斯后为该函数与时间 $1/(hr)$ 的周期热核卷积。延到复动量，在 $\zeta$ 的上述小盘内，热核模至多为实部处的热核乘 $\exp(3c^2 h/(4r))$。原周期函数与一的差在距实部至少 $(\pi/4-c)/r$ 处才可能非零，故取 $c$ 小，实高斯尾即给 (4)。再删 $|x|_\infty>\delta h$ 的项，取 $c<\delta/6$，复指数也只消耗不超过一半的高斯衰减。由 $\psi$ 的迅速衰减，其余绝对和有界。

对在 $|\zeta|_\infty\le 10\delta h$ 解析且模不超过一的函数 $F$，有
$$
                 \left|\sum_x w_r(x) F(x)-F(0)\right|
                                  \lesssim_\delta e^{-c'' h/r}.     \tag{5}
$$
求和只取支撑内。由 (4) 及 Cauchy 估计，对每个多重指标 $\alpha$，矩与点质量之差至多
$C e^{-c'h/r}\alpha!(r/c)^{|\alpha|}$。把 $F$ 在零点展开到总阶 $\lfloor c_2 h/r\rfloor$，$c_2$ 充分小。乘上 Taylor 系数界 $(10\delta h)^{-|\alpha|}$ 后，每项除指数小量外还有至多 $2^{-|\alpha|}$，由 $\alpha!\le|\alpha|^{|\alpha|}$ 即知。高于该阶的余项在支撑上已经指数小，故由绝对和上界得到 (5)。

## 代入双图反射

令 $A_{j,r}=\sum_x w_r(x) q_{j+x}$，$U_r=A_{j,\lfloor r/2\rfloor}-A_{j,r}$，$M=b(R/h)^\rho$。在[双图反射的几何](double.md#更一般的两项条件)下，
$$
 \begin{aligned}
         \|U_r\|_{p,\mu}&\lesssim_p M(h/r)^\rho,\\
   0\le \mathbb E_\mu[U_r\,\Theta_x U_r\,\Theta_y U_r\,
                                       \Theta_x\Theta_y U_r]
                             &\lesssim M^4 e^{-c h/r}.
 \end{aligned}                                                       \tag{6}
$$
第一式对任意固定 $p\ge2$ 成立。用 (3) 沿 $r,2r,\ldots$ 分壳，再用[二荷盒矩](../symmetric/chart.md#保持消矩的逐层平均)，半径零按 $bR^\rho\gtrsim1$。第二式的非负性来自整面反射。对上界固定后三个位置的位移，它们及其相对第一个位置的距离仍至少为 $h$。由[无迹张量的分离解析图](../symmetric/chart.md#保持消矩的逐层平均)末段和[解析图的复盘估计](../../ward/flux/chart.md#结论)，第一位置移动时的四点矩在格上以 $C M^4 e^{-c h}$ 精度由解析函数给出，盘半径为 $c_3 h$，盘内模至多 $C M^4$。先取 $10\delta<c_3$，只对第一位置用 (5)，另三位置按绝对和，即得 (6)。

取 $\mathcal G$ 同[开关与真实密度](double.md#纳入开关与真实密度)。由 (6)，该文 (3) 的右侧可将 $(r/h)^{4m}$ 换成 $C e^{-c_4 h/r}$。由 (2)，$J_A^{1/2} J_B^{1/4}\le \exp(C z^{-\xi})$。又
$$
                h/r\ge h/l\ge (c_0/(2c_1)) z^{-(\theta-\kappa)} .
$$
故缩小 $c_1$ 后，上述两项的乘积至多为 $C e^{-c_4 h/(2r)}$。按同一证明取 $L_0=h/r,\ t=(h/r)^{200}$ 作开关密度及报告小概率部分的截断，其余指数衰减足够支付所有固定幂。于是
$$
              \|\mathbb E_\nu[q_j-A_{j,l}\mid\mathcal G]\|_2^2
                                 \lesssim M^2(l/h)^{80}.             \tag{7}
$$
若 $\theta-\kappa$ 很小，可将 $80$ 换成任意给定的固定 $K$，只需先把 $t$ 的幂次换成 $4(K+10)$ 并在 $H_d$ 的尾部使用足够高阶的固定矩。

## 空间支撑和原时钟

取 $K$ 使 $K(\theta-\kappa)>2(1+\kappa)\rho+4$。按[两座长方体覆盖](double.md#用两座长方体覆盖较早的报告)和[确定报告模拟](leakage.md#用确定报告控制可预测时钟)，(7) 的替换费用合计至多 $C Y(c_1/c_0)^K$。这里 $c_0$ 的小量删边仍可用，因为 $\sum_z z^\kappa<\infty$。先固定足够小的 $c_1$。

新平均的支撑为 $O(h)$，需核对[整柱并估计 (5)](corner.md#一条整柱并上的积分)。逐点高矩按 (6) 第一行的分壳证明，对绝对值权也成立。对任一格点 $i$，在 $j$ 上求和的绝对系数不超过 $\|w_l\|_1$。支撑只将边长 $zR$ 的底面扩大 $O(h)$，故加厚整柱并的点数与行和同阶。于是该文 (5) 仍成立。后续四阶交换和截断只使用这些量，单档总费用的最后一个幂即 (1) 左侧，严格正便可逐档求和。最后取固定小 $\tau$ 并收回两枚开关即得结论。
