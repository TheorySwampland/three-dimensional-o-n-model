# 有限熵密度下同时逼近许多盒的联合读数

**研究推导，待复核。** 沿用[全轴压强](bulk.md)的有限环面，物理体积 $V=(dM)^3$，$|t|\le T_0$，高度 $N>H$。$\mathbb P_t$ 表示含全部原向核的实际增广律。按固定 $D\in d\mathbb N_{>0}$ 将环面铺为物理边长 $D$ 的立方 $B$，$D/d$ 整除 $M$。在每个 $B$ 内取紧支光滑实测试 $f_B,h_B$，支撑距边界至少固定的 $\delta>0$，上确界和一阶导数一致有界。可以来自不同的模板。热场 $T_N$ 先用本环面 $t=0$ 的均值，$Y_N=J_N/c_e$，$c_e=e/(2\pi)$。

## 结论

令 $\nu$ 是任意增广概率，满足
$$
         \nu(E_H)=1,\qquad
        \operatorname{Ent}(\nu\mid\mathbb P_t)\le C_0 V ,          \tag{1}
$$
其中 $E_H$ 是[高处全部窗口事件](guard.md#结论)。取
$$
    \mathcal T_H(f_B)=S_H^\flat(f_B)-\mathbb E_0 S_H^\flat(f_B),
$$
见[热场恢复](reconstruct.md#一步的局部误差)。取 $\mathcal Y_H(h_B)$ 为[帐篷有限和](unique.md#回到真实磁通)中的粗面相位读数，使用原网格，峰值采样系数由 $h_B$ 给出。它们都只读高度 $H$，无须按各盒方向另取网格。则
$$
 \boxed{\quad
    \frac1V\sum_B \mathbb E_\nu
       \left[|T_N(f_B)-\mathcal T_H(f_B)|
              +|Y_N(h_B)-\mathcal Y_H(h_B)|\right]
                \le C\big(a_H^{1/24}+\epsilon/a_H\big).
       \quad}                                                       \tag{2}
$$
常数可依赖固定的物理参数、$C_0,D,\delta,T_0$ 与测试界。不要求 $\nu$ 平稳、反射正或有隙。

## 熵与逐层涨落

由 Jensen，$\mathbb E_\nu X\le\operatorname{Ent}(\nu\mid\mathbb P)+\log\mathbb E_{\mathbb P}e^X$。对 $\log(d\mathbb P_t/d\mathbb P_0)$ 用此式，按[齐次压强界](../gauge/thermal.md#从压强到全部紧支窗)有
$$
 \operatorname{Ent}(\nu\mid\mathbb P_0)
   \le 2\operatorname{Ent}(\nu\mid\mathbb P_t)
        +\log\frac{Z(2t)Z(0)}{Z(t)^2}\le C V .
$$
设 $i=j+1$、$a=a_j$，$H\le j<N$，$R_j$ 用[实际步替换](localize.md#定义)的记号。每盒给一个任意正负号，合并后的测试表仍有固定上界。按该页 (1)，在 $\mathbb P_0$ 下把所有符号选择的指数相加，得到
$$
    \log\mathbb E_0\exp\left(c a^{-1/10}
                    \sum_B\left|\sum_q R_j(q;f_B)\right|\right)
                                                      \le C V .
$$
故在 $\nu$ 下这些绝对值的和的期望至多 $C a^{1/10} V$。只付了一次每物理体积的熵，在随后逐层求和时乘的是可和的 $a^{1/10}$。

在 $E_H$ 上，由[窗口内参考解](cut.md#窗内可容许性)从 $H$ 往细处启动[全部实际标签的参考界](history.md#全部窗口内的小参考场)。确实球内参考解的场界
$2a_H^{\rm ref}+3C_m r_H g_H t_H$ 在该页记号下至多 $\mathrm{Usz}(K,H)$，曲率已有规定界。其后每步均为无保留的实际窗口，移心为零。因而对 $H\le j\le N$ 有
$$
       g_j |z_j|\le C\sqrt{g_j}\ell_j^9,\qquad
        |\arg U_j(\square)|\le C g_j\ell_j^9.                        \tag{3}
$$
所有[径向折叠截断](localize.md#定义)在实际球中均不起作用，最细裸量也没有截断。又最细真面为主值且 (3) 给所有面主角小于 $1/100$，逐步用[小角平均](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtAvg.lean#L36-L68)，得 $\arg U_j(\square)=g_j X_j(\square)$。

## 同时控制小规范的失败盒数

固定 $j$。每个 $B$ 中取一枚 $j$ 层格点闭方盒，包含测试支撑及其 $\delta/3$ 邻域而距 $B$ 边界至少 $\delta/4$，对大 $H$ 可以同时做到。将 $X_j$ 限在此方盒上，通过三轴格面反射得到双边长周期格上的闭二形式 $\widetilde X_j$。这里按二形式拉回。每个立方仍闭，因为位于某个完整反射盒内。每一面分量沿其面内的一轴反射变号，故它的周期均值为零。每个原面最多复制八次。取
$$
                      A=D_{\rm lat}^*\Delta_+^{-1}\widetilde X_j
$$
如[实势公式](reconstruct.md#局部小规范)。则 $D_{\rm lat} A=\widetilde X_j$。该盒每个 $A$ 坐标是最细真面的线性函数，系数平方和至多绝对常数。因为周期逆的一行按 Fourier 求和有一致平方界，反射操作范数至多 $\sqrt8$，真面平均为收缩。按[迭代面平均式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtForm.lean#L82-L136)，求该线性函数只读原物理盒 $B$ 内的细面，所需外扩至多 $3a_j$。

记 $N_j^{\rm bad}$ 为有任一坐标满足 $|g_j A|>a^{1/8}$ 的盒数。对不同盒各取一个给定坐标及符号，因系数支撑不交，[次高斯界](../gauge/source.md#极限和全阶界)给所选 $k$ 个带号坐标同时超界的概率至多 $\exp(-ck a^{-3/4})$。每盒坐标选择至多 $C a^{-3}$，求并后仍可减小 $c$。展开盒指标的指数积，得
$$
   \log\mathbb E_t\exp(c' a^{-3/4}N_j^{\rm bad})\le C V,\qquad
               \mathbb E_\nu N_j^{\rm bad}\le C a^{3/4} V .         \tag{4}
$$
这里没有对不同盒施加概率独立性，只是使用线性表支撑互离。

## 齐次抵消的盒误差

记
$$
       W_{j,B}=\sum_q\big(P_j^\flat(q;f_B)
                      -P_j(q,0;f_B)-C_j^\flat(q;f_B)\big).
$$
在非失败盒内，$g_j A$ 给出一份上确界至多 $a^{1/8}$ 的实小规范。由 (3)，可以将标量在同一规范下设在该盒内，延出盒外取零。按[局部规范比较](reconstruct.md#在同一张表上抵消)，每站只付可忽略的 $Ce^{-cK\ell_j}$。在[齐次抵消 (6) 的证明](kernel.md#齐次抵消与平滑测试)中把 $\|U\|_\infty\le C a^{1/5}$ 改为 $C a^{1/8}$，所得
$$
                          |W_{j,B}|\le C a^{1/24}
$$
来自 $1/8-1/12=1/24$。

在失败盒内用
$$
           |D_j(q,U;f_B)|
                       \le C a^{2-1/12}\|U\|_\infty^2.              \tag{5}
$$
证明是对[单步修正 (4)](kernel.md#单步修正)再取一个实数据导数，仍有 $Ca g_{j+1}^2\ell_j^C$，在原证明多取一次导数，局部累积量阶数只多一，全部指标求和方法相同。对[密度的实导数](insertion.md#单步密度的平方小量)取二阶时，同一插值对固定两阶给 $C a^{2-1/12}$，保留到两坐标中较远者的指数尾。对所有坐标求和即有上确界方向二阶界。零点无一次项，因为常相位消去标量线性项，共轭消去键线性项，$P_j$ 的同一对称性由标签共轭换元得到。这就证明了 (5)。用各站自己的径向折叠数据，$\|U\|_\infty\le C a^{1/5}$，故一盒的绝对值至多 $C a^{-41/60}$。结合 (4)，其平均代价至多 $C a^{1/15}$。综上有
$$
                \sum_B\mathbb E_\nu |W_{j,B}|
                                           \le C V a^{1/24}.
$$

逐层相加至 $N$，得 $S_N^\flat(f_B)-S_H^\flat(f_B)$ 与
$\sum_{j=H}^{N-1}\sum_qP_j(q,0;f_B)$ 的平均绝对误差至多 $C a_H^{1/24}$。同一确定项在 $\mathbb P_0$ 下由[单盒公式 (2)、(4)](reconstruct.md#在同一张表上抵消)得到。此时最细截断的均值误差在每层的充分大环面上为 $O(a_N^{1/10})$，由[定层尾和统一层极限尾](density.md#结论)及平移对称。扣回这个均值，得 (2) 的热场部分。

## 磁通读数

在 $E_H$ 上 $\mathcal Y_H$ 已是 $X_H$ 的真实线性组合。每个 $Y_N(h_B)-\mathcal Y_H(h_B)$ 的相应线性表平方和开方至多 $C(a_H+\epsilon/a_H)$。确实[帐篷插值](unique.md#回到真实磁通)对光滑测试的每点误差为 $O(a_H)$。一轴的两次均匀离散偏移之和的概率，乘 $R=a_H/\epsilon$ 后，等于帐篷在格点右移 $1/R$ 处的值。面心的半步调整至多再付 $1/R$，法向取半开小区间。每个面只遇到固定个基函数，故得到相同的系数范数误差。各物理盒的这些线性表亦互离。在 $\mathbb P_t$ 下将各盒符号组合的指数矩相加，用参数 $(a_H+\epsilon/a_H)^{-1}$ 及次高斯界，得对数上界 $CV$。由 (1) 的熵不等式传至 $\nu$，即得 (2) 余下部分。
