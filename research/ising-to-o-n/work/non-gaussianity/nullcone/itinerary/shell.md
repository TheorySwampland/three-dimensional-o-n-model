# 调和等势面上的时间过程

**研究推导，待复核。** 取[联合连续面时间](level.md)的零场假设，任意固定 $N\ge3$。下面有一族真正由磁窗给出的等势面，在其上保留[同心球的矩](../../itinerary/sphere.md#多个半径)，同时可用[二次变差](variation.md)。磁窗与曲面一起变化。结论不含参数空间里事先指定的某一个径向窗。

## 磁源与单位

取光滑径向非负紧支窗 $g_0$，单位质量，在原点附近为正。令 $H_j$ 为三元实齐次调和多项式中零至三次的逐次基，次数记作 $l_j$。选单位质量的径向光滑母窗 $\zeta$，紧支于 $g_0$ 正的内球。设
$$
   g_a=g_0+\sum_j a_j
        \frac{H_j(\partial)\zeta}{(-1)^{l_j}(2l_j-1)!!},
   \qquad p_a=G*g_a,\qquad m_a=\int g_a.
$$
用 $(-1)!!=1$。取充分小的开参数球，使 $g_a/g_0$ 有一致正上下界，窗外比值按一延拓。由球内母窗的外势，外域满足
$$
       p_a(x)=\frac1{|x|}
          \left(1+\sum_j a_j H_j\left(\frac{x}{|x|^2}\right)\right).
$$
这里对 $|x|^{-1}$ 求 $l_j$ 次导数时所有含迹的项由调和性消去，其余项的系数恰为分母。因此 $\psi_a=1/p_a$ 落在[曲面族](level.md#曲面族)中。可固定 $s_0$，使 $s>s_0$ 的整个等势面都在源球外，$|\nabla\psi_a|$ 一致离零，且每个紧半径区间的整族面都在一个紧环带内。

先在 $g_0,g_0$ 桥上保留两端真实位置。按这两个位置分别乘以 $g_a/g_0$，再除以 $m_a$，得到测度 $\mu_a$，写 $\mathbb E_a$ 表未归一期望。其质量为 $G(g_a,g_a)/m_a$。设
$$
        X_{t,s}^a=\frac1{4\pi\alpha}
            \int_{\tau(x)\le t}|\nabla\psi_a(x)|^2\,
                          \delta_{\psi_a(x)=s} L(dx),\qquad
        X_s^a=X_{\infty,s}^a .
$$
这里的 $\delta$ 记面变量的密度，紧区间内可补一枚空间截断。按[联合连续性](level.md#曲面族)有同时对 $s,t$ 连续的版本，整条路径读数在 $s$ 上也连续。光滑参数因子可在[四次薄层估计](level.md#四枚标记挤在同一薄层)的参数积分内求导，结论不变。

## 矩与不同时间段的变差

对几乎所有参数，在 $1\le k\le N-1$ 有
$$
   \mathbb E_a\prod_{j=1}^k X_{s_j}^a
         =\sum_{\pi\in\mathfrak S_k}
                      \prod_{j<k}\min(s_{\pi_j},s_{\pi_{j+1}}).
                                                                    \tag{1}
$$
写 $\sigma_s=-\Delta\min(p_a,1/s)/(4\pi)$，则它是面上 $|\nabla p_a|/(4\pi)$ 倍面积，质量 $m_a$，牛顿势为 $\min(p_a,1/s)$。因此标记的体积窗连同 $\alpha$ 是
$$
        \frac1{4\pi}|\nabla\psi_a|^2\delta_{\psi_a=s}\,dx
                        =s^2 d\sigma_s .
$$
每一有序链上两端给对应的 $1/s$。依次卷积面电荷，每一边给 $1/\max(s_i,s_j)$，最后剩 $m_a$ 与测度中的分母相消。合并就是 (1)。用固定光滑层逼近上述面窗时，曲面的球质量一致为 $O(r^2)$，故同[固定阶的薄层积分](../../itinerary/variation.md#固定次数与参考桥)。任意固定高阶还有[逐图上界](../diagram.md#指定配对)，足以传递矩。可先作可数个面，再按连续版本、Fatou 所给的局部高矩一致界扩张。特别有
$\mathbb E_a X_s^a=1,\ \mathbb E_a X_s^a X_u^a=2\min(s,u)$。

另一方面，对任意 $t,t'\in[0,\infty]$，在 $L^1(d\lambda(a)\,d\mu_a)$ 有
$$
  \boxed{\quad
   \frac1\epsilon\int\chi(s)
     (X_{t,s+\epsilon}^a-X_{t,s}^a)
     (X_{t',s+\epsilon}^a-X_{t',s}^a)\,ds
             \longrightarrow 2\int\chi(s)X_{t\wedge t',s}^a\,ds .
       \quad}                                                       \tag{2}
$$
这是[带权变差 (1)](variation.md#截至任意实时间的面时间二次变差)的直接应用。两端位置上的有界测度比可以事后乘入。取平方时还可把 $\chi$ 换成紧区间指标，端点的小误差用正性、光滑上包络和极限无原子去掉。$d\lambda$ 表参数球内任一光滑紧支密度。

## 越面的一阶余项

对固定 $s_0<r<s,\ \lambda_0>0$，记
$$
       b(u)=\frac{\lambda_0}{1+(s-u)\lambda_0},\qquad
       F(u,x)=1-e^{-b(u)x},\qquad
       H_a(u,\lambda_0)=\mathbb E_a[1-e^{-\lambda_0 X_u^a}].
$$
有 $L^1(d\lambda)$ 中的恒等式
$$
 \boxed{\quad
   H_a(s,\lambda_0)-H_a(r,b(r))
      =\lim_{\epsilon\downarrow0}\frac1\epsilon\int_r^s
         b(u)\mathbb E_a\!\left[
                e^{-b(u)X_u^a}(X_{u+\epsilon}^a-X_u^a)\right]du .
       \quad}                                                       \tag{3}
$$
事实上对 $F(u+\epsilon,X_{u+\epsilon}^a)-F(u,X_u^a)$ 先积 $du/\epsilon$，由连续性得到左侧。Taylor 展开后，二次项由 (2) 趋于 $\int X_u^a F_{xx}(u,X_u^a)\,du$。为乘入这枚随机权，可从每一子列取更小子列，使平方变差测度在紧区间上几乎处处弱收敛。其总量在联合一次范数收敛，从而一致可积。连续有界乘子给同一结论。空间二阶余项用连续版本的最大增量趋零和总量一致可积即可，具体用 $C\min(1,|\Delta X|)|\Delta X|^2$ 上控。时间一阶项用有界收敛。因 $F_u+xF_{xx}=0$，余下一次项即 (3)。

因此若右端极限非负，则在相应参数上
$$
                      \mu_a(X_s^a>0)\ge\frac1{s+r}
$$
只须对趋于无穷的一列 $\lambda_0$ 保持符号。确实用 $1-e^{-x}\ge x/(1+x)$，在 $X_r^a d\mu_a$ 上用 Jensen 和 (1) 的二阶式。若极限为零还得到上界 $1/(s-r)$。目前未证符号。这里将[单面一阶条件](../../itinerary/sphere.md#仅需检验相邻两面的一阶差)改为有号的平均条件，并覆盖三、四分量的几乎所有上述等势面族成员。

## 同一段面的平均严格增益

不要求 (3) 的符号。令 $m=\lfloor(N-1)/2\rfloor$，$\theta_m=m/(m+1)$。在每个 $s_0<r<s$ 上，若参数密度非负且非零，则存在 $c>0$ 使
$$
   \int d\lambda(a)\int_r^s
        \left(\mu_a(X_u^a>0)-\frac{\theta_m}{u}\right)du\ge c.       \tag{4}
$$
常数只需依赖固定源族、区间、参数密度和 $N$，对满足所用假设的聚点统一。正面时间蕴含实走图触面，故这是整段等势面的平均触碰下界。本结论不使用无限大外场。

取[最优平方多项式](../../itinerary/trace.md#最优平方多项式) $P$。由 (1)，括号内恰是
$\mathbb E_a[\mathbf1_{X_u^a>0} P(X_u^a/u)^2]$。说明一致正下界。将 $Y_u=X_u^a/u$ 的曲线律按 $d\lambda\,d\mu_a$ 积分。它们在 $C([r,s])$ 紧，且最大值一致二阶可积。由[四次薄层估计至连续性](level.md#从整格到任意前段)，整条路径可直接取一个时间格，平滑近似的余项最大值在四阶范数一致趋零，每个固定尺度平滑值的 Lipschitz 常数由紧区占用乘固定常数控制。所有常数可统一，因为 (1) 所用的逐图上界及 $1/2\le\alpha\le1/\sqrt2$ 统一。若 (4) 可趋零，取这些曲线律的弱极限。由非负下半连续性，几乎所有曲线在几乎所有 $u$ 上都落在零与 $P$ 的正根组成的有限集内。连续性迫使这些曲线恒定。但每点均值仍为 $\lambda(1)/u$，由一致可积性传递，矛盾。这里虽有统一增益，未给出 $c$ 的数值，也未逐个半径取得该增益。
