# 任意停时以后的可见续路

**研究推导，待复核。** 取[符号轴的时间切口](cut.md)的三维零场最近邻单位球面、固定有限 $N\ge3$、偶周期磁化率端点、该温度的周期热力学极限、W 及可积二荷纪录。先在固定格距取热力学极限，再送格距。允许无限总质量的 Yukawa 谱及非零的独立余张量。无需规定停时以前的区域。

以下结论也适用于 $3/2<\rho<2$ 的宽二荷纪录，由[共用带场角图 (1)](angle.md#结论)代替符号轴切口即可。

## 结论

非负非零起窗 $w$、非负终窗 $h$ 取光滑紧支体窗，定标按[切口 (1)](cut.md#结论)。未归一普通桥为 $\mu_{w,h}$。保留[两刀的可见坐标](../onset/visible.md#取限与结论)，即起终位置、时长 $T_R$、时间与位置的联合占用
$$
       \eta_R(ds,dx)=\mathbf1_{0<s<T_R}\,ds\,\delta_{I_s}(dx).
$$
任一弱极限有右连续有左极限的代表 $X:[0,T]\to\mathbb R^3$，且 $T>0$ 有限，$X_0$ 为起点，$X_{T-}=X_T$ 为终点。$Z$ 为[含死亡的换时布朗运动](../polar/jordan.md#参考段及相互奇异)，势核 $\alpha G$，寿命 $\partial$，$\alpha>0$。定义从 $z$ 发出的参考测度
$$
       \mathcal B_h(z;F)=\frac1\alpha
        \int_0^\infty\mathbb E_z\left[
            \mathbf1_{t<\partial}h(Z_t) F(t,Z_{[0,t]})\right]dt ,
                     \qquad \mathcal B_h(z;1)=p_h(z)=G*h(z).
$$

可取任意随格距变化的真实停法，成功记 $\sigma_R\le T_R$，报告 $\omega_R$ 取值于紧度量空间，只读**实际**桥的起点以及至 $\sigma_R$ 为止的全部微观历史和独立辅助随机数，不读终端身份或剩余停留。允许已经读过本次停留的一部分，按已经存活至该时刻计算。以下只保留成功，停法与报告在改变终窗时按同一规则读取。沿子列取包含 $\sigma_R,\omega_R$ 和可见坐标的联合聚点 $\mathbb M_h$，可同时对一批终窗取极限。写 $X^\sigma$ 为从 $\sigma$ 起重新计时的可见轨迹。

固定非负非零光滑紧支基准终窗 $g$。在 $\{\sigma<T\}$ 上取
$$
       d\Lambda(\omega,\sigma,z)
          =\frac{1}{p_g(z)}\,d\mathbb M_g(\omega,\sigma,X_\sigma=z;
                                                    \ \sigma<T).
$$
则 $\Lambda$ 与基准终窗无关，对可见续路的任意非负 Borel 测试 $F$ 有
$$
   \boxed{\quad
       \int_{\sigma<T} J(\omega,\sigma,X_\sigma)
                          F(T-\sigma,X^\sigma)\,d\mathbb M_h
        =\int J(\omega,\sigma,z)\,\mathcal B_h(z;F)\,
                                            d\Lambda(\omega,\sigma,z).
         \quad}                                                       \tag{1}
$$
这里 $J$ 也可取任意非负 Borel 测试。前缀的全部可见资料可通过紧化后加入报告。特别在时间零停下，记录起点，就得到**整个单桥的时间次序**与参考相同，
$$
        d\mathbb M_h=w(z)\,dz\,d\mathcal B_h(z).
$$
(1) 允许选中的 $\sigma$ 在一枚可见跳处，此时 $X_\sigma$ 表跳后的位置。不把它与所选真实格点的定标极限自动等同，也不将 $\{\sigma=T\}$ 计入非空续路。

## 任意阶次序

记 $A=A(\omega,\sigma)$ 为有界连续测试，$\psi_1,\ldots,\psi_m$ 为非负光滑紧支窗。在 $\ell=T-\sigma$，$\rho(0)=0$、$\rho$ 有界且有连续有界导数时，有
$$
 \begin{split}
    &\int A \int_0^\ell \rho(u)\psi(X_{\sigma+u})\,du\,d\mathbb M_h\\
    &\hspace{15mm}=\alpha\int A\rho(\ell)\,d\mathbb M_{\psi p_h}.
 \end{split}                                                         \tag{2}
$$
确实在[已走时间的切口 (1)](cut.md#结论)中取
$$
   J_s=\mathbf1_{\{\sigma_R<s\}} A(\omega_R,\sigma_R)\,
                                          \rho'(s-\sigma_R)
$$
并将第一枚窗放到全空间。可先用 $\rho'$ 紧支、$\phi$ 逐渐放大到一，此时第一枚积分绝对值只需固定时间区间长。出定标大盒的质量趋零由六面上界，第二枚时间积分尾用紧区时间的二阶矩。交换两枚时间积分即把第一枚窗换成 $\rho$，在极限中 $\eta$ 对时间无原子，端点的移动不影响积分。一般 $\rho$ 先在大区间外截断，利用 $T$ 的紧性和紧区时间矩去截断。若出现新的终窗，可以补取子列，固定支撑上的终窗一致近似以普通桥总量及时间高矩控制。故可同时令一切终窗的公式成立。

再定义
$$
   \mathcal I_m=\int_{0<t_1<\cdots<t_m<\ell}
                                    \prod_{j=1}^m\psi_j(X_{\sigma+t_j})\,d\mathbf t,
        \qquad h_{m+1}=h,\qquad h_j=\psi_j p_{h_{j+1}} .
$$
以下 $m=0$ 时 $\mathcal I_0=1$。对光滑紧支测试 $\beta$ 有
$$
 \int_{\sigma<T} A\,\beta(X_\sigma)\mathcal I_m\,d\mathbb M_h
       = \alpha^m\int_{\sigma<T} A\,\beta(X_\sigma)\,d\mathbb M_{h_1}.
                                                                     \tag{3}
$$
先将两边的 $\mathbf1_{\sigma<T}\beta(X_\sigma)$ 分别换成
$$
        \int_0^\ell \rho_n(u)\beta(X_{\sigma+u})\,du,\qquad
                       \rho_n(u)= n^2u e^{-nu},
$$
且左边要求 $u<t_1$。用时间切口依次撤去最末一枚。两枚待用标记以前的所有有序积分都可放进 $J_s$，保留 $\sigma_R<s$ 与报告。固定 $n$ 后先截断 $J_s$，以紧区总时间的固定阶高矩撤掉截断。每次改成真实终窗后，截尾仍可用相应窗上的同一界。因而每撤一枚就多出一个 $\alpha$ 并把 $h_{j+1}$ 换成 $h_j$。固定 $n$ 时由时空测度弱极限取回有序积分，各切口重合的集合因时间边缘无原子而有零测度。最后用右连续性和 $\int_0^\infty \rho_n=1$ 送 $n\to\infty$，得到 (3)。

## 从第一枚时间到条件律

将 $\rho_n$ 用在 (2)，左端在 $n\to\infty$ 时趋于 $\int_{\sigma<T} A\beta(X_\sigma)\,d\mathbb M_h$，这里 $\psi=\beta$。若将 $h$ 换成 $g$、$\beta$ 换成 $\beta p_h/p_g$，(2) 的右端完全不变。因 $p_g$ 在每个紧集上光滑且有正底，故
$$
   \int_{\sigma<T} A\,\beta(X_\sigma)\,d\mathbb M_h
                =\int A\,\beta(z) p_h(z)\,d\Lambda .                \tag{4}
$$
以上两步没有将 $n$ 送到格距的倒数，也没有使用 $T_R-\sigma_R$ 在零附近的统一尾界。相反，恰是 $\rho_n(0)=0$ 使右端在取格距极限时不读到零时长。

由 (3) 和 (4)，左侧带 $\mathcal I_m$ 的积分为
$\int A\beta(z)\,\alpha^m p_{h_1}(z)\,d\Lambda$。参考段有势核 $\alpha G$，逐个时间差积分后给 $\mathcal B_h(z;\mathcal I_m)=\alpha^m p_{h_1}(z)$。故给定 $\omega,\sigma,z$ 后所有有序积分与归一参考律相同。可以先用可数稠密表，对 $\Lambda$ 几乎所有给定资料由支撑内的一致逼近推广。特别，在 $\sigma=0$、报告只读起点的情形，起点分布由普通二点极限是 $w(z)p_g(z)\,dz$。

说明为何有序积分已经足够。取光滑严格正速率 $b$，如 $e^{-|x|^2}$，令
$$
         a(t)=\int_0^t b(X_{\sigma+s})\,ds,\qquad
                U=a(\ell),\qquad H_u=X_{\sigma+a^{-1}(u)}.
$$
由单调截断可在有序积分中用 $b$，也可用 $b$ 乘非负光滑紧支测试。因 $\|p_b\|_\infty<\infty$，参考律及给出的条件律都满足
$$
       \mathbb E[U^m]\le
          m!\,(\alpha\|p_b\|_\infty)^m\,\|p_h\|_\infty/p_h(z)
$$
于归一后，故 $U$ 有一阶小正指数矩。在新钟上给定若干按次序的测试 $f_j(H_{u_j})$，在其间及首尾再各放固定数目的常数一，便得到对各段钟长全部多项式矩。具体地，某段长 $v$，在其中放 $k$ 枚一即多乘 $v^k/k!$。故按有序时间和相应位置取样，保留全部时间及 $U$，联合有限测度由矩唯一决定。

将各阶测度按 $U^m$ 除回，打乱次序，即给出保留 $U$ 的任意多个独立均匀时间标签及其位置的联合律。$U>0$，用无限列的经验测度恢复 $du\,\delta_{H_u}$，由右连续及终点无跳跃确定新钟上的整条轨迹。原时间由 $dt=du/b(H_u)$ 恢复，因为每一份有限时长的右连续有左极限曲线的值域有界。由此确定任意有界轨迹测试的条件积分，再用单调收敛得 (1)。

## 真格点起终没有瞬时远游

上述条件律还有一个只涉及真实步列的后果。任取固定 $\delta>0$，
$$
 \boxed{\qquad
   \lim_{\epsilon\downarrow0}\limsup_R
       \mu_{w,h}\left\{
          \sup_{0\le t\le\epsilon\wedge T_R}|I_t-I_0|_\infty
                                      \ge\delta\right\}=0 .
       \qquad}                                                      \tag{5}
$$
终点反读同样成立。这里可用实际停留时的格点，若取插值只需把 $\delta$ 略减。

为证，在首次达到该距离的入步停下，报告起点 $x$。沿任一列取联合极限，只须证明成功且 $\sigma=0$ 的质量总为零。此处 $T>0$ 且 $X_\sigma=x$。由 (4)，有一份不依赖终窗的非负测度 $\xi(dx)$，使上述事件对终窗 $k$ 的质量恰为 $\int p_k(x)\,d\xi(x)$。它支在 $\operatorname{supp}w$。取小半径 $r<\delta/100$，用边长 $r$ 的格胞覆盖起窗，给每一胞 $B$ 在其中心放一枚半径 $r$ 的非负光滑概率密度 $k_B$。可选每个胞的边界都有零极限质量，或用支在两倍胞内的光滑分割 $\varphi_B$。则
$$
       \sum_B\int\varphi_B(x)p_{k_B}(x)\,d\xi(x)
              \ge G(6r e_1)\|\xi\|.
$$

另一方面，对每胞按起点乘 $\varphi_B$，若从此胞附近出发的真路有上述远游，就必碰到该胞中心周围半径 $\delta/2$ 的一张立方盒面。两窗在其同侧，由[同侧触面比较](../../continuity/real-wick.md#反射图和二阶球谐)，该质量至多为六个反射二点的和。固定 $r$ 先送格距，反射位移有固定下界，所以每胞只付 $C_\delta\int w\varphi_B$，对 $\sigma=0$ 的部分亦然。可先在成功的极限测度上取全部时长再上控此部分，避免对零时刻使用开集方向错误的极限。合计是固定常数。$G(6r e_1)$ 发散，故 $\xi=0$。这就证明 (5)。

特别地，若保留停下的真实格点，$\{\sigma=T\}$ 上其定标极限必为真实终点。这并未排除真路在两个端点之间的零定标时长纤维内远游。
