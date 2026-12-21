# 从任意弱外端读真终点的单侧最大位移

**研究推导，待复核。** 取[有序时间矩](renewal.md)的三维临界自由 XY、W、无纯接触子列、普通上纪录及任意弱外端。保留相同的 $\nu_R,\mathcal T_R,B,h,G,\alpha$。内盒完整倍率 $L_R\to\infty$，其增长速度任意。令 $\mathbf e$ 是任意固定单位向量。用 $E$ 表边长 $R$、以零附近格点为中心的格胞，取概率
$$
             d\mathbb P_E=\frac{\sum_{b\in E}d\mu^J_{wb}}
                                       {\sum_{b\in E} G^J_{wb}} .
$$
因此 $\bar h$ 的大小不参与结论。若 $b$ 为真实格点终点，$\gamma$ 为全部普通桥步列，则
$$
 \boxed{\quad
   \limsup_R \mathbb P_E
         \{\max_{z\in\gamma}\mathbf e\cdot(z-b)\le rR\}
                              \ \le C r^{3/4}\qquad(0<r<1/8).
 \quad}                                                              \tag{1}
$$
常数只用上纪录常数及模型。形式是先固定 $r$ 再取格距极限，可取任意序列的图和外端，不是可直接用到 $r=1/R$ 的估计。

## 随终点移动的势

