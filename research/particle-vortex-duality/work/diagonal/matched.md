# 移动端距上的刚度系数

**研究推导，待复核。** 用[定层刚度窗口](alloy.md#结论)及[有质量格点行列式](cuttail.md#结论)。$G$ 表格点正 Laplace 的无限格逆，$c=g^2/(4\pi^2)$，$w$ 为同一层动能归一的零动量系数。设
$$
      \sigma=\nu+(8\kappa+1)G_*g^2\ge\eta g^2,\qquad
             \mu=\sqrt{2\sigma}\to0 .
$$
$\kappa,\eta>0$ 固定。每层先取周期热力学极限。令 $q=\sum_i d_i\delta_{x_i}$ 中性，总变差有界，$R=\min_{i\ne j}|x_i-x_j|$，$m_{d_i}$ 为各单独反荷对在该层的裸平台。

## 结论

只须 $\mu R\to\infty$，则有
$$
 \boxed{\quad
    -\log\frac{z(q)}{\prod_i\sqrt{m_{d_i}}}
       =\frac1{cw}\sum_{i<j}d_i d_j G(x_i-x_j)
                                    +o((\mu R)^{-1}),
                  \qquad
              1-w\sim\frac{g^2}{24\pi\mu}.
 \quad}                                                            \tag{1}
$$
尤其对 $q=d(\delta_0-\delta_x)$，$\mu |x|\to\infty$ 的任意速度，
$$
   \boxed{\quad
       \frac{c}{d^2G(x)}\log\frac{z(q)}{m_d}-1
                        \sim\frac{g^2}{24\pi\mu} .
   \quad}                                                          \tag{2}
$$
在[冻结 GG 的物理窗口](alloy.md#物理增量)中，若
$\liminf t_N\epsilon/e^2>0,\ t_N\epsilon^2\to0$，
可以用 $\mu=\epsilon\sqrt{t_N}$，右边为 $e^2/(24\pi\sqrt{t_N})$。物理端距允许随质量缩短，只须端距乘 $\sqrt{t_N}$ 趋于无穷。此处保留格点 Maxwell 交叉项和对数。若改成不取对数的比值减一再乘距离，必须额外控制取指数产生的二次项。即使在固定正物理间距该替换亦可能改变主项。

## 相交的两个范围

由[非齐次行列式的幂误差 (1)](array.md#结论)的齐次特例，
$$
       -\log z(q)-E(q)/(2c)
                           =\mathcal D_\sigma(q)+O_M(g^\delta)
$$
某个 $\delta>0$，对任意位置共同。按[平台的传递](apex.md#先送无限远距)得单端的同阶误差。减掉单端后，由[闭桥面积系数 (1)](dipole.md#结论)得到
$$
   -\log\frac{z(q)}{\prod_i\sqrt{m_{d_i}}}
     =[c^{-1}+(2\pi)^2\Xi(\sigma)]
                        \sum_{i<j}d_i d_j G(x_i-x_j)
       +O_M\left((\mu R)^{-3/2}+g^\delta\right).                    \tag{3}
$$
因此 $1\ll\mu R\le 2\mu^{-\theta}$ 时，取 $0<\theta<\delta$，(3) 的总误差为 $o((\mu R)^{-1})$，因 $g\le C_\eta\mu$。

反过来，$\mu R\ge\mu^{-\theta}$ 时，[远端 Hessian (1)](lapse.md#结论)给 (1) 第一式。只对单位反荷一对，在重叠段取 $R=\lceil\mu^{-1-\theta}\rceil$，由 $G(x)\sim1/(4\pi|x|)$ 比较两式，得
$$
            (cw)^{-1}=c^{-1}+(2\pi)^2\Xi(\sigma)+o(1/\mu).
$$
因为 $\Xi(\sigma)\sim1/(24\pi\mu)$、$g^2/\mu\to0$，这给 (1) 第二式。代回 (3) 小距离段，位置不限方向、点距比不限，故 (1) 在全部所述速度成立。反荷一对用 $G(x)\asymp 1/R$ 即得 (2)。该证明在一般裸参数上读出 $w$，对 GG 的相应结论也可直接用[全频比较](broad.md#结论)。
