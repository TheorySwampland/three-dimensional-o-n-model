# 带跳跃角的一步热权与最高失败层

**研究推导，待复核。** 用[移动小盒](pivot.md)的 $r,\epsilon,\mu=\epsilon/r,A,B,h,P_j,g_j,\ell_j$。设 $h<N$，令 $R$ 固定充分大，$A$ 支在重标半径 $C_0$ 以内，$C_0\ll R$。实际物理质量平方增量为
$$
               \nu+r^{-2}p,\qquad \nu\ge0,\quad 0\le p_x\le M .
$$
盒外 $\nu$ 在重标半径 $D+\delta$ 内为零，最细站表 $p$ 支在半径 $D-\delta$ 内，$8R\le D\le12R$，$0<\delta<1$ 固定。所有 $p$ 均可随周期及格距改变。本页先处理有此间隙的表。用 $\nu$ 作未加热插入的基线，活动内区仍是原 GG 的零增量轨道。以下 $A$ 或 $0$ 用 $\sigma$ 表示，确定键已取[各级块树](../convex/pole.md#确定联络的树规范)上的代表。物理角和确定角始终分读。

## 局部热权

记 $Z_j,U_j$ 为真空标量和圆周键，$X_j$ 为真空面主角除 $g_j$。取[局部作用](../lattice/stationary.md#行的定义) $\widehat D_j^\sigma$，不加确定 Maxwell 线性项。令 $C_j,d_j$ 为[一次修正 (2)](feedback.md#定义与结论)，用 $f=p$，常数容许固定因子 $M$。定义
$$
       L_j^\sigma=\frac1{2er^2}\sum_q C_j^{[\sigma]}(q),\qquad
                        b_j=\frac1{2er^2}\sum_q d_j(q) .            \tag{1}
$$
$b_j$ 在 $j<N$ 使用，与 $\sigma$ 无关。上标方括号的读法如下。

* 在各中心 $q$ 半径 $K\ell_j$ 的立方，用[径向真空小规范](../convex/patching.md#局部读数)，即原 $U_j$ 的实角 $B$，相应旋转 $Z_j$。允许 $|X_j|+|Z_j|\le C\ell_j^4$，子层整窗允许至 $C\ell_j^8$。
* 正常中心另使用确定角 $V_j$ 的小代表。若把它换成该代表的站旋转为 $\Omega_q$，读 $C_j$ 的数据取 $(g_j\Omega_q Z_j,B)$，**不在 $B$ 上加确定小角**。在例外中心取 $\Omega_q=1$，$\sigma=0$ 时全取一。数据在局部立方外延零。例外中心包括到中心或荷的格步距离 $D_j(q)$ 小于 $\ell_j^{L_0}$ 的位置，$L_0$ 固定充分大。所有尾截断的 $K$ 可按所需精度预先增大，真实锐窗再按[局部坐标比较](../convex/attach.md#局部比较所用的窗口)选择。$B$ 作层选择幂次时最后取得足够大，和本段局部实角的记号用语境区别。

由[读数界 (3)](feedback.md#定义与结论)，高度 $j$ 每份 $C_j^{[\sigma]}(q)/(2er^2)$ 及其在 $Z_j,B/g_j$ 的固定次导数均至多 $C P_j^{-2}\ell_j^C$，导数可带到该球的支撑限制。换真空小规范的误差可取 $g_j^J$，$J$ 任意预定大常数，由规范性、[小代表相配](localize.md#球心的读数)及尾估计。选径向树本身还保证原圆周站旋转下严格不变。总和至多 $C_R P_j\ell_j^C$。最细层严格有 $L_N^\sigma=\mu^2\sum p_x\rho_x^2/2$，故 $p$ 的参数无重排或线性化。

## 一个活动步

按[正活动层的两面估计](../convex/surface.md#正活动层的两面估计)，父层 $j$、子层 $i=j+1$。$d_{i,n}^\sigma$ 专指确定角的复行列式差，$d_{i,n}^0=0$，不同于 (1) 的热常数。在父表满足上述局部条件下，对真实正活动积分有
$$
 \boxed{\begin{aligned}
   -\log E_0\!\left[
      e^{-\widehat D_i^\sigma-L_i^\sigma}\mid\mathscr P_j\right]
       &=\widehat D_j^\sigma+L_j^\sigma+d_{i,n}^\sigma+b_j+O(\eta_j),\\
      \eta_j&=C_{M,R,\delta}\ell_j^C\left(g_j^{1/50}+P_j^{-1}\right).
 \end{aligned}}                                                     \tag{2}
$$
可在保留后续所需的小表事件时取同一下界，即期望至少为所示主项负指数乘 $e^{-C\eta_j}$。先固定 $R,M,\delta$，再送同列极限，$\sum_{j\ge h}\eta_j=o(1)$。此处及下文的幂次 $C$ 不需随 $R,\delta$ 增长。

先提出没有热权的[非驻定一步 (1)](../lattice/stationary.md#设置与结论)。余下用加了 $\widehat D_i^\sigma$ 的归一子律 $\mathbb P^\sigma_{\rm step}$。可另固定外部标签，取[正内区](../convex/edge.md#正真空的内区)深内的整块变量，令边界距全部 $A,p$ 支撑及其所需余量至少 $c\delta r$。在本步的比较窗上，$\mathbb P^\sigma_{\rm step}$ 可换成[严格凸的子作用](../convex/surface.md#正活动层的两面估计)的归一律，振幅对数误差 $O(g_i^{20})$，允许在非负积分内使用。变量为角极小提升加自由位移、以及实际复标量，曲率条件及局部坐标采用[曲率版一步](../convex/patching.md#父表只满足曲率条件的一步)。其 Hessian 下界 $cI$ 和指数行尾来自[确定角行的一致界](../lattice/stationary.md#行的定义)。下文均在这份凸律中计算局部均值。原实际窗不取跨区的共同规范。

**局部比较。** 写 $\ell=\ell_j$，取 $q$ 为父中心。若邻域内父子均正常，令 $\Delta_q=(1+D_j(q))^{-2}$。有
$$
 \left|E^\sigma_{\rm step}\frac{\sum_{x\in B(q)}C_i^{[\sigma]}(x)}
                                              {2er^2}
       -\frac{P_j[C_i] (q,X^{[\sigma]}_q)}{2er^2}\right|
      \le C P_j^{-2}\ell^C\Delta_q+O(g_j^{12}) .                   \tag{3}
$$
$X^{[\sigma]}_q$ 为上述给 $C_j^{[\sigma]}(q)$ 的数据，半径可固定倍扩大。

在父球取确定站旋转 $\Omega_q$，向子层按块常量复制，连同父子实际标量都这样转，但真空键不转。此时子层确定角在较小球也有 $C\ell^C\Delta_q$ 的实小代表。确实块树为零，父平均已小，块内和相邻块间各路差由固定个确定面控制，其界为 $C\ell^C\Delta_q$，见[局部配平](../convex/pole.md#确定联络的树规范)。该旋转与各子站正常行自己的旋转在共同球内只差常相位和 $O(\ell^C\Delta_q)$，因为站相位的逐键差小，可沿树累积。若端点太近导致余量不足，将该点并入例外。相应站数至多 $\ell^C$。

在这份坐标中，标量软钉不变，纯角作用也不变。将子作用和父数据 $X_q^{[\sigma]}$ 下无确定角的子作用比较。对球内每个标签，梯度差为 $O(\ell^C\Delta_q)+O(g_j^J)$。具体地，正常行的[标量能量及零标量项](../convex/attach.md#密度与两种读法)只须撤去上述小代表和小站相位差。经典部分至少有两个标量因子，可消去 $g_i^{-2}$，用小球导数即可，零标量作用不带该前因子。额外的磁核修正行用[局部差 (6)](../convex/magnetic.md#远离核心时的局部核)的第二式证明，局部实势为 $O(\ell^C\Delta_q)$，故其差及对标签的导数也在同一界内。只需到标记的距离大于固定大倍 $\ell$，内核半径已足够。行和由指数尾支付。半径更远的标签可以固定在外部，或将参考数据在更大同心球外延零，中心局部期望只差 $O(g_j^J)$。这里利用 $\ell^C\Delta_q$ 的小量，未将每行先换成纯高斯再各付一次 $O(g_j)$。

两侧在标量和角坐标中的窗中心可有不同平移。按[局部窗口的第三条](../convex/attach.md#局部比较所用的窗口)，先在各自全律将比较球缩至共同的乘积窗，固定远标签后沿实作用插值。每个局部期望的误差由上述梯度差乘所读函数的导数和控制，球外用指数尾。参考侧恢复全无移除步时，子端的绝对坐标和[标签坐标](localize.md#球心的读数)只差固定平移和圆盘旋转，软钉及块树相同。读数自身的旋转差按 (1) 后的局部界支付。由此得 (3)。纯平坦的 $\sigma=0$ 在内核处也无需阵列改动，以下允许两份都在例外中心只用绝对上界。

**指数误差。** 在测试支撑上 $\sum_q \Delta_q\le C_R P_j$，例外中心每份只付 $P_j^{-2}\ell^C$。合 (3) 与[修正后的逐点抵消 (3)–(4)](feedback.md#定义与结论)，
$$
       |E^\sigma_{\rm step}L_i^\sigma-L_j^\sigma-b_j|
                             \le C_R\ell^C(P_j^{-1}+r a_j)+O(g_j^4).
$$
对较大精度尾的求和只用 $P_j\le Cg_j^{-2}$。在整步凸窗上 $L_i^\sigma$ 的各标签一、二阶导数行和至多 $C P_j^{-2}\ell^C$，因为每个标签最多影响 $C\ell^C$ 个局部球，径向实角的站相位只读球内固定树路。故沿任何 $0\le s\le2$ 乘上 $e^{-s L_i^\sigma}$，总 Hessian 仍至少 $cI/2$。按[凸窗二次界](kernel.md#统一凸性与局部协方差)，
$$
    \sup_{0\le s\le2}{\rm Var}_{s}(L_i^\sigma)
           \le C_R P_j^3(\ell^C P_j^{-2})^2
           \le C_R'\ell^{C'}P_j^{-1}.
$$
沿 $s$ 积分即给 (2)，也给额外密度除以均值的二阶矩为 $1+o(1)$。所以[保持历史的子步事件](../convex/surface.md#正活动层的两面估计)仍只损失小于任意幂的条件概率，由 Cauchy–Schwarz 即可。父子共同小曲率及标量中心的固定步收缩用原事件本身，无须新判定带热权的极小点。

## 恢复两面和归一概率

记 $\mathsf m_k$ 为停止在 $k$ 的正活动终点边缘，按基线 $\nu$ 的全配分归一。内区在间隙之前，移除壁、标签及守卫所需余量放在宽 $2\delta r$ 的间隙内。令 $\mathbb Q_{\sigma,p}$ 为带 $\sigma$、质量为 $\nu+r^{-2}p$ 的真实律，取真空增广。写
$$
 \begin{aligned}
      Z_{\sigma,p}
         &=E_{\nu,0}\!\left[e^{-L_N^0}
                       \frac{H(\rho,\theta+\sigma)}
                            {H(\rho,\theta)}\right]
             = Z_{0,p}\,H_{\nu+r^{-2}p}(\sigma),\\
      c_{k,\sigma,p}&=
           Z_{\sigma,p}^{-1}
             \exp\!\left(-\sum_{i>k}d_{i,n}^\sigma
                         -\sum_{j=k}^{N-1} b_j\right),\\
              d\omega_{k,\sigma,p}
          &= c_{k,\sigma,p} e^{-\widehat D_k^\sigma-L_k^\sigma}
                                                          d\mathsf m_k .
 \end{aligned}                                                     \tag{4}
$$
$H(\rho,\theta)$ 表跳跃权。本页 (1) 的 $d_j(q)$ 未包含在任何 $d_{i,n}^\sigma$ 内。沿用[终点好集](../lattice/interior.md#各层正权和小盒) $G_k(C)$ 的真实条件和逐点 $|Z|+|X|\le C\ell_k^2$。在此集的任一可测子集 $E$ 上，(2) 几何求和及[逐步保留](../convex/surface.md#正活动层的两面估计)给
$$
        \mathbb Q_{\sigma,p}(\mathcal U_E)\le
                e^{o(1)}\,\omega_{k,\sigma,p}(E)
             \le e^{o(1)}\,\mathbb Q_{\sigma,p}
                                      \{\text{终点在 }E\}.           \tag{5}
$$
$\mathcal U_E$ 要求起初的正标记通过、相关更细层满足实际守卫以及终点在 $E$。第二侧由保留每一步的子事件所得。真实与替代最细作用差仍用[多荷一步的末层误差](../lattice/many.md#一步估计)，热权在最细恰相同。

先估归一常数。由 (5) 的第二侧用 $\sigma=0$，$\mathsf m_k(G_k(C))\ge1/2$ 对充分大的 $C$ 成立，且 $|L_k^0|\le C_R P_k\ell_k^C$。故 $\log c_{k,0,p}\le C_R P_k\ell_k^C+C$。由[有限格物质特征的质量序](../gauge/crossover.md#不同质量下的正核)，$H_{\nu+r^{-2}p}(A)\ge H_\nu(A)$。于是按[未加热权的常数界](pivot.md#可插入中间层时)，
$$
            \log c_{k,A,p}\le C_R P_k\ell_k^C
                             +C(1+k)+C\ell_h^C P_h^2 .              \tag{6}
$$
后一个估计可在间隙内另外只对 $A$ 做一次无热权截断，常数的定义与选壁无关。

**守卫。** 对 (4) 的未乘 $c_{k,\sigma,p}$ 的密度，[带权面上界 (3)](../lattice/interior.md#带权上界和拉回守卫)的右侧指数只须增加 $C_R P_k\ell_k^C$，在 $G_k(C)$ 上直接舍掉热权即可。这已为 $\ell_k^C\min(P_k^2,g_k^{-8/3})$ 吸收。$J_k=\lceil\min(P_k^{9/10},g_k^{-17/18})\rceil$ 仍使 $J_k^3$ 压倒此项和 (6)。对[单面平移](../convex/split.md#局部平移) $B\mapsto B-tg_k w$，新权的对数变化至多
$$
              C |t|P_k^{-2}\ell_k^C\|w\|_1
                       \le C' |t|P_k^{-2}\ell_k^{C'} J_k=o(1)
                  \qquad (|t|\le\ell_k^2).
$$
比较时用扩大终点集，沿路径径向树始终保留同一局部实支。故两部分单面尾仍成立。最细面使用[小方差分割 (3)](pivot.md#只让小方差余项支付配分比)，所需的 $-\log H_{\nu+r^{-2}p}(A)$ 由质量序及未加热权的界支付。各级理想标量的比较对非负增量无上界要求。

几何上，$\sum_{k\ge h} a_k J_k=o(r)$，固定 $\delta$ 后可把最高失败的各圈选在间隙与所需区域之间，允许改变间隙中实际标记的位置。若单次比较需实势延拓，可用固定倍立方内闭面反射及线性截断，再把支撑在 $A$ 附近的部分留在原盒中央，常数可依赖 $R,\delta$。条件密度与单面变分的最小余量仍大于 $cJ_k$ 格步。按[最高失败层](../convex/upper.md#拉回律的局部守卫)求和，得到 (5) 第一侧的 $\mathcal U_{G_h(C)}$ 概率为 $1-o(1)$。因此对 $C$ 及任一固定更大常数都有
$$
                \boxed{\quad
               \omega_{h,\sigma,p}(G_h(C))=1+o(1).
                         \quad}                                    \tag{7}
$$
这两份正密度只在深内区比较，外部和保留数据不作改权识别。接下来只需在 (7) 的终点做标量高斯积分。最细层直接停止的情形不使用 (2) 或 (7) 的递推。
