# 单远端的零占时份额要求磁振幅比趋零

**研究推导，待复核。** 取[单远端的布朗占用](../arrival/hard.md#时间读数)的三维最近邻零场铁磁单位球面，固定整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态，先送热力学极限。假设 W，内尺度 $r$ 是可积二荷牛顿纪录，$G(x)=1/|x|_2$，$\alpha=1/\sqrt2$。外尺度 $R/r\to\infty$ 只需为宽二荷纪录。置 $A_d=d\,g_d$，沿用[一访比](../saturation/dust/metric.md#结论)的 $c_d,T_0,u_d$，不要求 $c_r$ 有正下界。

## 结论

若 $\liminf A_R/A_r>0$，则
$$
         \boxed{\quad
                \frac{T_0(u_r,u_R)}{c_r}\longrightarrow1 .
                  \quad}                                             \tag{1}
$$
因此[布朗占用公式 (1)](../arrival/hard.md#时间读数)的 $\ell=1$，同页的[真实格步命中 (2)](../arrival/hard.md#无零时间时的真实命中)也成立，任意固定紧环带内的外点一致，允许外端按非负权混合。这里放宽的是[振幅匹配](../arrival/ratio.md#单远腿的系数)中的单远端部分，未推论两个远端的联合预测。

记 $w$ 为环带内的格点，$W_w=V(0,w)/\sqrt{g_r}$，$\mathbf S=\sqrt2\,s$，$X$ 为其第一色。在光滑紧支的内磁窗 $f$ 及内张量窗 $v$ 上取
$$
   X_r(f)=\frac1{r^3\sqrt{g_r}}\sum_i f(i/r) X_i,\qquad
   D_T(v)=\frac1{2r^3b_r}\sum_i v(i/r)\,
                                  \mathbf S_i^{\mathsf T} T\mathbf S_i ,
                    \qquad T=E_{11}-E_{22} .
$$
在任一包含这些支撑于内部的固定闭盒 $B$，以 $P_r$ 表给定 $rB$ 内全部真自旋的条件期望。由[任意盒内读数的远反射 (3)](../arrival/flux.md#任意盒内读数的两个极限)，
$$
      \left\|P_r X_w/W_w\right\|_2
                       \lesssim_B\sqrt{A_r/A_R}.                   \tag{2}
$$
确实在距盒与 $w$ 均为 $R$ 固定比例的坐标面上作反射。盒侧任一二阶范数一的中心化读数，其反射范数至多 $C_B\sqrt{r/R}$，另一侧至多 $C\sqrt{g_R}$。所用 $V(0,w)\asymp g_R$ 由外宽纪录及[分离二点](../tensor/apply.md#结论)给出。这里无须在外端假定牛顿核。

取光滑概率磨光核 $\rho_{\epsilon,x}$，支在 $x$ 的 $\epsilon$ 邻域。以
$$
       Q_\epsilon(v)=\frac\alpha2\int v(x)\,
                \mathbf X_r(\rho_{\epsilon,x})^{\mathsf T}
                               T\mathbf X_r(\rho_{\epsilon,x})\,dx
$$
作点分裂。则在原图
$$
          \lim_{\epsilon\downarrow0}\limsup_r
               \|X_r(f)(D_T(v)-Q_\epsilon(v))\|_2=0 .              \tag{3}
$$
事实上[牛顿平台的零余核](../plateau/selector.md)和[二荷的磁场投影](../frequency/residual.md#等式)先给出不乘 $X_r(f)$ 的二阶逼近。$D_T(v)$ 的固定高矩由[二荷自身的高矩](../../large-charge/tensorhardy.md#结论)及 $2\rho<3$ 控制。$Q_\epsilon(v)$ 在固定 $\epsilon$ 的各阶矩收敛到对应磁高斯矩，二次高斯多项式的各阶范数由二阶范数控制，而 $G^2$ 在三维局部可积，后二阶范数对 $\epsilon$ 一致有界。故插值再用 Hölder 得 (3)。可先对每个 $\epsilon$ 在 $x$ 上作有限和，再按连续协方差取极限。

现在由 (2)–(3)，在 $\langle X_w X_r(f)D_T(v)\rangle/W_w$ 中可以把 $D_T(v)$ 换成 $Q_\epsilon(v)$。此后只有一根弱腿和三根普通磁腿。[一根弱腿的逐配对估计 (3)](../unmarked/extra/weak.md#结论)适用于每份固定磨光和，每次用一个更大的固定光滑正磁窗覆盖全部内腿，按其原方差单位使用 W。弱腿接入 $\rho_{\epsilon,x}$ 时二点除以 $W_w$ 趋于一，接入 $f$ 时趋于 $\int f$，由外端的分离二点及 $r/R\to0$。接入 $f$ 的项因 $T$ 无迹相消。其余两项给出
$$
     \frac{\langle X_w X_r(f)D_T(v)\rangle}{W_w}
               \longrightarrow \alpha\int v(x)(G*f)(x)\,dx .       \tag{4}
$$
确实在送 $\epsilon\downarrow0$ 以前只须把 $G*f$ 换成它在 $\rho_{\epsilon,x}$ 上的平均。由[一次时间切口](../tensor/cut.md#原格点恒等式)，左侧是实际一访，故与[单远端时间式](../arrival/hard.md#时间读数)比较得到 (1)。要得真实命中式，只需其原证明中分母归一后的外端预测一致有界及 (1)，这里两者都已验证。

同一论证可把 (2) 的有界性换成任意固定 $p>1$ 的 $L^p$ 有界性。将 (3) 改为 $p/(p-1)$ 阶即可，所用插值仍只涉及固定阶矩。

## 取任意前缀的条件概率

令 $f$ 为紧支非负光滑概率密度，$D$ 为包含其支撑于内部的有界开盒。$\mathbb P$ 是 $w\to f$ 的普通桥概率，$T$ 为这条桥在 $rD$ 内的总实际时间。任取只使用真实桥历史的过滤，记作 $\mathcal F_t$。对 $0<\lambda<1$，
$$
  \boxed{\quad
    \lim_{\delta\downarrow0}\limsup_r
       \mathbb P\left\{\sup_t
           \mathbb P\left(T\le\delta r^3 b_r\mid\mathcal F_t\right)
                                                    >\lambda\right\}=0 .
      \quad}                                                        \tag{5}
$$
取非负光滑紧支于 $D$ 的时间窗，在终点支撑上严格正。按 (1)，其极限占用是从终点出发的无限布朗占用，因样本连续而几乎处处严格正。故 (5) 中的无条件概率趋零，再用非负鞅极大界，按通常的右连续版本取上确界即可。若只取尚未进盒的前缀，$T$ 全在未读后段中，此时可直接在余图上使用 (5)。也可先在任何固定正比例的历史筛选下归一，或按正比例筛选实际路径后再取条件概率。

## 允许一段中间尺度

现在不假定 $A_R/A_r$ 有正下界。取中间可积二荷牛顿纪录 $s$，$s/r,R/s\to\infty$，$\liminf A_s/A_r>0$。有
$$
     \limsup\left(1-\frac{T_0(u_r,u_R)}{c_r}\right)
                 \le\limsup\left(\frac{c_s}{2c_r}
                                      +\sqrt{\frac{c_s}{c_r}}\right).
                                                                    \tag{6}
$$
由[一访的半正定距离](../saturation/dust/metric.md#结论)写
$T(a,d)=T_0(u_a,u_d)=1-(e_a,e_d)$，从而
$$
 T(r,R)=T(r,s)+T(s,R)-c_s+(e_r-e_s,e_s-e_R).
$$
第一项由 (1) 为 $(1+o(1))c_r$，第二项至少为 $(c_s+c_R)/2$。两个差向量的范数平方分别至多 $(1+o(1))c_r$、$(1+o(1))c_s$，第二个用[全部固定有限分量的弱腿比较](../arrival/hard.md#时间读数)。代入给出 (6)。故若 $c_s/c_r\to0$，则在任意更远的宽纪录 $R$ 仍有 (1)、(5)，不再限制 $A_R/A_r$。此时未推论真实格步命中。

更精确地，若沿某列 $T(r,R)/c_r\le1-\delta$，$\delta>0$ 固定，则任何上述中间纪录都有 $\liminf c_s/c_r\ge 4\delta^2/9$，直接把 (6) 用于取下极限的子列，结合 $c_s/c_r\le1+o(1)$ 即得。这个常数不依赖所取 $A_s/A_r$ 的正下界。
