# 纯角方向的累积 Hessian 与一个复标量行列式

**研究推导，待复核。** 在 GG 的[无移除递推](../diagonal/stability.md#变量和局部界)取高度 $h$ 的相互作用。以下为有限环面上的估计，未将某个带移除区域的概率律识别成无移除积分。目的在于计算高处作局部角分部积分时，用到的真空二次项。除[常量背景的步积分](../diagonal/window.md)外，还要用逐站规范不变性。仅按支撑体积乘统一误差，在很多细层时不会给一致结论。

## 结论

记 $a_i=d5^{-i}$，$g_i=e\sqrt{a_i}$，$\epsilon=a_N$，$s=5^{N-h}\ge5$，细环面边长 $n$。沿用 [GG 的小数据解](../diagonal/profile.md)与[键平均](../diagonal/tree.md#在各级块树上置零)。取高度 $h$ 上仅含固定个非零键的实表 $w$，位置可随层和环面改变，$n/s\ge20$ 且满足原处方对环面的要求。取 $B$ 为满足 $Q_s B=w/s$ 的纯 Maxwell 线性临界解，用 GG 的 Landau 代表。也就是
$$
          F_h(0,uw)=(0,0,uB),\qquad A_s=\sqrt s\,B,
                       \qquad Q_s A_s=w/\sqrt s .
$$
这里 $u w$ 是实际角，未乘 $g_h$。令 $p_s$ 为细站的块平均，$P_s=s^3p_s^*p_s$，$\Theta$ 为 $B$ 的复合树相位，故总标量平均为 $p_s U_u$，$U_u=\operatorname{diag}\exp(iu\Theta)$。设
$$
 \begin{aligned}
     \alpha_s&=2\bigg/\sum_{l=0}^{N-h-1}25^{-l},\\
     K(u)&=\nabla_{uB}^*\nabla_{uB}
                  +\alpha_s s^{-2} U_u^*P_s U_u,\\
     \mathcal W_h(u)&=\sum_q
                 \mathrm{WW}(\mu,h)(q,F_h(0,uw)).
 \end{aligned}
$$
$\mathrm{WW}$ 的第二参数按[源码](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L108-L125)是高度 $h$，$\nabla_{uB}$ 为末端乘 $e^{iuB}$ 的键差。只需输入从 $N$ 到 $h$ 的各步有共同的局部类界、递推用原锐窗。特别可取共同配平点。对 $0<\eta<1$，有
$$
 \boxed{\qquad
      \left|\mathcal W_h''(0)-
          \left[\frac{d^2}{du^2}\log\det_{\mathbb C} K(u)\right]_{u=0}
             \right|
           \le C_{\eta,w}\big(g_h^{2-\eta}+a_h^2\big).
        \qquad}                                                     \tag{1}
$$
常数只需按非零键个数和上确界选取，与键间距离无关，$h$ 足够大后对 $n,N$ 一致。行列式只取**一个复分量**。正号来自真实步密度的负对数。保留经典负质量时，把 $K(u)$ 换成 $K(u)-4\kappa\epsilon^2 I$ 即可删去误差中的 $a_h^2$。

## 逐站消去小耦合

对 $j=h,\ldots,N-1$ 记 $i=j+1$，$P=K_{\rm win}^2(-\log g_i)^8$。在第 $i$ 至 $j$ 步，记 $S_{j,q}^z(V)$ 为[辅助耦合](../diagonal/contraction.md#带辅助耦合的实步积分)的单站步密度，对步前 $125$ 个子站求和后的量。$V$ 是高度 $j$ 的归一实角数据，标量为零。背景解按这份数据求取。$z$ 代替显式标签耦合 $g_i$，不改步前相互作用、经典真空参数 $x_0=\epsilon$ 和窗口。减零标签值后，经典指数保留 $z^{-2}$ 前因子，$z=0$ 用二次项延拓。记 $L_{j,q}$ 为
$$
          S_{j,q}^{g_i}-S_{j,q}^0
$$
对 $V$ 在零处的 Hessian。用 $d_j$ 表当前格上的周期最大范数距离。则
$$
 |L_{j,q}(v,v')|
       \le C_\eta g_i^{2-\eta}
            \exp[-c_\eta\max(d_j(q,v),d_j(q,v'))]                 \tag{2}
$$
对坐标键 $v,v'$ 一致，且 $L_{j,q}$ 的任一槽消去任意格梯度。

先在统一小实数据球上，按[单步密度偶性](../diagonal/insertion.md#单步密度的平方小量)，
$$
      |S_{j,q}^{g_i}(V)-S_{j,q}^0(V)|\le C g_i^2P^6 .
$$
为明确这里没有取质量导数，[步积分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStepW.lean#L81-L97)对固定背景的标签级数给每一站在 $|z|<c P^{-3}$ 的全纯性及一致界。经典一次项为零，归一后 $k$ 次项带 $z^{k-2}$，步前相互作用的 $k$ 次项带 $z^k$。同时令 $y\mapsto-y$、$z\mapsto-z$ 不改窗口及密度公式内每站平方和，故函数对 $z$ 为偶。用 Cauchy 得所述界。

另一方面对 $0<z\le g_i$ 实，$S_{j,q}^z$ 就是把[步参数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L100-L133)中的 $e_0$ 换为 $z/\sqrt{5^{N-i}}$ 后的真实步。$\mathrm{Loc}$ 的输入球、临界方程及结构等式均不依赖这个 $e_0$。故按[单步局部类](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L64-L80)，$S_{j,q}^z$ 在归一角的统一小复球内有界全纯，且[单开关](../diagonal/fluctuation.md#内部的-hessian-比较)给换动键 $v$ 付 $C e^{-c d_j(q,v)}$。这些界传至 $z=0$，因为在固定有限环面可先用全纯紧性，再用实球上的逐点极限确定；换动键的差也一样。两次 Cauchy 给 (2) 中不带小耦合的指数界。逐站规范不变性从同一实步传递，在零标量数据上对实格梯度平移不变，先对平移再对另一角求导得消梯度。

为保留小耦合，在实平面 $V=t v+t'v'$ 上取固定大整数 $m$，按网格间距 $g_i^{\eta/8}$ 用有限个函数值读取二阶混合导数。具体将 Taylor 多项式截到总次数 $m$，在 $0,\ldots,m$ 乘这份间距的张量格上用 Lagrange 插值。线性组合的系数和按绝对值至多 $C_m g_i^{-\eta/4}$，余项由复球给 $C_m g_i^{(m-1)\eta/8}$。同键可用同一参数化。取 $m$ 充分大，得到 $C_\eta g_i^{2-\eta/2}$ 的界。与纯指数界取几何插值即得 (2)。

## 对全部细层求和

置 $\lambda=5^{h-j}$，$q_*$ 表 $q$ 在高度 $h$ 的祖先，$D_q=d_h(q_*,\operatorname{supp}w)$。给定 $F_h(0,uw)$ 后，高度 $j$ 的数据为 $uV_j$。按[线性提升的行及一阶差分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L97-L118)，或用[小球与单开关](../diagonal/fluctuation.md#内部的-hessian-比较)，
$$
   |B(x)|\le C_w s^{-1} e^{-c D_x},\qquad
   |\nabla B(x)|\le C_w s^{-2}e^{-c D_x},\qquad
   |V_j(q)|+\lambda^{-1}|\nabla V_j(q)|
                           \le C_w\lambda e^{-cD_q}.                \tag{3}
$$
前两式 $x$ 在细格，$D_x$ 用同样的粗祖先。最后一式用 $V_j=(s\lambda) Q_{s\lambda}B$，梯度的两个均值相差 $s\lambda$ 个细步。所有这些解在零标量时由线性键方程给出，在每一高度对自己数据临界。

对每个 $q$ 可从 $V_j$ 扣去一个全局格梯度，使所得 $\widetilde V_{j,q}$ 满足
$$
   |\widetilde V_{j,q}(v)|
      \le C_{w,\delta}\lambda^2(1+d_j(q,v))
                  e^{-\delta D_q+C\delta\lambda d_j(q,v)}
$$
于任意充分小的 $\delta>0$。确实，在以 $q$ 为原点的格坐标中，用半径 $2/\lambda$ 内的截断函数乘 $V_j(q)\cdot x$，内半径 $1/\lambda$ 内截断为一，差分至多 $C\lambda$。内区用 (3) 的差分，外区用 $\lambda d_j(q,v)$ 有固定正下界和 $D_q\le D_v+C+C\lambda d_j(q,v)$。靠截断边界的固定步数可并入常数。环面足够大时该球不绕圈。

由 (2) 将两槽同时替换，再选 $\delta$ 充分小并对键求和。高度 $j$ 的总误差至多
$$
       \sum_q |L_{j,q}[V_j,V_j]|
           \le C_{\eta,w}g_i^{2-\eta}\lambda^4
                                  \sum_q e^{-2\delta D_q}
           \le C_{\eta,w}g_i^{2-\eta}\lambda .                     \tag{4}
$$
这里用了 $\sum_q e^{-2\delta D_q}\le C_\delta\lambda^{-3}\#\operatorname{supp}w$，允许几条非零粗键彼此极远。这可从 $h$ 一直加到最细层。按[逐层总和恒等式](../diagonal/insertion.md#定义与场界)展开 $\mathcal W_h$ 时，细层裸相互作用在此路径上是常量，逐站标量二次重排也不改总和。故只需计算所有 $z=0$ 的真实截断高斯步。

## 去掉高斯步的标签窗

记 $H_j(u)$ 为第 $i$ 至 $j$ 步的纯经典实标签 Hessian，背景如上。此处 $z=0$ 表示保留归一化后的二次型，未把原场强设为零。以 $y$ 记全部实标签。由[步密度的积分等式](../diagonal/window.md#复参数与统一无零盘)，
$$
           \sum_q S_{j,q}^0(uV_j)
         =-\log\int_{\mathcal D_P}
                       e^{-y^*H_j(u)y/2}\,\frac{dy}{(2\pi)^{\dim(y)/2}} .
$$
$\mathcal D_P$ 是[逐站圆盘和键区间](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L55-L70)的乘积。$H_j(0)$ 的谱在固定正紧段，协方差 $H_j(0)^{-1}$ 的行绝对和一致有界，见[步零背景界与逆的指数衰减](../diagonal/window.md#变动窗口的实参数代价)。还满足
$$
       \sum_{v,v'}\big(|H_j'(0)_{vv'}|+|H_j''(0)_{vv'}|\big)
                                                   \le C_w\lambda^{-3}.       \tag{5}
$$
这里 $v,v'$ 为标签。为证 (5)，把步能量按高度 $i$ 的站点分配。每项先对归一位移求两次导数，$g_i^2$ 与经典因子中的 $g_i^{-2}$ 抵消。各项为[有统一小数据球和单开关衰减的局部函数](../diagonal/fluctuation.md#内部的-hessian-比较)及固定范围的步核。自由键提升作用范围和系数有界。故每个固定阶偏导均以某常数乘到最远坐标距离的负指数为界。沿 $u$ 求导时至少有一项 $V_i$ 或 $V_j$，其绝对和由 (3) 至多 $C_w\lambda^{-3}$，其余用上确界。对站点和两个标签坐标求指数尾给 (5)。

在 $u=0$ 的截断归一高斯律中，所有单坐标有统一高斯尾。实际上给高斯乘实线性指数，完成平方后剩下平移后的 $\mathcal D_P$ 的高斯质量与原质量之比。该质量关于平移偶且对数凹，由对称凸性和对数凹函数取边缘仍对数凹，故比值至多一。这只用标准有限维高斯凸集不等式。对每个标签 $v$ 及次数至多三的坐标单项式 $D$，有
$$
   \mathbb E_P[(H_j(0)y)_v D(y)]
                 =\mathbb E_P\partial_v D(y)+O(e^{-cP^2}).
$$
在该标签所属的一维区间或二维圆盘内，先乘只在半径 $P/2$ 外变化、在 $3P/4$ 前已降为零的截断函数，分部积分无边界项。再以坐标尾、$H_j(0)$ 的行和及 Hölder 控制所有误差。左乘逆并递推，得到全部二次及四次坐标矩与未截断律相差 $O(e^{-cP^2})$，不随标签数增大。故用
$$
    \tfrac12\mathbb E_P(y^*H_j''y)
        -\tfrac14\operatorname{Var}_P(y^*H_j'y)
$$
计算二阶导数时，(5) 给去窗代价至多 $C_w\lambda^{-6}e^{-cP^2}$。因 $P=K_{\rm win}^2(-\log g_i)^8$，总和小于 $g_h$ 的任意固定幂乘相应常数。由 (4) 得
$$
      \mathcal W_h''(0)=
             \left.\tfrac12\partial_u^2\sum_{j=h}^{N-1}
                       \log\det_{\mathbb R}H_j(u)\right|_{u=0}
                   +O_{\eta,w}(g_h^{2-\eta}).                     \tag{6}
$$

## 同一个背景的逐步消元

在固定的有限格上，给定末层标量零和角数据 $uw$，用[逐级树规范](../diagonal/tree.md#在各级块树上置零)将 $uB$ 变为树上为零的代表。在内部各层标量都为零时，驻定角为该 Maxwell 解。关于角和标量的二阶交叉块为零，因为能量在全部标量同时反号下不变。角块是纯 Maxwell 的常二次型，不贡献角方向的对数导数。切换规范只将每个复标量数据按该层站角作正交旋转，键方向是平移，标签的体积因子不依赖 $u$。特别在每步改变自由键时，步内树相位不动。这里已去掉标签窗。

按[固定数据的 Schur 消元](../diagonal/tree.md#合并高斯消元)，每个实标签 Hessian 给出这一步相对于外部固定数据的主块，下一步用驻定能量的 Hessian 即相应 Schur 补。确实全驻定点的内层方程在任意较细高度成立，求导时各尺度的内部 Hessian 在 $u=0$ 可逆，有限环面上因而可在零邻域内依次求导。先消中间标量得
$$
              \tfrac{\alpha_s s}2\|p_s U_u z\|_2^2
$$
为细复标量 $z$ 的软钉。式中已撤回树规范，故有 $U_u$。细标量的其余二次项为
$\tfrac12\|\nabla_{uB}z\|^2-2\kappa\epsilon^2\|z\|^2$。标签单位换算及中间标量的高斯常数均不依赖 $u$。于是
$$
       \tfrac12\sum_{j=h}^{N-1}\log\det_{\mathbb R}H_j(u)
        =\log\det_{\mathbb C}(K(u)-4\kappa\epsilon^2 I)
                                      +\text{与 }u\text{ 无关的常数}.
                                                                    \tag{7}
$$
正定复 Hermitian 矩阵作为实矩阵时行列式为复行列式的平方，故右边没有额外的二分之一。由 (6) 已得带经典质量的结论。

## 去掉经典负质量

这一比较只在行列式上做。置 $K_\tau=K(0)-\tau I$，$0\le\tau\le4\kappa\epsilon^2$，$G=K_\tau^{-1}$，$D=K'(0)$、$E=K''(0)$。块 Poincaré 给 $K_\tau\ge c(\mathcal L+s^{-2})$，$\mathcal L=\nabla^*\nabla$，因为 $\epsilon s=a_h$ 充分小。且
$$
                       \sup_x\|G\delta_x\|_2^2\le Cs .             \tag{8}
$$
用 $G_0=(\mathcal L+s^{-2})^{-1}$ 有
$G=[I+G(\mathcal L+s^{-2}-K_\tau)]G_0$，方括号范数有界。$G_0$ 的列平方和由离散 Fourier 求和，$|p|\le s^{-1}$ 部分及其外每个二进环带分别至多 $Cs$ 与 $C/|p|$，即得 (8)。也可由[软钉核](../gauge/green.md#粗协方差和插值)读出。

用 $\|D_0\|_{\rm HS}$ 表矩阵的 Hilbert–Schmidt 范数。下列两项均至多 $C_ws^2$，
$$
                   |\operatorname{Tr}G^2 E|,\qquad
                   \|G^{1/2}D G\|_{\rm HS}^2 .                    \tag{9}
$$
先看磁 Laplace。二阶导数只在相邻点有 $B_b^2$，故矩阵元绝对和至多 $C_ws$，配 (8) 给第一项。对一阶导数使用
$$
      (D_{\rm hop}f)(x)
       = i\nabla^*\!\left[B_b(f(b^-)+f(b^+))\right](x)
                         -i(\nabla^*B)(x) f(x).
$$
这里 $\nabla$ 为末端减始端。$\|G^{1/2}\nabla^*\|\le C$、$\|G^{1/2}\|\le Cs$。用 (8) 逐行求和，所得第二项至多
$$
           C s\left(\|B\|_2^2+s^2\|\nabla^*B\|_2^2\right)
                      \le C_w s^2
$$
由 (3)。不能仅将角度一次导数按无差分矩阵取绝对值。

软钉项的前两阶导数分别含 $\Theta(x)-\Theta(y)$ 的一次或二次幂。由[复合树相位的逐层和](../diagonal/profile.md#平均相位和缩放)及 (3)，$|\Theta(x)|\le C_w e^{-c D_x}$。$P_s$ 只在同一块内有值且行和一，故两阶导数的逐行绝对和至多 $C_w s^{-2} e^{-c D_x}$。二阶导数用总绝对和和 (8)，一阶导数用每行绝对和的平方乘 $Cs$ 估计 $D_{\rm pin}G$ 的行平方和，再乘 $\|G^{1/2}\|^2$。这就补齐 (9)。

对 $\operatorname{Tr}(G E-G D G D)$ 求 $\tau$ 导数，得到
$$
            \operatorname{Tr}G^2 E-2\|G^{1/2}D G\|_{\rm HS}^2 .
$$
由 (9) 积分代价 $C_w\epsilon^2 s^2=C_w a_h^2$，证明 (1)。全部计算仅在固定端值的对数行列式上，尚需与粗格标量的响应合并才能读出物理磁通的修正。
