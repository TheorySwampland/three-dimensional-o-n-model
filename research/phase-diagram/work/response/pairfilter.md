# 后验协方差的双区间等距式

研究推导，待复核。沿用[全部真实跨层键](pairmode.md)的无限柱、两层 $X,Y$ 及场 $h$。令 $\mathcal T f(x)=\mathbb E_h[f(Y)\mid X=x]$ 为层 Markov 转移，内积按层边缘律取，向量值函数按分量求和。它自伴、半正定，与[对称传递](pairseam.md#两侧传递因子)除以最大本征值后酉等价。

## 两个区间

只保留一个观测，取
$$
            P_t=tX+\beta Y+B_t,\qquad t\ge0 ,
$$
$B_t$ 是独立的标准向量 布朗运动。对任意有界实层函数 $f$，定义
$$
    \widehat f(p)=
       \frac{\int f(x)F_h(x)e^{p\cdot x}\,d\sigma(x)}
            {\int F_h(x)e^{p\cdot x}\,d\sigma(x)},\qquad
    K_f(t)=\nabla\widehat f(P_t)=\operatorname{Cov}_h(f(X),X\mid P_t).
$$
向量值时梯度用矩阵，取 Hilbert–Schmidt 范数。则
$$
   \boxed{\begin{aligned}
       \int_0^\beta \mathbb E_h\|K_f(t)\|^2\,dt
                    &=\langle f,\mathcal T(I-\mathcal T) f\rangle,\\
       \int_\beta^\infty \mathbb E_h\|K_f(t)\|^2\,dt
                    &=\langle f,(I-\mathcal T) f\rangle .
   \end{aligned}}                                                     \tag{1}
$$
两式都能极化。例如取 $f=\mathcal T^l X$，将竖直 $n$ 步点积均值记为 $G_h(n)$，则第二式右端为 $A[G_h(2l)-G_h(2l+1)]$，第一式右端为 $A[G_h(2l+1)-G_h(2l+2)]$。

确实，$P_0$ 已给定 $Y$，此后 布朗运动观测的似然关于 $X$ 只乘 $\exp((P_t-P_0)\cdot X-tA/2)$。与给定 $Y$ 时的竖键相乘，得到 $\widehat f(P_t)=\mathbb E_h[f(X)\mid(P_s)_{s\le t}]$，是有界鞅。由 Itô 公式，二次变差率正是 $\|K_f(t)\|^2$。在 $t=0$，鞅等于 $\mathcal T f(Y)$。当 $t\to\infty$，$P_t/t\to X$，极限为 $f(X)$。合并于 $t=\beta$ 时，给定 $P_\beta$ 的 $X,Y$ 独立同律，所以
$$
           \mathbb E_h|\widehat f(P_\beta)|^2
               =\mathbb E_h[f(X)\cdot f(Y)]
               =\langle f,\mathcal T f\rangle .
$$
三处相减给 (1)。

## 真实场响应

取 $S(x)$ 为该层第一内轴分量之和，$S^\circ=S-\mathbb E_h S$，$\chi_B(h)=\partial_h M_B(h)$。在常数正交补上置
$$
                              f=(I-\mathcal T)^{-1} S^\circ .
$$
由有限截面传递核严格正，逆算子在此处存在，所得 $f$ 有界。记 $m_h(p)$ 为[零场测试中使用的后验函数](pairmode.md#结论)，$\partial_h m_h(p)$ 固定输入 $p$ 求导。则 $K_f(t)=\partial_h m_h(P_t)$，且
$$
 \boxed{\begin{aligned}
     \frac1A\int_0^\beta\mathbb E_h|\partial_hm_h(P_t)|^2\,dt
                              &=\tfrac12(\chi_B(h)-c_B(h)),\\
     \frac1A\int_\beta^\infty\mathbb E_h|\partial_hm_h(P_t)|^2\,dt
                              &=\tfrac12(\chi_B(h)+c_B(h)),\\
      c_B(h)&=\frac1A\operatorname{Var}_h(S(X)).
 \end{aligned}}                                                      \tag{2}
$$
事实上，$C_h(y)=\int F_h(x)e^{\beta x\cdot y}d\sigma(x)=\lambda_h F_h(y)/U_h(y)$，故 $a=\partial_h\log F_h$ 满足
$\mathcal T a=a-S^\circ$。所以 $a-f$ 是常数，不影响后验协方差。再用
$$
       A\chi_B(h)=\langle S^\circ,(I+\mathcal T)
                                    (I-\mathcal T)^{-1}S^\circ\rangle
$$
即得。此式由平稳柱上各时间层的协方差求和，或由 $\partial_h\log\psi_h^2=2a-S^\circ$ 求出。取 $h=0$ 时两项之和与[相对熵的积分式 (4)](pairmode.md#条件独立与正定核)的二阶系数相符。

合并点的梯度另有一个下界。由条件独立，
$$
    \mathbb E_h\partial_h m_h(P_\beta)
       = \mathbb E_h[f(X)(X-Y)]
       = \mathbb E_h[S^\circ(X)X] .
$$
在空间传递的横截面上，每个点给第一轴分量 $c_B(h)$，垂直分量为零。故
$$
              A^{-1}\mathbb E_h|\partial_h m_h(P_\beta)|^2
                                  \ge c_B(h)^2.                       \tag{3}
$$
特别地，令 $R_B(h)=A^{-1}\mathbb E_h[P_\beta\cdot m_0(P_\beta)]$，由[合并观测 (5)](pairmode.md#合并观测的端点)在零场求两次导数，得到
$$
       \boxed{\qquad
       \beta\partial_\beta\chi_B(0)
                    \ge R_B''(0)+2\beta c_B(0)^2 .
       \qquad}                                                       \tag{4}
$$
温度偏导只动竖键。这里正项取到了整层磁化率的平方，但仍未排除第一项抵消它。

## 合并点的对数时间斜率

还有一个只在合并点使用的正号。记 $p$ 为该点的观测变量，密度 $\nu$ 相对于 Lebesgue 测度正比于
$\exp(-|p|^2/(2\beta))B_h(p)^2$。写
$$
            \mathscr L=\Delta+(2m_h-p/\beta)\cdot\nabla .
$$
则对上述任意实 $f$，
$$
    \boxed{\left.\frac{d}{dt}
         \{t\,\mathbb E_h|K_f(t)|^2\}\right|_{t=\beta}
                         =\beta\int(\mathscr L\widehat f)^2\,d\nu
                         \ge0.}                                    \tag{5}
$$
在观测滤过下 $P_t$ 有单位扩散及漂移 $m_h(P_t)$，也可先对 $P_t=tX+\beta Y+B_t$ 用 Itô 公式再条件平均。因 $\Delta B_h=A B_h$，$B_h\widehat f$ 也满足同一方程，故
$(\tfrac12\Delta+m_h\cdot\nabla)\widehat f=0$。对梯度平方作用该生成元有
$$
       \frac{d}{dt}\mathbb E_h |K_f(t)|^2
        =\mathbb E_h\!\left[\|\nabla^2\widehat f\|^2
                -2\,\nabla\widehat f^{\mathsf T}
                         (\nabla m_h)\nabla\widehat f\right] .
$$
在 $t=\beta$ 代入 $\nabla^2\log\nu=2\nabla m_h-I/\beta$，对 $\mathscr L$ 分部积分两次便得 (5)。这里 $\widehat f$ 及其各阶导数由紧支撑的条件矩控制，边界项由高斯尾消失。式 (5) 不给出全时间的斜率符号。
