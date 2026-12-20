# 由横向双钉的磁化积分控制角度分布

沿用[固定横向自旋](pin-mass.md)的自由盒、有限削弱和 $m_*=0$ 假设。固定两个不同点 $i,j$，可相距任意固定距离。记 $\mu_1,\mu_0$ 分别为 $\eta_p,\pi_p$ 下 $x=s_i\cdot s_j$ 的分布，$K_1,K_0$ 为对两独立均匀球面方向所诱导分布的密度。置
$$
    R=\log(K_1/K_0),\qquad
    \mu_\theta(dx)=
       \frac{K_1(x)^\theta K_0(x)^{1-\theta}
                         (1-x^2)^{(N-3)/2}\,dx}
            {\int_{-1}^1 K_1(y)^\theta K_0(y)^{1-\theta}
                         (1-y^2)^{(N-3)/2}\,dy}
                 \qquad(0\le\theta\le1).
$$
从有限图中删去这两点，给原邻点 $k$ 加场 $\sum_{a=i,j}J_{ak}\omega_a$，其中 $\omega_i,\omega_j$ 为垂直于 $e$ 的单位向量且 $\omega_i\cdot\omega_j=x$，另加 $tD_L e$。令
$$
 J(x)=\liminf_L\sum_{a=i,j}\sum_{k\notin\{i,j\}}
                    J_{ak}\int_0^1 \langle e\cdot s_k\rangle_{0,t}\,
                                               \frac{dt}t .
$$
极限沿给出 $\eta$ 的同一列取。允许 $J=+\infty$。

**结论。** 对每个取值于 $[0,1]$ 的不减 Borel 函数 $H$，
$$
 \boxed{\qquad
      \mu_1(H)-\mu_0(H)
       \le C_N\int_0^1\int_{-1}^1 J(x)\,\mu_\theta(dx)\,d\theta .
       \qquad}                                                       \tag{1}
$$
常数只依赖于分量数，不要求两点可互换。尤其可同时控制全部上尾。若两点相接边强之和有界，上式右端可用
$C_{N,\beta}\int J(x)(1-x^2)^{(N-3)/2}\,dx$ 代替，这是直接的局部有界密度比。对固定中心的正向二点差取 $H(x)=(1+x)/2$ 即有线性下界。

## 角度平移

令 $\kappa=(N-1)/2\ge1$，作换元
$$
        x=x(z)=1-2e^{-z},\quad 0<z<\infty,\qquad
        r(z)=R(x(z)),\quad j(z)=J(x(z)).
$$
两根钉子的速度都取一，则 $x$ 沿钉子轨迹变成 $x(z+\log(1+t^2))$。对 $b\ge1/2$ 定义
$$
       k_b(u)=\frac{e^{-bu}}{\sqrt{1-e^{-u}}},\qquad
       (T_b g)(z)=\int_0^\infty k_b(u)\,g(z+u)\,du .
$$
有
$$
                      j(z)\ \ge\ (T_b r')(z).                         \tag{2}
$$
事实上，[角度密度的代价 (2)](pin-mass.md#角度密度的代价) 中 $\cos(\xi t)$ 可换成 $(1+t^2)^{1/2-b}$，因为后者是对称概率律的特征函数。$b>1/2$ 时以形状参数为 $b-1/2$、速率一的 Gamma 变量 $G$ 混合 $e^{-Gt^2}$ 即可。所需积分绝对收敛，最后令 $u=\log(1+t^2)$ 即得 (2)。

两个相邻参数恰能合成指数核，
$$
        (k_b*k_{b+1/2})(u)=\pi e^{-bu}.
$$
例如对 $k_b$ 作 Laplace 变换得到 $\mathrm B(b+\lambda,1/2)$，相乘后为 $\pi/(b+\lambda)$。因此
$$
 \boxed{\qquad
      \int_0^\infty e^{-bu}r'(z+u)\,du
           \le\frac1\pi(T_{b+1/2}j)(z).
         \qquad}                                                      \tag{3}
$$
左边恰为从 $z$ 起增加一个速率 $b$ 的指数变量后 $r$ 的平均增量。这给每个初始角的单独比较。所有含 $r'$ 的换序均可用其有界性，含 $j$ 的非负项允许无穷。

## 正权反演

以下固定 $\theta$。写 $\rho$ 为 $\mu_\theta$ 在 $z$ 坐标的概率密度，$\ell=\log(K_1^\theta K_0^{1-\theta})$。两端角权均为不减且对数凹，来自[外端角权的负实根逼近](../dimer-hit/cubic/shift.md#外端角权)，两端直接边仅增加对数的一次项。此性质在局部极限保持，严格正性和导数收敛由局部条件密度得到。故
$$
 \rho(z)\ \propto\
   e^{-\kappa z}(1-e^{-z})^{\kappa-1}e^{\ell(x(z))},
 \qquad
 (\log\rho)'=-\kappa+A(z),\qquad
 A(z)=\frac{\kappa-1}{e^z-1}+2e^{-z}\ell'(x(z)).
$$
特别地 $A\ge0$，$A(z+u)\le e^{-u}A(z)$ 于 $u\ge0$。于是
$$
 \rho(z-u)\le e^{\kappa u}\rho(z)\quad(0<u<z),
 \qquad
 \min\left\{\int_0^z\rho,\int_z^\infty\rho\right\}\le C_N\rho(z).
                                                                    \tag{4}
$$
第二式若 $A(z)\le\kappa$，则
$\rho(z+u)/\rho(z)\le\exp[\kappa(1-e^{-u}-u)]$，积分控制右尾。若 $A(z)\ge\kappa$，则
$\rho(z-u)/\rho(z)\le\exp[\kappa(1+u-e^u)]$，积分控制左尾。

置 $h(z)=H(x(z))-\mu_\theta(H)$，
$w(z)=\int_z^\infty h(y)\rho(y)\,dy$。有 $w(0)=0$，$0\le w(z)\le C_N\rho(z)$，由单调性、中心化及 (4) 即得。进一步
$$
          0\le g(z):=w'(z)+\kappa w(z)\le C_N\rho(z)
                      \qquad\text{几乎处处}.
$$
只有 $h(z)>0$ 时非负性需要证明。此时
$w(z)\ge h(z)\int_z^\infty\rho(y)\,dy\ge h(z)\rho(z)/\kappa$
因为 $(\log\rho)'\ge-\kappa$。于是 $w(z)=\int_0^z e^{-\kappa(z-y)}g(y)\,dy$ 为 (3) 所需的正权分解。由分部积分和 (3)，
$$
 \begin{aligned}
   \partial_\theta\mu_\theta(H)
       &=\int_0^\infty w(z)r'(z)\,dz\\
       &\le\frac1\pi\int_0^\infty g(z)(T_{\kappa+1/2}j)(z)\,dz\\
       &\le C_N\int_0^\infty j(y)\rho(y)\,dy.
 \end{aligned}
$$
末步换序后用 (4) 第一式，以及
$\int_0^\infty k_{\kappa+1/2}(u)e^{\kappa u}\,du=\pi$。对 $\theta$ 积分即为 (1)。

本式无需从二点差中先提取导数符号一致的一段角区间。它仍要求对真实图的磁化积分给出上界，未证明该积分消失。
