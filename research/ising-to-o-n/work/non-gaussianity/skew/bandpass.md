# 二荷比的损失等于局域零均值窗的正尺度和

**研究推导，待复核。** 取[两枚远腿](../arrival/ratio.md)的三维最近邻、固定有限 $N\ge3$、偶周期磁化率端点和 W。先取偶周期盒热力学极限。二进尺度 $r\ll s$ 都是可积二荷牛顿纪录，$s g_s/(r g_r)\to1$。取子列使 $\lambda=\lim c_s/c_r$ 存在，允许为零。下面的窗一律只按体积归一化，不含磁场单位。写
$$
    z=s^1+\mathrm i s^2,\qquad V(p,F)=\langle z_p\bar z_F\rangle,\qquad
    S_p(F,H)=V(p,F)V(p,H)-\tfrac12\langle z_p^2\bar z_F\bar z_H\rangle .
$$
由[两对变量的正性](../summable/average.md#两对变量的正性)，$p$ 可取实窗，只要 $F,H\ge0$ 就有 $S_p(F,H)\ge0$。

## 等式

取非负非零光滑紧支函数 $v,F,H$，$v$ 的支撑和 $F,H$ 的支撑有正距离。令 $\phi$ 为任意非零径向光滑紧支实函数，$\int\phi=0$，如 $\Delta\chi$。写
$$
      \phi_t(y)=t^{-3}\phi(y/t),\quad p_{t,x}(i)=\phi_t(i-sx),\quad
      F_s(i)=s^{-3}F(i/s),\quad H_s(i)=s^{-3}H(i/s) .
$$
中心 $x$ 在 $\mathbb R^3$ 连续取值。令 $G(y)=1/|y|$。则任意固定的充分小 $\delta>0$ 均有
$$
  \boxed{\displaystyle
   \lim\int_r^{\delta s}\int v(x)\frac{S_{p_{t,x}}(F_s,H_s)}{g_s^2}\,dx\,\frac{dt}{t}
      = C_\phi(1-\lambda)\int v(x)(G*F)(x)(G*H)(x)\,dx ,
   \quad C_\phi=\int_0^\infty |\widehat\phi(u e_1)|^2\frac{du}{u}>0 .} \tag{1}
$$
Fourier 变换取 $\widehat\phi(0)=\int\phi$。这把两个同号小窗到两枚远腿的损失分为同一内尺度的平方，免去[相对三角估计](../arrival/relative.md)中的跨尺度项。尚须把每个内尺度的远腿读数控制在该尺度的相对费用之内。

## 紧支核

令 $K=\phi*\phi$，$K_t(y)=t^{-3}K(y/t)$，
$$
           k(y)=\int_1^\infty K_t(y)\frac{dt}t .
$$
这是光滑紧支实函数。事实上所有导数直接可积，且 $y\ne0$ 时
$$
       \int_0^\infty K_t(y)\frac{dt}t
       = |y|^{-3}\int_0^\infty u^2 K(u e_1)\,du=0
$$
由径向性与 $\int K=0$。故 $k$ 支于包住 $K$ 的同一闭球。记 $k_t(y)=t^{-3}k(y/t)$，则任意 $0<a<b$ 都有
$$
               \int_a^b K_t(y)\frac{dt}t=k_a(y)-k_b(y) .             \tag{2}
$$
在 $a=1$ 时作 Fourier 变换，对非零频率先送 $b\to\infty$，再送频率趋零，得 $\int k=C_\phi$。后者有限且严格正，因 $\int\phi=0$、$\phi$ 非零且径向。

## 格点求和

令 $U(i,j)$ 为 $S_p(F_s,H_s)/g_s^2$ 关于 $p$ 的对称矩阵。对 $i/s,j/s$ 在 $\operatorname{supp}v$ 的一处固定小邻域中，$|U(i,j)|\lesssim1$ 一致。事实上 $U$ 半正定，且对角元由同号四点非负性和分离二点界控制。取 $\delta$ 充分小使下文非零项均在此邻域中。

将 (1) 左侧展开，在 $p_{t,x}(i)p_{t,x}(j)$ 的积分中将 $v(x)$ 换成 $v(i/s)$。每个 $t$ 的误差为 $O(t/s)$，由光滑性、$t\ge1$ 下 $\sum_i|p_{t,x}(i)|\lesssim1$ 和中心的固定紧支范围得到。对于每个固定 $t/s>0$，误差还趋于零。确实原积分由 W 和有界收敛趋零，换后的积分为
$$
                 s^{-3}\sum_{i,j} v(i/s)K_t(i-j)U(i,j) .
$$
此时权是固定光滑的宏观两位置测试乘 $s^{-6}$，由乘积测试逼近及 W 亦趋零。因 $O(t/s)$ 可对 $dt/t$ 积分，总误差为 $o(1)$。故用 (2) 后只剩
$$
            s^{-3}\sum_{i,j}v(i/s) k_r(i-j)U(i,j)+o(1) .            \tag{3}
$$
半径 $\delta s$ 的一项再次由宏观测试和 W 消去。

对固定光滑紧支 $p,q$，令 $p_r^h(i)=r^{-3}p((i-h)/r)$，$q_r^h$ 同理。对 $h/s$ 在上述邻域中的格点中心，由[双远腿的常数](../arrival/ratio.md#双远腿的常数)及极化，
$$
    \sum_{i,j}p_r^h(i)q_r^h(j)U(i,j)
       =(1-\lambda)(G*F)(h/s)(G*H)(h/s)\int p\int q+o(1).           \tag{4}
$$
这里外窗允许相同，外腿相距 $o(s)$ 的近对由分离于内盒的二点乘积界在外窗求和时去掉。一致性可由取 $h/s$ 的任意收敛子列、在移到原点后用一致范数控制外窗的平移误差得到。

为将 (4) 用于 (3)，在 $i$ 上插入 $\sum_{h\in r\mathbb Z^3}\omega((i-h)/r)=1$，$\omega$ 为光滑紧支分割且 $\int\omega=1$。把 $v(i/s)$ 换成 $v(h/s)$ 只付 $O(r/s)$。在每一块上用有限个光滑乘积窗一致逼近
$\omega(u)k(u-w)$，支撑取统一紧盒。$U$ 一致有界，故 (4) 可送至该测试。积分系数是 $\int\omega\int k=C_\phi$，再对 $h/s$ 作网格宽 $r/s$ 的 Riemann 求和即得 (1)。

## 所需的传递

若另外 $r=2^a,s=2^b$ 满足[递减磁振幅](../arrival/radial.md)的 $M_b/M_a\to1$，对 $2^j\le t\le2^{j+1}$，把两枚外窗换成以 $sx$ 为中心、高 $O(t^{-3})$、支撑半径 $O(t)$ 的 $f_{t,x},h_{t,x}$，则
$$
         \frac{|S_{p_{t,x}}(f_{t,x},h_{t,x})|}{g_{2^j}^2}
                      \lesssim \frac{d_j}{M_a^2} .                 \tag{5}
$$
这直接是[四窗估计](../summable/average.md#两对变量的正性)，因为 $2^j g_{2^j}\asymp M_a$。这里取 $a\le j<b$，预先把 $d_j$ 的盒和高度取得充分大。右端的和是 $O(1-M_b/M_a)$。因此若能对 (1) 左边的远窗给出相同量级的上界，或只多一项总和为 $o(1)$ 的误差，就有 $\lambda=1$。所需的是两枚外腿在 $g_s^2$ 单位下的控制，单腿传递或未定量的逐尺度小量尚不足。

## 分离的两枚 Laplace 窗

令 $p,q$ 为光滑紧支实函数，至少一个积分为零。作共同转动 $p^U(y)=p(Uy)$，$q^U(y)=q(Uy)$，$U$ 依 $\mathrm{SO}(3)$ 的归一 Haar 测度。两枚内窗均按 (1) 取格点值。以 $S(p,q;F,H)$ 表 $S_p(F,H)$ 对 $p$ 极化的对称双线性式。则
$$
  \begin{aligned}
  &\lim \int_r^{\delta s}\int\!\!\int v(x)
       \frac{S(p^U_{t,x},q^U_{t,x};F_s,H_s)}{g_s^2}\,dx\,dU\,\frac{dt}{t}\\
  &\qquad= -(1-\lambda)\left(\iint p(y)q(z)\log|y-z|\,dy\,dz\right)
                           \int v(G*F)(G*H).                        \tag{6}
  \end{aligned}
$$
事实上把 $K(w)$ 换为 $\int\!\!\int p^U(y)q^U(y-w)\,dy\,dU$，仍径向光滑紧支且积分零。若 $K$ 支于半径 $A$ 的球，则直接用 $k(y)=|y|^{-3}\int_0^{|y|}u^2 K(u e_1)\,du$ 得
$$
       \int k=4\pi\int_0^A u^2 K(u e_1)\log(A/u)\,du
                =-\iint p(y)q(z)\log|y-z|\,dy\,dz .
$$
其余计算无需这两窗相同。

特别取 $p=\Delta\chi,\ q=\Delta\psi$，其中 $\chi,\psi$ 非负非零光滑紧支且间有正距离。由于三维中 $\Delta^2\log|y|=2|y|^{-4}$ 于 $y\ne0$，(6) 右侧为
$$
        -2(1-\lambda)\left(\iint\frac{\chi(y)\psi(z)}{|y-z|^4}\,dy\,dz\right)
                               \int v(G*F)(G*H).                   \tag{7}
$$
故只要对任一对这样的内窗证明 (6) 左边下极限非负，即得 $\lambda=1$。可把两个格点窗都换成 $t^2\Delta_{\rm lat}\chi^U_{t,x}$ 及 $t^2\Delta_{\rm lat}\psi^U_{t,x}$。每个窗的一次范数误差 $O(t^{-2})$，由 $U(i,j)$ 的一致界对全段只付 $O(r^{-2})$。对于 $F=H$，由对称性
$$
   |S(p,q;F_s,F_s)|\le
                  \sqrt{S_p(F_s,F_s) S_q(F_s,F_s)} .
$$
故 (6) 中两窗各自的平方积分均有界，任意一处若能将 Cauchy 右侧的那份平方换成 (5) 同量级的费用，即可消去 (7)。
