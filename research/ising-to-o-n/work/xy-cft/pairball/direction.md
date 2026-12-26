# 最低扭率给出的条件动量和横向概率尾

**条件推导，待复核。** 取[最低扭率](minimum.md)的条件，记 $\tau=\tau_*\in(1,q]$，$q=2\Delta,\ d=\Delta-1/2$。用
$$
    g=(q-\tau)/2,\qquad \alpha=(3+\tau)/2,\qquad
       D(z)=\sum_{\lambda-j=\tau}
                         c_{\lambda j}G_{j-2}^\alpha(z)
$$
及该文 (2) 的归一。则 $D$ 在 $(-1,1)$ 连续，$D(0)>0$。特别[横向密度](profile.md)有严格的首项
$$
         \rho_0(y)\sim D(0)|y|^{-3-\tau}.
$$

## 远端的正核

令 $\xi(a,V_A,y_A)$ 是[正剖面](profile.md#正剖面及恢复)的虚推进后磁向量，动量函数为 $\exp(-aH-V_Ap+iky_A)$ 乘磁点真空标签。$a,V_A>0$，$H=P_u,\ p=P_v,\ k=P_y$。记 $A,B$ 两槽的参数分别为 $(a,V_A,y_A),(b,V_B,y_B)$，$X=a+b,\ V=V_A+V_B,\ Y=y_A-y_B,\ z=(b-a)/X$。对实非负、连续紧支于 $0<y<\infty$ 且非零的 $h$，置
$$
                h_R(y)=h(y/R),\qquad
             c_h=\int_0^\infty y^{-3-\tau}h(y)\,dy.
$$
有
$$
 \boxed{\quad
      \lim_{R\to\infty}\frac{R^{2+\tau}}{c_h}
                        \langle\xi_B,P_{h_R}\xi_A\rangle
        =\frac{2(ab)^{1+\tau/2}}{X^{1+\tau}}\,
                         (XV+Y^2)^{-g} D(z) .
 \quad}                                                            \tag{1}
$$
确实，[偏心展开 (2)](minimum.md#偏心光面的角函数)乘 $y^{3+\tau}$ 后可由一致绝对上盖取极限，只余该扭率的项。此步不要求下一条扭率有严格间隙。由[密度 (2)、(4)](profile.md#正剖面及恢复)，空间横差只将 $V$ 换为 $V+Y^2/X$，横向中心平移一份固定量。代入两个尺度系数即得 (1)。

(1) 是正定核。若 $D(0)=0$，由对角给出全核为零。但 $D$ 在 Gegenbauer 权下的积分严格正，因[自旋二系数的符号](minimum.md#真实螺旋度二的最低扭率在自旋二上取到)，故 $D(0)>0$。

此外下列实轴函数正定，
$$
      w\longmapsto D(\tanh w)\operatorname{sech}(w)^\kappa,\qquad
             \kappa=\begin{cases}
                  1/2+\tau+g,&g>0,\\
                  1+\tau,&g=0 .
                \end{cases}                                        \tag{2}
$$
当 $g=0$ 时直接把 $a,b$ 两个正参数取对数坐标，除去两端单独的正因子即可。$g>0$ 时，先对 $V$ 用 Laplace 积分，再对 $Y$ 取 Fourier 变换，
$$
        (XV+Y^2)^{-g}
            =c_g\int_0^\infty\!\!dp\int_{\mathbb R}\!\!dk\,
               p^{g-3/2}X^{1/2-g}
                e^{-pV-Xk^2/(4p)+ikY},\qquad c_g>0 .
$$
除了 $X$ 的幂，指数均可分给两端。逐谱点仍为正核。具体对 $a,b$ 取任意固定有限表，先在 $V_A,V_B$ 扣出固定正余量，矩阵测度有限。各槽由 $e^{-sp+iky}$，$s\ge0,\ y\in\mathbb R$，张成的测试在对角测度之和下平方稠密，由 Laplace 和 Fourier 唯一性即可。故矩阵密度逐点半正定。去掉两端正因子后取对数坐标得 (2)。

## 条件动量

固定 $\xi=\xi(a,V_A,y_A)$。在归一向量 $P_{h_R}^{1/2}\xi/\|P_{h_R}^{1/2}\xi\|$ 中读 $p,k$。当 $g>0$，两动量的联合谱律弱收敛至
$$
                 p\sim {\rm Gamma}(g,\text{率 }2V_A),\qquad
                         k\mid p\sim {\rm N}(0,p/a).
                                                                    \tag{3}
$$
当 $g=0$，两者都依概率趋零。事实上 $P_{h_R}$ 与 $p$ 强交换，横向平移则只将 $h_R$ 变为一份固定平移。按 (1) 的同一上盖，把 $P_{h_R}^{1/2}$ 在 $e^{i\ell k}$ 两端的权换成 $P_{h_R}$ 放在同一端时，相对误差趋零。具体用 Cauchy 和
$$
  \left|\sqrt{\int h_R\,d\mu}-\sqrt{\int h_R(\cdot+\ell)\,d\mu}\right|^2
                     \le\int |h_R-h_R(\cdot+\ell)|\,d\mu
$$
即可，右侧期望为 $o(R^{-2-\tau})$。因此 $e^{-sp+i\ell k}$ 在这些向量上的期望趋向
$$
                \left(\frac{2V_A}{2V_A+s+\ell^2/(2a)}\right)^g
                      \qquad(s\ge0).
$$
这证明了 (3)，没有假设 $P_{h_R}$ 与 $k$ 对易。

## 半径空间中两种尾部

令 $\omega$ 为[低频式 (3)](tail.md#正核的低频和矩)的概率，即把中心化光面测度压到磁一次，用单位化的热高斯 $g_1(r)=e^{-r^2}$ 测量。记该式的正常数为 $C_\Delta$。在 $g>0$ 时，作为离开零点的测度有
$$
 \boxed{\qquad
       R^{2+\tau}\omega(R\,ds)
          \ \longrightarrow\,
          \frac{2^g D(0)}{C_\Delta\Gamma(g)}
                        \sqrt{\frac2\pi}\ |s|^{-3-\tau}\,ds .
       \qquad}                                                     \tag{4}
$$
可对紧支连续测试取极限，也可取任意固定正端点以外的半轴。当 $g=0$ 时则有
$$
                        \int |s|^{2+q}\,d\omega(s)<\infty .          \tag{5}
$$

置 $W(t)=\int e^{-2(t-s)^2}d\omega(s)$。由低频式
$$
           \rho_0(y)=2C_\Delta y^{-3-q}
                    \int_0^\infty t^{2+q}e^{-2t^2/y^2}W(t)\,dt
                                 \qquad(y>0).
$$
当 $g=0$，单调收敛给 $\int_0^\infty t^{2+q}W(t)dt<\infty$。由偶性及正高斯卷积得 (5)。当 $g>0$，取 $y=R\sqrt{2/b}$，$b>0$，得
$$
          R^{-2g}\int_0^\infty t^{2+q}e^{-bt^2/R^2}W(t)\,dt
                             \longrightarrow
                      2^{g-1}D(0)b^{-g}/C_\Delta .
$$
因此 $R^{-2g}(Rs)^{2+q} W(Rs)R\,ds$ 在 $s>0$ 上的极限是
$2^g D(0)s^{2g-1}ds/(C_\Delta\Gamma(g))$。事实上乘 $e^{-s^2}$ 后为有限测度，推到 $e^{-s^2}\in[0,1]$，用 $b=1,2,\ldots$ 的全部矩及多项式稠密即得。除去幂后得到 (4) 对 $W(t)\,dt$ 的版本，系数尚未乘 $\sqrt{2/\pi}$。

在固定正紧段上，$W$ 的这一上盖也给 $\omega$ 同阶上盖，可将紧段稍扩大并用高斯在长度一内有固定正质量。因此对连续紧支测试，可由一致连续性在卷积中将 $t/R$ 换成 $s/R$，先取 $|t-s|\le\sqrt R$，其余用指数尾。去掉高斯的积分 $\sqrt{\pi/2}$，得到 (4)。两边二进求和即可把极限延至无界尾段。特别在 $g>0$ 时临界 $2+\tau$ 阶矩对数发散，与 (5) 的情形不同。
