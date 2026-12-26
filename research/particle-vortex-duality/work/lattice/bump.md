# 一个横向 Fourier 模式的压强上界给全部稀疏板

**条件定理，研究推导，待复核。** 在[真空板方案](amplitude.md#两项检验)的原齐次 GG，物理观察长度 $L\to\infty$，质量增量 $t_L$ 在固定实紧段。用 $J=*F/(2\pi)$ 的细面线积分，$\epsilon=d5^{-N}$。本页只需一份零均值实正弦波，不需要同时控制所有窗形与所有波向。以下仍未证明所需的压强上盖。

## 只检验二倍档

取 $\ell=\ell_0 2^j$，其中 $\ell_0$ 是 $d$ 的固定正整数倍，$j\ge0$，$\ell\le L$。在物理边长 $P$ 为 $2\ell$ 整倍数的容许立方环面，取单模式
$$
                 H_\ell(y)=\ell^{-1}e_0
                           \cos\frac{\pi(y_1+y_2)}{\ell}.
$$
先按所选质量的同一有限层真空取热力学极限。具体地，对于层普通点用此类环面趋于无穷，层单侧值可先用层普通点，从选定侧逼近。记 $\mathcal P_{N,\ell}(u)$ 为
$$
                 \limsup_{P\to\infty}(\ell/P)^3
                    \log E_{N,P,0}\exp[uJ_N(H_\ell)] ,
$$
层单侧值再取所述上极限。上界也可在略高质量的同一处方上作检验，见[质量序](../gauge/order.md#有限环面)。

假定某个 $0\le\eta<1/2$、$\zeta>0$ 满足
$$
         \sup_{L,\ell}
             \limsup_{N\to\infty}
                     \mathcal P_{N,\ell}\big(\zeta(\ell/L)^\eta\big)
                                                                 <\infty .
                                                                    \tag{1}
$$
则对于每个 $1/2+\eta<\alpha<1$，[一排真空窗 (2)](amplitude.md#两项检验)成立，参数为同一 $\eta$ 和某个固定小幅度。结合[两份角场的纯点上盖](twin.md#纯点的逐点上界)，在固定基线全长度磁核匹配、$\Delta<3/4$ 时，这一个上界就供应[带荷矩界](amplitude.md#结论)及[一阶奇部的可积性输入](odd.md#取红外极限)。固定基线若所有 $L$ 都用同一层实现，取 $L=\ell$ 即知 (1) 可用 $\eta=0$。

## 磁通小幅度的二次界

有限环面的真空对数矩 $K(v)=\log E_0\exp J_N(v)$ 满足
$$
                      K(2v)\ge4 K(v).
$$
这是[双副本式 (3)](../gauge/duplicate.md#扇区与源)两份均无荷、实源相同。由偶性和凸性，
$$
                K(av)\le4a^2 K(v)\qquad (|a|\le1) .                \tag{2}
$$
确实在 $2^{-m-1}<|a|\le2^{-m}$ 时用 $m$ 次折半。在每个小胞上这条二次界是后面尺度求和所需的增益。

## 任意有限组移位小胞

写
$$
    b(x)=\frac{\pi^2}4\,1_{[-1/2,1/2]^3}(x)
                            \cos(\pi x_1)\cos(\pi x_2),
   \qquad b_\ell(x)=\ell^{-3}b(x/\ell).
$$
这是非负单位积分核。法向的硬截断按线段与胞的相交长度计，横向壁上的值为零。取任意同一平移网格 $z\in y+\ell\mathbb Z^3$ 上的有限个胞，标号为 $\lambda_z$。有
$$
  \log E_{N,0}\exp J_N\!\left(
                      e_0\ell^2\sum_z\lambda_z b_\ell(\cdot-z)\right)
        \ \le\ C(\ell/L)^{-2\eta}\sum_z\lambda_z^2,                \tag{3}
$$
只要 $\max_z|\lambda_z|\le c_0(\ell/L)^\eta$。常数共同，层足够细可依赖 $L,\ell$，**不依赖胞数、网格偏移与各标号**。另两分量用坐标置换。

先使胞壁落在站面上。由[带实源棋盘 (3)](../bound/chess.md#带实面源的棋盘)，每胞只付将它反射平铺后的每胞对数矩。沿第零轴反射不变，沿其余两轴反射变号。因而平铺后的源恰是
$$
          \lambda_z\frac{\pi^2}{4\ell} e_0
                \cos\frac{\pi(y_1-z_1)}\ell
                \cos\frac{\pi(y_2-z_2)}\ell .
$$
胞网以坐标原点为参考且壁在 $\ell\mathbb Z$ 时，去掉定标的余弦积是 $\pm\sin(\pi y_1/\ell)\sin(\pi y_2/\ell)$。因此是两份 $H_\ell$ 型的半和，允许一轴反射及整体反号。分配到胞壁的面源按各自线段份额相加，故这在最细环面上也精确。凸性把平铺的每胞费用压到单模式的一份费用，用 (2) 及 (1) 得 (3)。这里先固定有限组胞送周期，在层普通点上用[热力学唯一性](../gauge/layer.md)，层单侧值随后逼近。每一层都允许把任意有限胞数放入足够大的容许环面。

任意实偏移取最近的合法网格。法向截断平移 $O(\epsilon)$ 只影响胞的端面薄层，横向平移在全胞至多付 $C\epsilon/\ell$ 的形状误差。以 $\epsilon^3$ 计细面上的线平均平方和，偏移误差至多
$$
                    C(\epsilon+\epsilon^2/\ell)\sum_z\lambda_z^2.
$$
各胞放宽一个格后覆盖次数仍有界。故由[Maxwell 上盖](maxwell.md#定理二分出-coulomb-自能)和一次 Cauchy，将 $c_0$ 减半即可得到任意平移的 (3)。

## 从一个形状到任意一排

取 $1\le r\le L$，任意 $n$ 个中心间距至少 $3r$ 的半径 $r$ 球，每球一枚 $r^{-1}f((\cdot-y)/r)$，$\|f\|_{C^{0,\alpha}}\le1$。窗形可以互异，方向与符号任意。先按三个分量分别估计，取其第零分量总和为 $v$。则
$$
         \|v\|_\infty\le C/r,\qquad [v]_\alpha\le C/r^{1+\alpha}.
$$
当 $r\le 2\ell_0$ 时 Maxwell 界直接给小幅度对数矩 $O(n)$。否则令 $D$ 为不超过 $r$ 的最大二倍档，用
$$
 \begin{aligned}
    v={}&v-b_{\ell_0}*b_{\ell_0}*v
                      +b_D*(b_D*v)\\
      &+\sum_{\ell_0<\ell\le D}
            (b_{\ell/2}+b_\ell)*\{(b_{\ell/2}-b_\ell)*v\}.
 \end{aligned}                                                       \tag{4}
$$
首项差的上确界至多 $C r^{-1-\alpha}$，支撑体积至多 $Cnr^3$，故在固定幅度下对数矩 $O(n r^{1-2\alpha})$。其余每项可按有界个数的 $b_l*w_l$ 读，$l$ 在相应档，$w_l$ 有
$$
          \|w_l\|_\infty\le C r^{-1}(l/r)^\alpha
$$
且支撑在原球的共同固定倍率扩张中。

平均 $y\in[0,l)^3$ 的平移网格，有
$$
           (b_l*w_l)(x)
                 =\mathop{\rm av}_{y}
                    \ l^2\sum_{z\in y+l\mathbb Z^3}
                              [l w_l(z)]\,b_l(x-z).
$$
每张网活跃胞数至多 $Cn(r/l)^3$，精确线积分和实偏移平均可以交换。令 $a=\varepsilon_*(r/L)^\eta$。对这一项分配 Hölder 权
$$
             p_l=c_1 (l/r)^{\alpha-1/2-\eta}
$$
（这里权是指数的倒数），同一档有数项时各给一份。按 $c_1$ 足够小，三分量和所有档的权总和至多一半，余量给首项差。于是
$$
       \frac{a l |w_l(z)|}{p_l(l/L)^\eta}
                      \le C\varepsilon_*c_1^{-1}(l/r)^{3/2}.
$$
取 $\varepsilon_*$ 小于固定门槛，由 Jensen 与 (3)，
$$
 \log E_{N,0}\exp[J_N(e_0 a (b_l*w_l)/p_l)]
                     \le C n(r/l)^3(l/r)^3=C n .
$$
回到 (4) 按所有权加总，得到整批对数矩至多 $Cn$。因为此界已对任意有限 $n$ 一致，故允许在每一层先令 $n\to\infty$，得到所需[稀疏板条件](amplitude.md#两项检验)。

(1) 是低频实偏置压强的检验。只控制同一 Fourier 模式的零源二阶导数还不能替代 (1)，(2) 的方向也不允许这样反推。