在任一共同极限中，令 $\widehat G(p)=\phi(|p|_2^2)$，$\psi=1/(\alpha\phi)$，$\Phi(u)=1/\psi(u^{-2})$。用[全空间过程](../passage/whole.md#时间律)的独立平稳增量过程 $Z_t$，$Z_0=0$，特征指数 $\psi(|p|_2^2)$。此处不要求向外的三半控制。事实上 $G$ 在原点无接触项，由 $X_s/X_R\lesssim(s/R)^{3/2}$。在无纯接触的全区间下增长下，$G$ 在全空间的积分无穷，故 $\psi(0)=0$。由[逆核的正测度](../spectrum/rank.md#逆核的正质量)和所引过程构造可用 $Z$，其势核为 $\alpha G$。而 $G(1)=1$，$\sqrt{K(1)}=1$，$2\alpha^2 G^2\le K\le4\alpha^2 G^2$ 给 $\alpha\asymp1$。用[径向尺度](../passage/whole.md#径向尺度)，有
$$
      \Phi(1)\asymp1,\qquad
      u^2\Phi(1)\le\Phi(u)\lesssim u^{3/2}
                                     \quad(0<u\le1).               \tag{2}
$$
外尺度只用固定倍数。以下 $\Vert\cdot\Vert$ 为欧氏长度。

取固定非负光滑紧支窗 $f$，在 $E/R$ 及其固定小邻域至少为一，记
$$
                      H(x)=\int f(b) h(b+x)\,db .
$$
$H$ 在每个固定球上有一致的全部固定阶导数上界，因为 $h$ 在有界区的积分有一致上界，见[内区均值](response.md#外端权的局部一致可积性)。对任意非负连续紧支的 $v$，给 $Z$ 独立的单位指数时钟，在速率 $v(Z_s)$ 下第一次响铃时记 $\tau_v$，允许无穷。则
$$
 \boxed{\quad
   \lim_R\int f(B)e^{-\int v(x-B)d\mathcal T_R(x)}\,d\nu_R
                 = H(0)-\mathbb E_0[H(Z_{\tau_v});\ \tau_v<\infty].
 \quad}                                                              \tag{3}
$$
这里不必把 $h$ 构造成某个普通磁源的卷积。选择测试 $f$ 是为了对 $h$ 作平移平均。

将 $v$ 乘 $\lambda\ge0$。在 (1) 型[有序矩](renewal.md)中用每一名标记的 $v(x_i-b)$，反转标记次序并相对于 $b$ 平移变量。第 $k\ge1$ 阶无序矩除以 $k!$ 后的极限为
$$
    \alpha^k\int G(x_1)v(x_1)
          \prod_{j=2}^k[G(x_j-x_{j-1})v(x_j)] H(x_k)
                                                  \prod_j dx_j .
$$
由 $\alpha G$ 为势核，这恰是 $\mathbb E_0\int_{0<t_1<\cdots<t_k} H(Z_{t_k})\prod_j v(Z_{t_j})\,dt_j$。由局部行和有指数于 $k$ 的上界，故极限矩确定分布，零附近的 Laplace 展开给出 (3)。在该展开中先对 $t_k$ 以前的时刻求和，就得到首标记密度 $\lambda v(Z_t)\exp[-\lambda\int_0^t v(Z_s)ds]\,dt$。两边在 $\Re\lambda>0$ 全纯，右边在其紧集上以 $\sup_{\operatorname{supp}v}H$ 的常数倍控制，故取 $\lambda=1$ 成立。

## 到达上侧以前的空间振幅

令 $\sigma=\inf\{t:\mathbf e\cdot Z_t>r\}$，$\sigma_u=\inf\{t:\Vert Z_t\Vert>u\}$，$2r\le u\le1$。下面的界对 $\sigma$ 同时达到的越界也计费，
$$
               \Pr\{\sigma_u\le\sigma,\ \sigma_u<\infty\}
                       \lesssim \sqrt{\Phi(r)/\Phi(u)}.              \tag{4}
$$
先以均值 $\Phi(u)$ 的独立指数时刻 $\mathbf a$ 检测法向最大。由[指数时间最大值 (3)](../passage/record.md#指数时间内的最大值)，
$$
        \Pr(\mathbf a<\sigma)
           \le e\,\mathbb E\exp[-\sup_{t\le\mathbf a}
                                      \mathbf e\cdot Z_t/r]
           \lesssim \sqrt{\Phi(r)/\Phi(u)} .
$$
将指数均值送至无穷，同样得到 $\sigma$ 几乎处处有限。并且
$\mathbb E(\mathbf a\wedge\sigma)=\Phi(u)\Pr(\mathbf a<\sigma)$。令 $\rho=\mathbf a\wedge\sigma\wedge\sigma_u$。独立增量给出
$$
         \mathbb E[1-\cos(p\cdot Z_\rho)]
                        \le\psi(\Vert p\Vert^2)\mathbb E\rho .
$$
确实把 $\cos(p\cdot Z_t)$ 加上 $\int_0^t\psi(\Vert p\Vert^2)\cos(p\cdot Z_s)ds$ 即为鞅，先取有界停时再用可积性。在 $\Vert p\Vert\le 1/u$ 上平均，左侧在 $\Vert Z_\rho\Vert\ge u$ 时的被积平均有固定正下界，右侧至多 $\mathbb E\rho/\Phi(u)$。由右连续性，在 $\sigma_u\le\sigma\wedge\mathbf a$ 上 $\Vert Z_\rho\Vert\ge u$。再加 $\Pr(\mathbf a<\sigma)$，得到 (4)。

## 对上侧的吸收

取 $v$ 非负且其正集恰为
$$
                   \{x:\mathbf e\cdot x>r,\ \Vert x\Vert<1\}.
$$
令 $\lambda\to\infty$，沿同一指数时钟，$\tau_{\lambda v}$ 下降到对该开集的首入下确界；若从未进入则恒为无穷。这用右连续性保证进入以后有正时间。在 $\sup_{t\le\sigma}\Vert Z_t\Vert<1$ 上，此下确界为 $\sigma$，且 $Z_{\tau_{\lambda v}}\to Z_\sigma$。若 $\mathbf e\cdot Z_\sigma=r$，首入下确界的定义仍保证在其右侧任意近处可进上侧。仅估计首越位置的绝对一次矩会在接近布朗尺度时损失一个对数。这里直接对平移平均后的光滑 $H$ 作停时估计。

取 (4) 证明中的 $u=1$ 及 $\rho=\mathbf a\wedge\sigma\wedge\sigma_1$。选固定光滑紧支截断 $\chi$，在闭单位球上为一。由 Fourier 反演及同一鞅（另取正弦的版本），
$$
 \begin{aligned}
     \big|H(0)-\mathbb E[(\chi H)(Z_\rho)]\big|
       &\le \frac{\mathbb E\rho}{(2\pi)^3}
                \int |\widehat{\chi H}(p)|\,\psi(\Vert p\Vert^2)dp\\
       &\lesssim \mathbb E\rho\lesssim \sqrt{\Phi(r)} .
 \end{aligned}
$$
由 (2) 和 $\psi$ 不减有 $\psi(\Vert p\Vert^2)\lesssim 1+\Vert p\Vert^2$，截断的导数界一致。除去 $\mathbf a<\sigma$ 以及 $\sigma_{1/2}\le\sigma$ 后，极限首入位置正是 $Z_\rho$ 且在单位球内。两例外的概率由 (4) 及其证明至多 $C\sqrt{\Phi(r)}$，截断函数有界。因此 (3) 中 $\lambda\to\infty$ 后的右侧至多 $C\sqrt{\Phi(r)}\lesssim r^{3/4}$。

在 (1) 事件上，整个格点时钟都不付这份上侧时间势。因而在每个固定 $\lambda$ 可用 (3) 上控事件的 $\nu_R$ 质量。$E$ 中的终点质量有固定正下界，由[内盒平均值下界](trial.md#一条相反方向的平均值不等式)即可。先取格距极限再放大 $\lambda$，得到 (1)。这个次序也说明，即便只考察自然时间完全没有看到上侧的极限事件，仍有同样的上界。

该证明在其它给出[有序时间矩](renewal.md)和 (2) 第一项的列上，直接保留 $C\sqrt{\Phi(r)/\Phi(1)}$。临界格点的单侧端段下界还要与许多倍率的**乘积**比较。此处尚未把一个给定倍率的结论提升到沿前一批限制取条件的整段尺度。
