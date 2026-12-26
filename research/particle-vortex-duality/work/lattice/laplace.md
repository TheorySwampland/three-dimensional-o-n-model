# 平均镜像距离控制普通方差

**确定性引理，研究推导，待复核。** 在三维，取任意非负径向函数 $D(u)\le Cu$。记 $\mathcal C$ 为 Fourier 乘子为 $D(|p|)\Pi(p)$ 的平移不变二次型，$\Pi$ 为横向投影。它无须反射正。取 $n=e_0$，$b$ 为非负径向光滑单位积分窗，支在半径 $\varepsilon$ 的小球内，置
$$
     f(x)=n\,b(x-n/2),\qquad f_r(x)=r^{-1}f(x/r).
$$
镜面为 $x_0=0$，法向按轴向量反射，$\theta f_r(x)=n\,r^{-1} b(x/r+n/2)$。令
$$
       U(r)=\mathcal C(f_r,f_r),\qquad W(r)=\mathcal C(\theta f_r,f_r),
       \qquad d\nu(t)=t^{-1/2}e^{-t}\,dt,\quad t>0.
$$

## 结论

有绝对常数 $\varepsilon_0>0$，当 $\varepsilon\le\varepsilon_0$ 时，
$$
            \boxed{\qquad
             \int W(st)\,d\nu(t)\ge c_b\int U(st)\,d\nu(t),
                     \quad c_b>0,\quad s>0 .
                   \qquad}                                        \tag{1}
$$
$W$ 在单一距离可以为负。一个用途是取 $\mathcal C$ 为临界与质量形变后的真空协方差之差。普通正性来自质量序，不能对差直接作反射 Cauchy。

## 径向积分

写 $a=1/2$，在每个频率壳 $u=|p|$ 上，提出共同的
$4\pi(2\pi)^{-3}s^4 u^2D(u)du$，令 $x=su$。普通项权为
$$
        \tfrac23\int_0^\infty t^{a+3}e^{-t}|\widehat b(xt)|^2dt
                                  \le C_b(1+x)^{-a-4},
$$
由 Fourier 快降。原积分绝对收敛，因为每个 $r$ 的普通项一致有界，且反射项的绝对 Fourier 积分不增加。反射项还在球平均中乘 $\cos(tx\omega_0)$，$\omega=p/u$。

用 $|\widehat b|^2$ 的位置表示，令 $v=n+y-z$，$y,z$ 按 $b$ 独立；$\zeta=x|v|$，$c=n\cdot v/|v|$。对固定 $y,z$ 先平均方向，
$$
  \int_{S^2}(1-\omega_0^2)e^{itx\omega\cdot v}\frac{d\omega}{4\pi}
     =(1-c^2)\frac{\sin w}{w}
             +(3c^2-1)\frac{\sin w-w\cos w}{w^3},
                    \qquad w=t\zeta .
$$
由 $\sin |v|/|v|$ 的方向二阶导数即得。以下仅在固定 $x$ 时交换 $y,z,t$ 积分。

写 $\vartheta=\arctan\zeta$。两项对 $t^{a+3}e^{-t}dt$ 的积分去掉角系数后依次为
$$
 \begin{aligned}
   L(\zeta)&=\frac{\Gamma(a+3)\sin((a+3)\vartheta)}
                      {\zeta(1+\zeta^2)^{(a+3)/2}},\\
   H(\zeta)&=\frac{\Gamma(a+1)}{\zeta^3(1+\zeta^2)^{(a+1)/2}}
       \big[\sin((a+1)\vartheta)
                     -(a+1)\sin\vartheta\cos((a+2)\vartheta)\big].
 \end{aligned}
$$
因此 $|L|\le C(1+\zeta)^{-a-4}$，且
$$
                    H(\zeta)\ge c_*(1+\zeta)^{-a-4}.
$$
确实方括号在 $0<\vartheta\le\pi/2$ 严格正。第二个余弦非正时直接成立，正时有 $(a+2)\vartheta<\pi/2$，用 $\sin u>u\cos u$ 于 $u=(a+1)\vartheta$ 即得。无穷远保留严格正的首系数，零点直接有 $H(0)=\Gamma(a+4)/3$。

当 $\varepsilon$ 充分小，$1-c^2=O(\varepsilon^2)$，$|v|$ 在一附近，故合计权一致大于 $c'(1+x)^{-a-4}$。对 $y,z$ 取平均再按 $u$ 积分，即得 (1)。
