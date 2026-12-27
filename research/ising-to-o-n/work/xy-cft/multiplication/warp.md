# 圆球标量在小失真形变下仍有局部的一阶导数

**条件推导，待复核。** 加强[零时刻的速度估计](local-velocity.md#结论)。在任意确定的球面小形变后，减去均值，方向导数仍有同一局部上界。形变的 $C^1$ 容许量只依赖报告半径和一个固定矩阶，与球面总半径及群步数无关。不要求非共形搬运后的真场律相对原律有密度。

## 结论

用单位圆球及 $T_g\Phi(x)=\lambda_g(x)^\Delta\Phi(gx)$，对保向微分同胚取 $\lambda_g=(\det Dg)^{1/3}$，故 $T_aT_g=T_{ga}$。用 $[Z]=Z-EZ$。设 $p>2$ 固定，$\alpha$ 为圆球试验使用的四形式，$H$ 为原平坦报告半径，$f_N,\beta,\ell,\gamma,\mathcal L$ 同[真实速度 (1)](local-velocity.md)。存在 $c_p>0$ 和固定 $C$，使得对
$$
                  \|g-\mathrm{Id}\|_{C^1}\le c_p H^{-C}
$$
和确定光滑速度 $\xi$ 有
$$
  \boxed{\quad
 \left\|\left[(d_\Phi f_N-\beta)_{T_g\Phi}
                                  (V_\xi T_g\Phi)\right]\right\|_2
     \le C_p\mathcal L^C\|\xi\|_{C^1}
          \left(e^{N\ell}\|d\alpha\|_p+
                          e^{-\gamma N\ell}\|\alpha\|_p\right).
        \quad}                                                      \tag{1}
$$
可将 $g$ 左乘任一保向共形变换，因为其作用可先并入原场。形变可光滑，估计不付二阶以上导数。以下取光滑柱形式再作对称投影。

特别，若 $g_t$ 在这段范围，$\partial_t T_{g_t}\Phi=V_{\xi_t}T_{g_t}\Phi$，则 $[f_N(T_{g_t}\Phi)-f_N(\Phi)]$ 与
$$
                   \int_0^t[\beta_{T_{g_s}\Phi}(V_{\xi_s}T_{g_s}\Phi)]\,ds
$$
之差由 (1) 积分上盖，起点取恒等。右侧主项只读各时刻 $g_s$ 所搬动的 $\operatorname{supp}\xi_s$ 的 $C H w$ 物理邻域。对两族支持相隔 $C H w$ 以上的变化，同时取两组参数的有限差，所得混合差中心化后也由误差控制。确实若两支撑不动且两族都在各自的支撑外恒等，第一组方向的上述主项在另一组变化前后恰好相同。这条混合差结论只要求给定两族的组合仍满足小量条件。

## 共形坐标归一

写 $\delta=\|g-\mathrm{Id}\|_{C^1}$，用单位球嵌入欧氏空间的范数。对任一 $a\in G$，取 Cartan 分解，双曲原点在 $a$ 下的像有距离 $r(a)$，方向 $u_a\in S^3$，零距离时方向任取。取旋转 $k_a$ 将 $u_a$ 送到 $g(u_a)$，且 $\|k_a-I\|\le C\delta$。令
$$
     A_a=k_a a,\qquad h_a=a^{-1}k_a^{-1}g a,\qquad ga=A_a h_a .
$$
则
$$
  \boxed{\quad
     \|h_a-\mathrm{Id}\|_{C^1}\le C\delta,\qquad
     |r(A_a^{-1}A_b)-r(a^{-1}b)|\le C\delta .
   \quad}                                                         \tag{2}
$$
第二式直接用双曲余弦公式
$$
 \cosh r(a^{-1}b)=\cosh(r(a)-r(b))
       +\tfrac12\sinh r(a)\sinh r(b)|u_a-u_b|^2 .
$$
右端第二项改变一个 $1+O(\delta)$ 因子，因而 $\cosh r-1$ 也只改此因子。

第一式只须考虑 $a$ 为沿一轴的 boost，$k_a^{-1}g$ 记为 $f$，固定吸引点 $u$，距恒等 $O(\delta)$。在任一点 $x$，$d(fx,x)\le C\delta\,d(x,u)$。令 $F=a^{-1}$，则
$$
        \lambda_F(x)^{-1}=e^{-r(a)}+
                      \tfrac12\sinh r(a)\,|x-u|^2 .
$$
所以 $\lambda_F(x)d(x,u)\le C$，$|\nabla\log\lambda_F(x)|\le C/d(x,u)$，沿 $x$ 到 $fx$ 的短弧长度因子只变 $1+O(\delta)$ 倍。由[共形换度量的联络差](local-velocity.md#对角搬运下的余项)，将 $DF$ 写成长度因子乘正交映射，沿此弧比较正交部分，在两端切空间用平行移动识别，差为 $O(\delta)$。故 $d(F f x,F x)\le C\delta$，且 $D F(fx)\,Df(x)\,D F(x)^{-1}$ 在相应切空间也是恒等加 $O(\delta)$。在 $u$ 用连续性。这就证明 (2)。

## 每枚局部窗

对任意 $h$ 满足 $\|h-\mathrm{Id}\|_{C^1}\le C\delta$，考察[圆球中心积分 (4)](angular.md#平移中心取完整圆球)在 $T_h\Phi$ 上的读数。固定中心 $q$，先用旋转将 $h(q)$ 送回 $q$，代价 $O(\delta)$，这在单一中心的矩估计中不改真场律。此时 $h$ 在半径 $C H w/R$ 的支撑上位移至多 $C\delta H w/R$。换回原局部坐标 $y$，长度以 $w$ 为单位，得到 $C^0$ 位移至多 $C\delta H$、一阶微分误差至多 $C\delta$。因为 $H w/R\le1/10$，两张局部图在放大以前都远离极点，度量共形因子的比也为 $1+O(\delta)$。

把磁核换元。原信号窗与改后的信号窗之差支在原位单位球的固定加宽内，模至多 $C\delta(1+H)$。各速度槽先按分布导数处理，再把所得核整体换元；只需模长上界，不对 $h$ 再求导。按 Wick 及位置积分，信号差的报告 Hilbert 范数有次高斯单位 $C\delta(1+H)^{5/2}$。取 $\delta\le c_p H^{-C}$，给定场后以密度比在原噪声上换元，所需固定阶矩均有常数上界。用 $p>2$ 的余量付清其余速度矩，故[五槽及四槽上盖 (5)](angular.md#平移中心取完整圆球)对 $T_h\Phi$ 仍成立。若在场方向代入 $V_\xi T_h\Phi$，另付 $\|\xi\|_{C^1}$。这里对共同噪声的换元只在每个中心内分别用一次，未同时搬动整份球面报告律。

对 $\eta$ 半径的任意小球切除信号和速度，保持上述比较，另有 $C\mathcal L^C\eta^{3-\Delta}$ 的次高斯误差。确实原始场上的全部核在换元后仍有 $\mathcal L^C$ 上盖。小球切口也在这份场上取。若误差单位不足够小直接用零替代，余下情形用同一固定矩高斯换元及切口密度差。这给[球面切口 (3)](local-velocity.md#含速度读数的球面相关)的同一估计。这样对
$$
         B_\xi^h(\Phi)=\beta_{T_h\Phi}(V_\xi T_h\Phi)
$$
以及另一份 $B_\zeta^{h'}$，在两份函数上分别减去均值，由同一二进切口证明得到
$$
   |\langle [B_\xi^h],U(a)[B_\zeta^{h'}]\rangle|
      \le C_p\mathcal L^C \|\alpha\|_p^2
                \|\xi\|_{C^1}\|\zeta\|_{C^1} e^{-d r(a)},\qquad d=2\Delta .
                                                                    \tag{3}
$$
旋转可先作用在被切的原场上，切口本来允许任意位置。$B_\xi^h$ 是半周偶，不再直接使用均值为零。

## 随机步的尾

在[有限步导数公式](local-velocity.md#对角搬运下的余项)中，给定一条群路径的乘积 $a$ 时，
$$
 \beta_{T_a T_g\Phi}(T_a V_\xi T_g\Phi)
                           =U(A_a)B_{\xi^a}^{h_a}(\Phi).
$$
由 (2) 和 (3)，取两条独立路径并减均值后的配对，仍至多付
$$
          C_p\mathcal L^C\|\alpha\|_p^2\|\xi\|_{C^1}^2\,
                  e^{2N\ell} e^{-d r(a^{-1}b)} .
$$
按[球函数乘积](local-velocity.md#对角搬运下的余项)求和即得 (1) 第二项。对含 $d_\Phi\beta$ 的路径余项只需单个 $a$ 的矩界；部分步亦可在 (2) 中作同一归一，速度上盖仍为 $C e^{N\ell}\|\xi\|_{C^1}$。由上节的五槽估计逐次相加，得第一项。
