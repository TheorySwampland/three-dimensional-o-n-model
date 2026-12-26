# 一对镜像磁窗的触面质量与单层线性预测

**研究推导，待复核。** 三维零场最近邻单位球面，固定整数 $3\le N<\infty$，在[偶周期点积磁化率端点](../../continuity/endpoint.md)先取[该温度的平移不变态](../../continuity/sphere.md)。本页把 W 的一个障碍压到固定磁窗上的单个实数。只对一对对称的非负窗比较，预测系数仍允许有符号。结论不要求预先知道可积二荷纪录或排除纯接触。

## 结论

定标前写 $X=\sqrt2s^1$，$V(i,j)=\langle X_i X_j\rangle$，$V(f,h)$ 为二点型，$z=s^1+\mathrm i s^2$。取与[相对增长判据](../continuation/ising/growth.md#只检验向右取近下确界的半径)相同的固定非负非零光滑切向窗，支在 $(-1/16,1/16)^2$。令 $R\ge4$ 为二进数，$f=f_R$ 为按该窗在高度 $-R/4$ 的格点概率，$\theta$ 反射高度，$P$ 为零层。置
$$
     B_R=V(f,\theta f),\qquad
     L_R=\sup_{\substack{0\ne a\ \text{有限支}\\
                           \operatorname{supp}a\subset P}}
                    V(f,a)^2/V(a,a).
$$
写 $H_R$ 为 $f\to f$ 普通桥触及 $P$ 的未归一质量。磁端权均取上述 $V$ 单位。定义
$$
      e_R=\frac{H_R+B_R-2 L_R}{B_R}.
$$
具体地，$H_R$ 可取触及 $P$ 任意有限方片的质量的热力学下极限，再将方片扩大到整层。先固定 $R$。不影响以下证明的是改用上极限。由[真面反射比较](../../continuity/real-wick.md#反射图和二阶球谐)及真面条件独立，
$$
           0\le H_R\le B_R,\qquad 0\le L_R\le B_R .
$$

假设 W，即自身方差归一的四点在所有极限均满足 Wick 式。则有
$$
 \boxed{\begin{aligned}
 &\liminf_{\substack{R\to\infty\\\rho\text{ 二荷纪录}}}
                \frac{H_R-L_R}{B_R}\ge0
                         &&(3/2<\rho<2),                            \tag{1}\\
 &\limsup_R e_R\le0
       \quad\Longrightarrow\quad
        X_{2R}/X_R\to4,\qquad p=x=2 .                              \tag{2}
 \end{aligned}}
$$
(1) 在任一统一纪录常数的无穷列上成立。这里 $g_r=V(0,re_1)$，$X_R=\sum_{Q_R}V(0,i)$，$b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle$，$p=\limsup\log_R(R^3b_R)$，$x=\limsup\log_R X_R$。(2) 还迫使按 $g_R$ 的全部磁核极限都是 $|x|^{-1}$。

特别地，$N=3,4$ 时 (2) 的右侧与[严格幂](../summable/strict.md)冲突。故对这两个分量，只须证明未定的**一对非负磁窗比较**
$$
                     H_R+B_R\le2L_R+o(B_R)                          \tag{3}
$$
即得[单窗四阶亏损的正上极限](../continuation/decay/one.md)。也可在 W 假设下证明 (3)。对更高分量尚须排除 (2) 的右侧。以下不把 (3) 用作无条件引理。

## 硬命中至少收回线性预测

沿任意所述纪录抽[磁链子列](../tensor/apply.md)。$G$ 为按 $g_R$ 的磁核极限，$G(e_1)=1$。令 $f_\infty$ 为 $f_R$ 的连续面概率极限，$\Sigma=\{x_1=0\}$，定义
$$
 \mathcal B=G(f_\infty,\theta f_\infty),\qquad
 \mathcal L=\sup_{a\in C_c^\infty(\Sigma)}
       \{2G(f_\infty,a)-G(a,a)\}.
$$
面窗按面元取势。由[纪录的普通增长](../twoplane/regular.md)及 $\rho<2$，对紧区内的面窗，定标核在小半径 $d$ 内的行和为 $O((d+1/R)^{2-\rho})$。所以 $B_R/g_R\to\mathcal B>0$ 且 $\liminf L_R/g_R\ge\mathcal L$。

反向取横频 $k$（坐标非零即可）。写 $c$ 为归一的连续切向窗，$G$ 的三维 Fourier 核为 $\int (|\xi|^2+\lambda)^{-1}\mu(d\lambda)$，置
$$
 s=\sqrt{|k|^2+\lambda},\quad dm_k=\frac{d\mu(\lambda)}{2s},
             \qquad A_j(k)=\int e^{-js/4}\,dm_k.
$$
由面行和，$A_0(k)<\infty$ 于非零 $k$。例如先在切向用高斯窗测试，得到 $\int(1+\sqrt\lambda)^{-1}d\mu<\infty$。按[逐横频投影 (6)](../continuation/ising/plane.md#一个正窗排除混合质量)，分母用 Fatou 下界，分子直接取极限，于是
$$
 \limsup_R L_R/g_R\le
       \int |\widehat c(k)|^2 A_1(k)^2/A_0(k)\,d^*k=\mathcal L,
 \qquad \mathcal B=\int |\widehat c(k)|^2 A_2(k)\,d^*k .             \tag{4}
$$
这里 $d^*k=dk/(2\pi)^2$。等号由紧支光滑窗的 Fourier 变换在权 $A_0$ 下稠密，取正交补再按分布反变换即可。

为处理单层起窗在法向没有 Fourier 衰减的问题，先将起窗平移至相距不超过 $\epsilon$ 的平行层，按光滑概率密度混合。此时所引公式直接适用，定标因子由 $X_R/(R^3g_R)\asymp1$ 调整，极限取当前 $G$ 的单位。起窗在磁范数下的误差先送格距再送 $\epsilon\downarrow0$ 趋零，见上面的面行和与分离核收敛。线性投影是收缩，故 (4) 适用于原起窗。Cauchy 得 $\mathcal L\le\mathcal B$，且严格递减的 $e^{-s/4}$ 说明只要磁谱有两种质量，这里就严格小于。

下面给出相反方向的路径估计。取非负紧支光滑面势 $v$。每步在面上付实际时间 $T_i$，全程乘
$$
      \exp\!\left(-\sum_{i\in P}
                           v(i/R)T_i/(R^2 b_R)\right).
$$
配分分母和真空均不变，损失不超过硬命中质量。由[薄磁端 (2)](../replica/roughend.md#结论)与[面钟逼近](../replica/flat.md#真时间的高矩)得
$$
 \liminf_R H_R/g_R
 \ \ge\
    \big\langle\sqrt{\alpha v}\,u,\,
         (I+\sqrt{\alpha v}\,G_\Sigma\sqrt{\alpha v})^{-1}
                                 \sqrt{\alpha v}\,u\big\rangle ,
 \qquad u=(G f_\infty)|_\Sigma .                                  \tag{5}
$$
这里 $G_\Sigma$ 为面核，$\alpha>0$ 为磁链常数。
确实先用体势，实际指数差由时钟一次误差支付。将厚度缩至零时，参考核按正算子二次型变分，至少可用任一固定连续面试探函数沿法向常延拓到薄层。为完整说明 (5)，以 $\alpha v$ 乘平滑法向概率测度作参考测度，算子是积分核 $G$，在其支撑上有一致行和。每个固定次数的卷积按小球行和和离对角收敛取极限，故多项式一致逼近 $(1+x)^{-1}$ 足以传递整个二次型。

对任一实 $a\in C_c^\infty(\Sigma)$，令 $v$ 在其支撑上为正。用 $a/\sqrt{\alpha v}$ 测试 (5) 的逆矩阵，得
$$
     \liminf_R H_R/g_R\ge
        2G(f_\infty,a)-G(a,a)-\int_\Sigma a^2/(\alpha v).
$$
在 $a$ 的支撑上令 $v$ 的下界趋向无穷，再取 $a$ 的上确界，得到 (1)。这里没有把实际停留时间的零原子直接传递到极限。还得到
$$
 \liminf_R e_R\ \ge\
       1-\mathcal L/\mathcal B                                     \tag{6}
$$
于所选共同极限列。多质量时 (6) 严格为正。

## 由一对窗推出所有尺度

设 W 和 (3) 都成立。首先，用 $H_R\ge0$ 得 $L_R/B_R\ge1/2-o(1)$。此处只需在[向右取近下确界的半径](../continuation/ising/growth.md#只检验向右取近下确界的半径)上用，因此有 $\delta>0$ 使
$$
            X_L/X_r\gtrsim (L/r)^{1+\delta}\qquad(1\le r\le L).
$$
向内截去固定大倍率后，壳和给 $g_R\asymp X_R/R^3$，亦可用[无纯接触的区间比较](../continuation/scales/interval.md#全部半径上的二荷比较)。由该文 (2) 对 $q_R=b_R/g_R$ 的次幂比较，取 $\epsilon<\delta$，有
$$
          b_r/b_R\lesssim(R/r)^{2-\delta+\epsilon}.
$$
故所有二进半径都满足某一 $3/2<\rho<2$ 的统一纪录式。现在才能在所有子列使用 (6)。由 (3) 必有 $\mathcal B=\mathcal L$，故只有一个质量。向外的 $X_L/X_r$ 下界排除正质量，因为极限核在半径 $D$ 的盒内积分至少按 $D^{1+\delta}$ 增长。因此全部极限为牛顿核。由盒内积分得 $X_{2R}/X_R\to4$，再用同一 $q$ 比较得 $p=x=2$，即 (2)。

这个证明允许将第一步的 $1/2$ 换成任意正常数。只要另有严格超线性相对增长，(3) 便只须在已经知道是二荷纪录的半径上用。

## 有限图上需要哪一项

在充分大偶周期图上取 $P_M=P\cap Q_{MR}$，$h=f+\theta f$。若[整组 Schur 比较 (1)](../fock/leaf.md#两种全图命题等价)的硬命中式仅对这份 $h$ 和这些有限方片成立，便有
$$
 \mu_{h,h}\{\gamma\cap P_M\ne\varnothing\}\le4 L_{R,M},
$$
$L_{R,M}$ 为对 $f$ 的方片最佳预测。这里反射在方片上固定每点。先固定 $R,M$ 取热力学极限，有限方片上的投影量收敛，因为极限 Gram 正定。再送 $M\to\infty$，两份跨面项各给 $B_R$，因为避开方片的跨面桥必须出盒，按[单桥触面估计](../continuation/energy/cost.md)质量趋零。两份同侧项给 $2H_R$。于是得到 (3)，允许先计 $o_R(B_R)$ 误差。对平面所有点逐点使用[单点比较](../fock/arm.md#结论)还不足以得到此式。

按真面条件期望 $\mathcal P$ 和面上线性投影 $\mathcal L_0$ 也可将 (3) 写作
$$
            B_R-H_R\ \ge\
                2\|(\mathcal P-\mathcal L_0) X_f\|_2^2-o(B_R).
$$
左侧是[触面比较](../../continuity/real-wick.md#反射图和二阶球谐)的余量，右侧要求它进一步支付非线性预测。由 (1)，在 W 的纪录上，这份余量至多支付一倍再加小量。这说明常数二的位置，以及只比较普通触面与镜像二点仍不足之处。

因此，还可把最后一式的系数二改成任何固定 $1+\epsilon>1$。确实用 $H_R\ge0$ 先得 $L_R/B_R\ge\epsilon/(1+\epsilon)-o(1)$，再由 (1) 迫使 $L_R/B_R\to1$，其余证明不变。
