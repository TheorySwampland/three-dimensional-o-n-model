# 有质量局部磁代价与大荷实倾斜的一次响应

**研究推导，待复核。** 采用[宏观整数荷与实磁背景](giant.md#参数和结论)的全部条件，包括 $0<\gamma\le V_{\rm lat}\le C$ 和 $\mu\ge c_0g$。以下 $U_i,U,H$ 是宏观实场，$H$ 光滑紧支无散，量纲为每单位面积磁通，$B(H)$ 是格面实际移位。$\mathfrak a$ 为单位时长布朗桥代数面积向量。$X$ 为原模型的真实单位磁通，$Z=(X-E X)/\sqrt c$ 只用于说明涨落。

## 有质量密度

令 $v\in\mathbb R^3$，$\tau>0$，
$$
 \begin{aligned}
        \mathcal L_\tau(v)
            &=\int_0^\infty e^{-\tau t/2}
                        W_t(v)\,\frac{dt}{t}\\
            &=(2\pi)^{-3/2}
              \int_0^\infty t^{-5/2} e^{-\tau t/2}
                \left(1-\frac{\pi t|v|}{\sinh(\pi t|v|)}\right)dt .
 \end{aligned}                                                       \tag{1}
$$
按零处延拓。设 $\lambda_*=\sqrt{4\pi}\,\alpha$，$\alpha=\eta_{\rm D}(3/2)/(4\pi)$，这里 $\eta_{\rm D}$ 为 Dirichlet eta 函数。由[无质量的常场积分](../determinant/field.md#时长减除换成空间减除)，$\mathcal L_0(v)=\lambda_* |v|^{3/2}$。对 $r=|v|>0$，
$$
 \begin{aligned}
    \mathcal L_\tau(v)
        &=\frac{\pi}{12\sqrt\tau}r^2+
                         O(r^4/\tau^{5/2}),\\
    0&\le \mathcal L_0(v)-\mathcal L_\tau(v)
                                     \le C\tau\sqrt r ,\\
       0&<\tfrac12\frac{\mathcal L_\tau'(r)}r
             \le\mathcal L_\tau''(r)
             \le\frac{\mathcal L_\tau'(r)}r
             \le\frac{\pi}{6\sqrt\tau}.
 \end{aligned}                                                       \tag{2}
$$
撇号是径向导数。故该密度在每个正 $\tau$ 处严格凸。第一行适于 $r/\tau$ 小，第二行适于 $r/\tau$ 大。

给出 (1) 中的面积变换。任一分量同律于 $\int_0^1\beta_1\,d\beta_2$，两份为独立的一维布朗桥。条件在第一份上为高斯，方差为 $\int_0^1|\beta_1-\int_0^1\beta_1|^2$。减均值的桥协方差在均值零函数上等于周期 $-\partial_t^2$ 的逆，因 Dirichlet 逆解的导数在两端相同，减常数即给周期均值零解。故在每个正频率 $k$ 有两枚方差 $(2\pi k)^{-2}$ 的独立实高斯。由此该分量的特征函数为
$\prod_{k\ge1}(1+s^2/(2\pi k)^2)^{-1}=(s/2)/\sinh(s/2)$，
最后等式也可由 $\sinh$ 的经典乘积展开。球对称给 (1)。

置 $f(x)=1-\pi x/\sinh(\pi x)$。$f(x)=\pi^2 x^2/6+O(x^4)$，$0\le f(x)\le C\min(1,x^2)$。积分直接给第一行，以 $1-e^{-\tau t/2}\le \tau t/2$ 再换元 $t r$ 得第二行。由以上高斯条件表示，$f'(x)/x$ 是正的非增函数，因为每份 $1-e^{-\alpha x^2}$ 都如此。故径向二阶导数不超过切向二阶导数，后者至多为零端值。对径向二阶积分以
$f''(tr)=r^{-1}\partial_t f'(tr)$
分部积分，得到 $\mathcal L_\tau'(r)/(2r)$ 加非负项，得 (2)。

## 空间形式

令
$$
       c_*(d)=-|d|^{3/2}\int_{\mathbb R^3}
          W_1\left(\frac y{4\pi|y|^3}\right)
                                 \log(|d||y|^2)\,dy .
$$
[大荷极限 (1)](giant.md#参数和结论)的右边等于
$$
    \Psi(H)=\int_{\mathbb R^3}\left[
           \mathcal L_{V(y)}(U(y)+H(y))-
                  \lambda_*\sum_i\mathbf1_{|y-x_i|\le1}|U_i(y)|^{3/2}
                                    \right]dy+\sum_i c_*(d_i).
                                                                    \tag{3}
$$
由[原时长与空间换算](../determinant/field.md#时长减除换成空间减除)，无质量时成立，增加的 $H$ 在每点附近为有界光滑项，不改变换算常数。恢复质量时，用 (2) 的第二行在每个荷点附近只多 $C(1+|y-x_i|^{-1})$，其余以无质量密度支配，因中性使 $U(y)=O(|y|^{-3})$ 于无穷远。故时长积分的变化绝对可积。特别对任意实光滑紧支无散 $F$，
$$
              \partial_F\Psi(H)=\int F\cdot
                    \nabla\mathcal L_{V}(U+H)\,dy .                 \tag{4}
$$
这里 (2) 的 Hessian 上界已足够，因为 $U$ 在点荷附近局部一阶可积。

## 原磁通的响应与涨落

按[任意实背景的真空比较](spread.md#协方差和高斯性)用 $\mathbb P_{q,m;B(H)}$。记
$$
    D_L(F)=\frac{1}{c L^3}
               (B(F),X-v_q-B(H)),\qquad
                      s_L=c L^3/\mu .
$$
则
$$
  \boxed{\qquad
           E_{q,m;B(H)}D_L(F)\longrightarrow
                            -\partial_F\Psi(H) .
  \qquad}                                                           \tag{5}
$$
注意是在原格上扣**精确**的 $B(H)$，无须在 $c/\mu$ 的精度上把一个网格和改成连续积分。对任意固定有限组实光滑紧支无散测试 $F_i$，
$$
       \sqrt{s_L}\big(D_L(F_i)-E D_L(F_i)\big)_i
          \ \Longrightarrow\ \mathcal N(0,\mathcal C),\qquad
                  \mathcal C_{ij}=\int F_i\cdot F_j .              \tag{6}
$$
含所有固定阶矩。若 $s_L\to s<\infty$，未中心化的 $\sqrt{s_L}D_L$ 极限均值即 $-\sqrt s\,\partial_F\Psi(H)$。若 $s_L\to\infty$，$D_L$ 依概率趋于 (5) 的右边，且有限组的好大偏差速度为 $s_L$，率为
$$
         \sup_{\xi\in\mathbb R^k}
             \left\{\sum_i\xi_i(z_i+\partial_{F_i}\Psi(H))
                        -\frac12 \xi^\mathsf T\mathcal C\xi\right\}.
$$

**证明。** 记 $\Psi_L(H)$ 为[宏观配分 (1)](giant.md#参数和结论)左边的有限参数表达式。沿 $F$ 作实变动，$\partial_F\Psi_L=-E D_L(F)$。根据[任意倾斜的一侧二次界 (3)](spread.md#从一侧限制自由能的曲率)，
$$
             \partial_F^2\Psi_L
                     \le C (\mu L^3)^{-1}\|B(F)\|_2^2\le C_F .
$$
实函数减去一份共同二次型后凹，且极限处处可微。用正负有限差商夹逼再取步长至零即得 (5)，不假定二阶导数逐点收敛。对 (6)，测试是 $B(F)/\sqrt{\mu L^3}$，按 Riemann 和其 Gram 矩阵趋于 $\mathcal C$，实源为无散。用[倾斜下的中心高斯结论](spread.md#协方差和高斯性)即得。最后 (1) 所引用的协方差误差对所有再倾斜共同。沿 $s_L\xi$ 的实指数积分，除以 $s_L$ 得极限为
$-\sum_i\xi_i\partial_{F_i}\Psi(H)+\xi^{\mathsf T}\mathcal C\xi/2$。
有限维指数 Markov 给紧集上界及指数紧性。对率有限点取线性倾斜使其成为极限均值，再用 (6) 的统一方差上界给开集下界。若 Gram 矩阵退化则先删去测试间的线性关系，有限参数时同样成立。
