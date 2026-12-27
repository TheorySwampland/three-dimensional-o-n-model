# 与同协方差高斯报告比较的熵上界

**研究推导，待复核。** 三维最近邻零场单位球面，$N=3,4$。偶周期磁化率端点先取原温度周期热力学极限。用 $z=s^1+\mathrm i s^2$，$G(i,j)=\langle z_i\bar z_j\rangle$，$g_R=G(0,R e_1)$。在格距列上只要求对于所有要用到的固定倍数盒
$$
           G(i,j)\lesssim g_R
                  \left(\frac R{1+|i-j|}\right)^\rho,\qquad
                       1<\rho<2 .                                  \tag{1}
$$
[普通增长 (1)](../twoplane/regular.md#结论)给出 $3/2<\rho<2$ 二荷纪录上的这一假设。

在固定长方体的 $R$ 倍格点盒内用全部实轴，置
$$
       U_i=\sqrt{\frac2{R^3g_R}}\,s_i,\qquad
           A=\mathbb E U U^\top,\qquad Y_t=\sqrt t\,U+Z ,
$$
$Z$ 为独立标准高斯。以下矩阵记号中各格点带 $N$ 个坐标，迹与行列式包括全部颜色。对任意固定 $T<\infty$，有
$$
       \boxed{\quad
          \sup_{R,\ 0\le t\le T}
                D_{\rm KL}\big(\mathcal L(Y_t)\,\big\|\,
                                 \mathcal N(0,I+t A)\big)<\infty .
                   \quad}                                          \tag{2}
$$
无需 W。此处 $\operatorname{tr} A^2$ 可以发散，[相对纯噪声的熵估计](../fock/renyi.md)有一项相应的开销。以下直接抵消这项。

## 铁磁增键的行列式

在有限零场铁磁球面图上，允许 $U_i$ 为自旋乘任意非负定数。设 $J=J_0\otimes I_N$，$J_0$ 为实对称、逐元非负的格点表。若 $\|A^{1/2}JA^{1/2}\|_{\rm op}<1$，则
$$
    \boxed{\quad
      \log\mathbb E\exp\{\tfrac12 U^\top J U\}
              \le -\tfrac12\log\det(I-A^{1/2}JA^{1/2}).
          \quad}                                                    \tag{3}
$$
在 $uJ,\ 0\le u\le1$ 的归一权下写单轴协方差为 $V(u)$。沿途仍是零场铁磁图。单轴四点按两两配对上界，异轴两对的协方差非正，见[两块振幅比较](../../os/vector/cluster.md#振幅单调差与正链权)。因此逐项
$$
         V'(u)_{ij}
         =\frac12\sum_{k,l} (J_0)_{kl}
               \operatorname{Cov}_u(U_i^1 U_j^1,U_k\cdot U_l)
                         \le (V(u)J_0V(u))_{ij}.
$$
右端关于逐项非负矩阵逐项递增，$V(u)$ 始终逐项非负。对与等号解之差的最大正部用 Gronwall，$V(u)$ 逐项至多为同起点的等号解。后者是
$$
               A^{1/2}(I-u A^{1/2}JA^{1/2})^{-1}A^{1/2}
$$
的单色块，逐项非负性由 Neumann 级数。对配分对数的一阶导数积分即得 (3)。固定有限标签后可传到热力学极限。

## 两份后验补回各自的二次型

本节用任意有限维有界中心信号 $U$，协方差 $A$。$\Pi$ 为任意先验资料，报告噪声独立于二者。取
$$
     Q=\mathcal N(0,I+tA),\qquad
     H=t^2 A(I+2tA)^{-1},\qquad
     d=\frac{\det(I+tA)}{\sqrt{\det(I+2tA)}} .
$$
令 $U,U'$ 在给定 $\Pi$ 后独立同律。则
$$
 \boxed{\quad
    \mathbb E D_{\rm KL}(\mathcal L(Y_t\mid\Pi)\|Q)
        \le \log d-\operatorname{tr}(AH)
              +\log\mathbb E\exp\{U^\top(tI-H)U'\} .
         \quad}                                                     \tag{4}
$$
确实，写 $p_\Pi$ 为条件报告密度，$q$ 为 $Q$ 的密度，$\phi$ 为标准正态密度。在给定 $\Pi$ 后先按 $p_\Pi$ 抽 $y$，再独立抽两份**给定该报告**的后验 $u,u'$。对
$$
    \log\frac{p_\Pi(y)}{q(y)}
                     +\tfrac12(u^\top H u+u'^\top H u')
$$
应用指数的 Jensen，后项期望为 $\operatorname{tr}(AH)$。在指数的期望中，两份后验的分母被精确约去。剩下的两个先验变量对 $y$ 的积分为
$$
      \int \frac{\phi(y-\sqrt t\,u)\phi(y-\sqrt t\,u')}{q(y)}\,dy
         =d\exp\left\{t u^\top u'-\tfrac12(u+u')^\top H(u+u')\right\}.
$$
与补项相乘即得 (4)。此式不要求 $\Pi$ 给定后的协方差为确定矩阵。

## 一层的代价

回到 (1)。在一个法向厚度不超过 $lR$ 的格层组中取上述 $U,A$，层组可裁短。$l>0$ 取为仅依赖固定几何和 $T$ 的小常数，以下只需考虑 $R\ge 2/l$。给出相距至少 $\delta l R/4$ 的一张坐标真面为 $\Pi$，$0<\delta\le1/2$，只用距离 $O(R)$ 的面。由[整层条件独立](../../ising-ii/plane.md#整层-markov-性)，(4) 中的两份先验正是同一全格图上该层组及其镜像的自旋。联合协方差写成
$$
       \mathcal A=\begin{pmatrix} A&B\\ B&A\end{pmatrix},
                   \qquad 0\preceq B\preceq A ,
$$
因为 $B$ 是真面预测的协方差。三项费用为
$$
       \|A\|_{\rm op}\lesssim l,\qquad
       \operatorname{tr} A^3\lesssim 1,\qquad
       \operatorname{tr} B\lesssim (\delta l)^{-\rho}.              \tag{5}
$$
第一项用逐层行和，二维壳可和因为 $\rho<2$。第二项将单色矩阵放大到由 $C R^{-3}(R/(1+|x|))^\rho$ 给出的卷积核，截在固定倍数的 $R$。其 $\ell^{3/2}$ 范数至多 $C/R$，三重卷积在零点至多 $C/R^3$。第三项只用 (1) 的跨面距离。以下可取 $t\le T+1$，缩小 $l$ 保证 $(T+1)\|A\|_{\rm op}\le1/16$。

记 $J_+=tI+t^2 A(I-2t A)^{-1}$。逐项 $|tI-H|\le J_+$。在 (4) 最后一项中可换成 $J_+$，因为真实铁磁图上所有实色单项式的期望非负。用 (3)，其中
$$
         \mathcal J=\begin{pmatrix} 0&J_+\\ J_+&0\end{pmatrix},
           \qquad L=\mathcal A^{1/2}\mathcal J\mathcal A^{1/2}.
$$
有 $\|L\|_{\rm op}<1/2$，而 $\operatorname{tr}|L|^3\lesssim_T1$ 由 Schatten Hölder 和 (5) 得到，因为 $\mathcal A$ 等价于两块 $A\pm B$。所以
$$
 \begin{aligned}
    \log\mathbb E e^{U^\top(tI-H)U'}
        &\le \tfrac12\operatorname{tr}L+\tfrac14\operatorname{tr} L^2+O_T(1)\\
        &=\operatorname{tr}(B J_+)+\tfrac12\operatorname{tr}(A J_+)^2
                       +\tfrac12\operatorname{tr}(B J_+)^2+O_T(1)\\
        &\le \tfrac{t^2}2\operatorname{tr} A^2
                                  +C_T(1+\delta^{-\rho}).
 \end{aligned}
$$
此处 $\operatorname{tr}(B J_+)^2$ 表乘积平方后取迹，只需用 $\|J_+\|_{\rm op}^2\|B\|_{\rm op}\operatorname{tr} B$。$J_+$ 与 $A$ 可同时对角化，将 $J_+$ 换成 $tI$ 的二阶迹误差至多 $C_T\operatorname{tr} A^3$。

按各特征值计算，
$$
     \log d-\operatorname{tr}(AH)
                  =-\tfrac{t^2}2\operatorname{tr} A^2
                               +O_T(\operatorname{tr} A^3).
$$
合入 (4)，得到该层组在已给真面时，相对它自己的**无条件**匹配高斯的平均熵至多 $C_T\delta^{-\rho}$。

## 把间隔填回

沿第一轴以 $m=\lfloor lR\rfloor$ 个格层为一组，删去每组起始的 $\lceil\delta m\rceil$ 层，整体作均匀周期平移。只在 $\delta m\ge2$ 时用删层。保留的层组按第一轴顺序读，在前一个间隔内给出真面，第一组可在盒外给面。删层长度和取整可使所需最小距离为 $\delta l R/8$，仅改固定常数。

对任意逐坐标精度 $a\ge0$，用 $F(a)$ 表 $\sqrt a\,U+Z$ 相对其同均值同协方差高斯的熵，此处回到整盒。$a$ 也表示对角阵。令 $a=tI$，删掉的位置集合为 $S$，$D_S$ 为其对角投影。按匹配高斯的熵最小性，可先对各保留层组的匹配高斯之积作比较。熵的链式法则及条件 Jensen 使每项至多为上节给出真面后的费用，因为已读部分与当前层组在给定真面后独立。共 $O(1/l)$ 项，故
$$
                       F(tI-t D_S)\le C_T\delta^{-\rho} .           \tag{6}
$$
$\delta m<2$ 时取 $S=\varnothing$，直接用相对于白噪声的上界 $t\operatorname{tr} A/2\lesssim_T R^\rho\lesssim_T\delta^{-\rho}$。两种情形每个坐标被删概率都至多 $2\delta$。

给出回填的导数估计。沿任一 $a(u)=a_0+uD$，$0\preceq D\preceq I$ 为对角阵，记 $C$ 为报告后协方差，$B$ 为匹配高斯先验的报告后协方差，$f(u)=F(a(u))$。有 $\mathbb E C\preceq B\preceq A$，由最优线性回归。由[高斯创新的熵及协方差导数](../../ising-iii/plateau/information.md)，
$$
 \begin{aligned}
       f'&=\tfrac12\operatorname{tr} D(B-\mathbb E C)\ge0 ,\\
       f''&=\tfrac12\mathbb E\operatorname{tr}(D C D C)
                         -\tfrac12\operatorname{tr}(D B D B)
                               \ge-2\|A\|_{\rm op} f'.             \tag{7}
 \end{aligned}
$$
具体地，匹配高斯报告的熵减去真报告的熵等于高斯输入的互信息减去真实输入的互信息。增加精度 $duD$ 等于加独立噪声的一段观测，互信息导数为 $\operatorname{tr}(D\,\mathbb E C)/2$。均值鞅的扩散为 $C\sqrt D$，故协方差的均值导数为 $-\mathbb E C D C$。同样处理高斯。末个不等式先用平方凸性把 $C$ 换成 $\mathbb E C$，再用 $0\preceq DBD\preceq \|A\|_{\rm op}D$。这些是在固定有限盒上的公式。

整盒 $\|A\|_{\rm op}$ 一致有界。记 $F_*(t)=F(tI)$。在 (7) 先取 $a_0=tI-tD_S,D=D_S$，将导数从终点倒推到整个 $[0,t]$。用 (6) 并对平移平均，终点导数关于 $D_S$ 线性且各系数非负，得
$$
          F_*(t)\le C_T\delta^{-\rho}+C_T\delta F_*'(t).
$$
再取 $D=I$，有 $F_*'(t)\le C h^{-1} F_*(t+h)$，其中 $0<h\le1,\ t+h\le T+1$。取 $\delta=c_T h$ 充分小，
$$
            F_*(t)\le C'_T h^{-\rho}+\tfrac12 F_*(t+h) .
$$
由任一 $t\le T$ 依次取 $h_j=1/(2j^2)$，总步长小于一。固定 $R$ 时余项趋零，首项乘几何权可和，得 (2)。

整份推导中限制分量数的步骤是 (3)。实际只需上节跨两层组的耦合，允许它的对数配分上界多一项依赖 $\delta^{-1}$ 的固定次多项式。对角二次迹的系数则不能随分量数或所留间隙放大。
