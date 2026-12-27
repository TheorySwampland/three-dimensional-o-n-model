# 把内端首标量的一次向量系数传到固定外距

研究推导，待复核。沿[内端序列 (3)](orbit.md#靠内端找到首标量)，写 $N=N_i$，$r=r_j$，$s=[rN]$，先送 $i$ 再送 $j$。$a_l=\sqrt{g_l}$。记 $X(y)=X_i(y)$，位置按 $N$ 格为一，$A=A_i(r)$ 是半径 $rN$ 的预测范数。内端不动场 $P_-$ 的 $\Delta,d,c_\varepsilon$ 均只用于下述系数。对任一坐标单位向量 $e$ 令
$$
 \begin{aligned}
     \lambda &= c_\varepsilon d/(2\Delta)>0,\\
     B_{i,j}&=\frac{X(re)-X(-re)}{2A}\,\frac{z_0}{a_s}
                    -\lambda\,\frac{z_{se}-z_{-se}}{2a_s}.
 \end{aligned}
$$
各中心取整保持关于零的反射。对固定 $0<c<1$ 和任意有限 $p$，
$$
 \boxed{\quad
   \lim_{j\to\infty}\limsup_{i\to\infty}
      \frac{a_s}{r a_N}
       \left\|p_{\lfloor cN\rfloor} B_{i,j}\right\|_{L^p(Q_{4\lfloor cN\rfloor}^{\rm free})}
        =0 .
       \quad}                                                       \tag{1}
$$
这里 $p_n$ 给定方盒壁。此估计将符号差除以 $r$ 后仍保留小量。只作固定场中的算符乘积展开并不能直接交换这两个极限。

## 从 $s$ 起的统一上盖

令
$$
                   b(l)=\frac{s}{l}\frac{a_l}{a_s},\qquad l\ge s .
$$
有[传递条件 (1)](transfer.md)，可取 $\zeta=7/4$。先给 $B=B_{i,j}$ 在起始半径证明[条件 (3)](transfer.md)的每一固定阶版本。对 $X(\pm re)/A$ 和 $z_0/a_s$ 的乘积，先展开平移差分。对各个差分项在两中心半径 $\lfloor s/16\rfloor$ 的各自固定壁上预测。有限次位移不会使两个支撑相交。第一端用[内端历史](orbit.md#靠内端找到首标量)，第二端用[磁腿全阶差分](../../../ising-to-o-n/work/xy-cft/aperture/kernel.md#完整外部预测)，故乘相应次幂的 $s$ 后，在当地自由参考下有任意固定阶矩上界。实际使用时 $i$ 充分大，起始窗宽 $s_i=o(s)$。所有固定半径比在这里都只取一次。以共同大壁作外测，用单向切盒、Hölder 和 Jensen 得所求起始界。单磁点差用同样步骤。位置差分一直作用在原格读数上，不对移动后的条件核形式微分。

$B$ 对内部同时反号奇，对垂直 $e$ 的过零坐标镜面也奇。后者用到 $X_i$ 的两枚窗各为径向。先将 $B$ 换成 $p_{4s}B$，保留两个奇性和一致的当地三阶矩。对足够远的另一轴反射范数，两个支撑的局部投影后配对不变。由[双奇预测 (1)](../../../ising-to-o-n/work/xy-cft/oddgain/magnetic.md)，
$$
          t_h(B)+m_h(B)\le C b(h)\qquad(h\ge C_0 s).
                                                                    \tag{2}
$$
用在本温度只需该文的[两阶相对幂、单镜与分箱](../../../ising-to-o-n/work/xy-cft/oddgain/mirror.md#结论)，对应[同温度原格输入](../thresholdshell/inherit.md)。$\nu_{4s}$ 为 $Q_{32s}$ 的自由律，故上段起始估计足够。现在[有限矩传递 (4)](transfer.md)给每个固定 $p$，
$$
                  \|p_l B\|_{L^p(Q_{4l}^{\rm free})}\le C_p b(l)
                                        \qquad(C_1s\le l\le N).     \tag{3}
$$
也可换用更大自由盒。相继极限中的常数与 $r$ 无关。

## 先看放大固定倍的球

固定 $K>16$。$P_{Ks}B$ 是欧氏球外预测，在 $s$ 单位中有强二阶极限，恰是 $P_-$ 里
$$
         \frac12(\varepsilon(e)-\varepsilon(-e)) Z(0)
                         -\frac{\lambda}{2}(Z(e)-Z(-e))             \tag{4}
$$
在半径 $K$ 球上的向量。严格地，在任一反例对角上，按 (3) 在 $K$ 球内的较小方壁先预测，再用截断、[强磁分箱和投影](history.md#范数的保留)，得其预紧性。若 $K$ 还不够大，只需用起始估计。与球外互离磁窗多项式配对时，可对 (4) 的两中心分别换用相隔的小球外预测。第一端按[内端首标量](orbit.md#靠内端找到首标量)有强二阶极限，第二端是磁单点的球面代表。后者也可直接由磁腿预测各阶矩、同一分箱及已知分离磁核得到。各项可用一致高矩通过乘积，故配对为 (4) 的配对。球外磁窗多项式稠密，给出所说识别。

在 $P_-$ 中，(4) 的能量不超过 $\Delta+1$ 的部分为零。确实对两个方向作差只留奇自旋，因两输入都是真空间标量，转动 $e$ 的各球谐按自旋分解。自旋一以上的非标量初级能量至少二。由[单位荷底层单重](../../../ising-to-o-n/work/xy-cft/surface/curvature.md)且 $\Delta+1<2$，此带奇自旋只可能是 $P_e Z$。这里 $P_e$ 表平移生成元。按[首标量融合 (6)](../../../ising-to-o-n/work/xy-cft/oddgain/control.md#首标量可以在任一磁腿旁测试)，第一项在该方向的系数恰为 $\lambda$，第二项消去它。也可直接将三点
$$
                 c_\varepsilon |w-e|^{-d}|w|^{d-2\Delta}
$$
在 $|w|$ 大时与 $|w-e|^{-2\Delta}$ 的一次角项相比。因带有限维且球外转移是径向热，(4) 在 $K$ 球上的范数为 $o(K^{-1-\Delta})$。对每个固定 $K$，$b(Ks)\to K^{-1-\Delta}$，从而
$$
    \lim_{K\to\infty}\limsup_{j\to\infty}\limsup_{i\to\infty}
          \|P_{Ks} B\|_2/b(Ks)=0.                                   \tag{5}
$$

## 转为自由参考并继续传递

在全格取 $l=\lceil 2Ks\rceil$。方壁是欧氏 $Ks$ 球外的记录，故 $\|p_l B\|_2\le\|P_{Ks}B\|_2$。由 (5)，$p_l B/b(l)$ 在全格依次依概率趋零。由[自由盒反向一致可积 (1)](../../../ising-to-o-n/work/xy-cft/smoothing/box.md#定理)改为 $Q_{8l}$ 自由图时仍依概率趋零。这里观测只用一层，所需的几何比固定，所引证明只用同温度 H。由 (3) 取四阶再插值得
$$
     \lim_{K\to\infty}\limsup_j\limsup_i
                  \|p_l B\|_{L^3(Q_{8l}^{\rm free})}/b(l)=0 .
$$
对这个支在 $Q_l$ 的读数第二次使用[双奇预测 (1)](../../../ising-to-o-n/work/xy-cft/oddgain/magnetic.md)，这次只需它的 $m$ 项，故
$$
           m_n(B)\le C\frac{b(n)}{b(l)}
                         \|p_l B\|_{L^3(Q_{8l}^{\rm free})}
                                      \qquad(n\ge2l).
$$
取 $n=\lfloor cN\rfloor$，对固定 $K$ 先在 $j$ 大时保证 $n\ge2l$。所以 $m_n(B)=o(b(n))$，再用 (3) 任一较高阶插值。因 $b(n)\asymp_c r a_N/a_s$，即为 (1)。
