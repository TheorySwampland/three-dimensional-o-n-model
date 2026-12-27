# 入口两次独立取样受开侧迹的跳率控制

**研究推导，待复核。** 取[任意负平方势](tilt.md#结论)的全部条件和符号，尤其 $H$ 为未动开侧，$a>0$，$E=\langle\nu,G\nu\rangle$，$c=a^{-1}-NE/2$。本页用势核 $G$ 的单位，不将 $1/\alpha$ 合入跳率。

## 结论

用 $\mathcal E$ 表全空间的磁能量型，Fourier 符号为 $1/\widehat G$。令 $P_H$ 是在 $\mathcal E$ 中到
$$
          \overline{\{Gf:f\in C_c^\infty(H)\}}
$$
的正交投影，亦即保留在 $H$ 内的值再作最小能量延拓。定义迹能量
$\mathcal E_H(f,g)=\mathcal E(P_H f,P_H g)$，$f,g$ 为全空间光滑紧支函数在 $H$ 上的限制。二者可在真面非零。

则 $a>0$ 必有
$$
  \boxed{\quad
       aE<2/N,\qquad
       \nu(f)\nu(g)\le16c\,[-\mathcal E_H(f,g)]
       \quad(f,g\ge0,\ \operatorname{supp} f\cap\operatorname{supp}g
                               =\varnothing).
      \quad}                                                        \tag{1}
$$
支撑在闭半空间读。特别地，迹在对角外的跳率测度 $J_H$ 满足
$$
                 \nu(dx)\nu(dy)\le16c\,J_H(dx,dy).
                                                                    \tag{2}
$$
在开侧内部 $\nu$ 有局部有界的体积密度。上式还控制不同边界位置间的测度，并未先删去入口在真面上的部分。

## 让整个开侧的势趋大

先说明能量空间的使用。可按 $\int|\widehat h|^2/\widehat G$ 作 Fourier 完备化。$G$ 是正 Yukawa 混合，按[逆核表示](../polar/jordan.md#参考段及相互奇异)，$1/\widehat G$ 至多为 $O(1+|\xi|^2)$。光滑紧支函数在能量中稠密，先按频率截到离零有正距的有界环带再用光滑逼近，最后在位置空间截断 Schwartz 函数即可。对任一有界盒 $K$，
$$
                     \|h\|_{L^2(K)}\le C_K\|h\|_{\mathcal E}
$$
来自对偶测试及 $G$ 的局部行和。故能量空间嵌入 $L^2_{\rm loc}$，在 $H$ 为零的向量恰为上述投影的核。$u=G\nu$ 属于该投影的像，见[入口的内部逼近](tilt.md#两根轴的局部质量可以读出)，有 $\mathcal E(u,f)=\nu(f)$。

记 $\lambda>0$，下标 $\lambda$ 表[负势公式](tilt.md#结论)取 $v=\lambda\mathbf1_H$。$B_\lambda f$ 在能量空间与 $L^2(H)$ 的交中由下式确定，
$$
             \mathcal E(B_\lambda f,h)+\lambda(B_\lambda f,h)_{L^2(H)}
                             =(f,h)_{L^2(H)}.
$$
将右边改为 $\mathcal E(u,h)$ 就是 $u_\lambda=B_\lambda\nu$ 的公式。交空间在左边的范数下完备，由局部嵌入即可。两式是递增内紧区的极限。确实对各截断型用同一变分式，解的能量有界，局部弱极限由下半连续具有有限全侧二次费用。在极小化中对任意固定试探函数作比较得所需极小解，唯一性消去子列。这同时给 $l_\lambda(f)=\mathcal E(u,B_\lambda f)$ 及 $E_\lambda=\mathcal E(u,u_\lambda)$ 的极限。位置测试支撑可碰边界，按 $L^2(H)$ 逼近即可，故[实角上界 (1)](tilt.md#结论)仍成立。

取 $h=u_\lambda$ 即知 $u_\lambda$ 能量有界，且当 $\lambda\to\infty$ 时在 $H$ 的二阶范数趋零。任一能量弱极限都在 $\ker P_H$，故 $E_\lambda\to0$。另一方面，$\lambda B_\lambda f$ 是
$$
             \mathcal E(z,z)+\lambda\|z-f\|_{L^2(H)}^2
$$
的极小解。用 $P_H f$ 比较，得 $\lambda B_\lambda f\to P_H f$ 在能量中强收敛，因为任一弱极限都在 $H$ 中等于 $f$ 且能量不超过最小值。于是
$$
 \begin{aligned}
         \lambda l_\lambda(f)&\longrightarrow \nu(f),\\
         \lambda^2 B_\lambda(f,g)
           &=\lambda(f,g)_{L^2(H)}
                             -\mathcal E(\lambda B_\lambda f,P_H g)
            \longrightarrow -\mathcal E_H(f,g)
                          \qquad(\text{支撑分离}).
 \end{aligned}
$$
这里第一行允许 $f$ 非零于真面，因 $u$ 与 $f-P_H f$ 正交。代入负势公式得 (1) 的不等式。$\ell(h)=1$ 保证 $\nu\ne0$，$E<\infty$ 与 $G(0)=\infty$ 又使其无原子。可取两个支撑分离且均有正质量的窗。因此 $c>0$，得到 (1) 首项。

在 $\overline H\times\overline H$ 去对角后，正核 $\lambda^2 B_\lambda(x,y)\,dx\,dy$ 的测度在各紧集上一致有界，取有限个分离窗积上控即可。由上面第二行对全部分离积测试的唯一极限，可在这里定义其模糊极限 $J_H$。这就是按有向位置对计的迹跳率。独立乘积测试及有限个分离长方体上的连续逼近给 (2)。

## 开侧内的密度

写
$$
       \widehat G^{-1}(\xi)=\kappa+d|\xi|^2+
            \int\frac{|\xi|^2}{|\xi|^2+t}\,\rho(dt),\qquad
       j(y)=\int\frac{t e^{-\sqrt t|y|}}{4\pi |y|}\,\rho(dt).
$$
由 $\int (1+t)^{-1}\rho(dt)<\infty$，$j$ 在每个零点邻域外可积。若 $0\le g\le1$，则 $0\le P_H g\le1$。确实对内紧区的有界杀死，$\lambda B_{\lambda\mathbf1_D}(g\mathbf1_D)$ 是从给定点出发在首次按该率观测时读 $g$ 的期望，未成功时为零。这里 $D$ 从 $H$ 内穷竭，参考时间的率为 $\lambda/\alpha$。先取 $D$ 的极限再用上述能量逼近即可。

在 $H$ 内取紧盒 $K$，令 $f$ 支在其内，$g$ 与 $K$ 有正间隙。则
$$
           -\mathcal E_H(f,g)=
                \int_K f(x)\!\int j(x-y)(P_H g)(y)\,dy\,dx .
                                                                    \tag{3}
$$
事实上将第一处 $P_H f$ 换为 $f$ 本身，$\kappa$ 项和梯度项都无贡献，在积分项取
$t(-\Delta+t)^{-1}$ 的核即可。可先截断 $t$，按能量 Cauchy 传递，空间积分用正间隙及 $0\le P_Hg\le1$。特别右侧至多 $C_{K,g}\|f\|_1$。对每个内点可在其足够小的闭邻域外取这样一枚 $g$，使 $\nu(g)>0$，因为 $\nu$ 不集中在一点。代回 (1) 就有局部有界密度。

若参考过程没有跳跃，(3) 右端恒零，因而在 $a>0$ 的假设下 $\nu$ 必须全部落在分面。对一般磁谱，$\nu$ 表示进入开侧的首次可见位置，不应在这里把它换成真入步停时的可见右点。
