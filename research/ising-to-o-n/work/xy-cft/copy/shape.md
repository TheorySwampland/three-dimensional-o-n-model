# 只在一片开形状上检验一次项的增长

**条件定理，研究推导待复核。** 三维零场自由 XY 取 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)。用[正半径算子笔](../modular/pencil.md)的记号
$$
        \mathfrak a_\tau[w]=\tau^2\|w\|^2+\tau B[w]+C[w]\ge0,
        \qquad w\in\mathcal D=\operatorname{Dom} C^{1/2}\subset\mathcal V .
$$
这里 $C$ 是非负闭形式，$B$ 是同域的 Hermitian 形式。让 $O$ 是[形状空间](../atlas/spectrum.md#两个切面的归一) $\Sigma$ 中任意非空相对开集，记
$$
   \begin{aligned}
       R&=\widehat R,\qquad x=\log R,\qquad
        \sigma(f)=p^{-1}\int f((y-Y)/R)\,d\mu(y),\\
       b_O(T)&=\sup\left\{|B[w]|:\ w\in\mathcal D,\ \|w\|=1,\,
              \mathbf1_{\{\sigma\in O\}}w=w,\ C[w]\le T^2\right\}.
   \end{aligned}
$$
$\mu$ 为[光面能量测度](../action/moment.md)，$p,Y,R$ 是其总量、归一均值与标准差。$\sigma$ 的谱乘子作用在 $\mathcal V$ 上。空集的上确界在此取零，$b_O(T)\le 2T$。

## 结论

若有一片这样的 $O$ 满足
$$
                      \boxed{\qquad
                         \liminf_{T\to\infty} b_O(T)/T=0 ,
                             \qquad}                                \tag{1}
$$
则 $B=0$，故全阶磁矩共形。这里不要求 $B$ 的算子实现，不预设算子核心、形状乘子的循环性、压强或正场检验。特别若 $B$ 对 $\sqrt C$ 有局部无穷小的形式界
$$
            |B[w]|\le \epsilon\|w\|\sqrt{C[w]}+K_\epsilon\|w\|^2
$$
对支在同一 $O$ 中的所有 $w\in\mathcal D$、每个 $\epsilon>0$ 成立，就足够。

等价地，若 $B\ne0$，则对每片非空开形状有 $c_O>0$，在每个充分大的 $T$ 都有单位向量支在其内，$C[w]\le T^2$ 且 $|B[w]|\ge c_O T$。这在 $O$ 任意接近指定的二点形状时也适用，$c_O$ 未必一致。尚未从 XY 证明 (1)。

## 找一份有正半径的状态

在所有二阶矩有限的有限正测度上，用弱收敛加二次矩收敛的拓扑。它由总量 $p$、二次矩 $Q$ 以及可数稠密族 $P_f$ 的读数生成，$f$ 取光滑紧支。弱收敛加二阶矩有界保证一阶矩收敛。$p,R>0$ 处，$Y,R$ 和取值于 $\Sigma$ 的 $\sigma$ 都连续。

光面谱的支撑包含此空间的全部有限原子测度。事实上在任意两个支撑点，任意有限组上述读数同时有非零局部谱投影。[两份的光向复制](pair.md#算子词的复制)用于这些读数的联合连续测试，说明两测度之和仍在支撑中。又由横移、推进和 $G_t$，支撑在平移位置、将权重同乘正数及将位置同乘正数时不变。取支撑中任一 $p>0$ 的测度，位置全部缩到零，便给任意质量的单点，进而给全部有限和。这里有正总量的支撑点来自磁场非平凡和 $\ker p=\mathbb C\Omega$，可对一枚非真空向量取谱律。

$\Sigma$ 中均值零且方差一的有限原子概率稠密，见[补齐两个矩](../modulus/sum.md#把这些谱放到任意开形状中)。选择其中一份落在 $O$ 内。于是可在[光面读数](window.md#局部检验)
$$
                     z=(p,\sqrt Q,P_{f_1},\ldots,P_{f_m})
$$
中选定固定有界开盒 $E$，闭盒上的所有可能谱点都满足
$$
            0<a\le p\le b,\qquad a\le R\le b,\qquad
                         |Y|\le b,\qquad \sigma\in O                \tag{2}
$$
且某个更小的内盒仍有非零谱投影。可先保证一阶矩在目标附近，因在 $Q$ 有共同上界时截断的误差一致小。用[支撑内的平滑](window.md#保持传播范围的平滑)，取单位向量 $\omega\in\operatorname{Dom}H\cap\operatorname{Dom}D$ 支在 $E$ 内一个紧盒中。这里 $H=P_u,\ G_t=e^{itD}$。以下固定这份状态。

## 在单份上和物理伸缩比较

对任一单位向量 $\xi\in\operatorname{Dom}H\cap\operatorname{Dom}D$ 支在 $E$ 内，记
$$
       e=\|H^{1/2}\xi\|,\qquad d=\|D\xi\|,\qquad
       a_\xi=\langle\xi,D\xi\rangle-2\Im\langle H\xi,Q\xi\rangle .
$$
在 $p,R>0$ 的坐标中写 $\xi=\xi(p,Y,x)$ 为 $\mathcal V$ 值向量，用 $dm=dp\,dY\,dx/p$。由[物理伸缩](../modulus/dilation.md#结论)与[对数半径](../atlas/causal.md#有方向的嵌入)，
$$
       D=L_Y-P,\qquad L_Y=i(Y\partial_Y+1/2),\qquad P=-i\partial_x .
$$
有如下两个关系，
$$
 \boxed{\begin{aligned}
    \int C[\xi(p,Y,x)]\,dm &\le C_E(1+e+d)^2,\\
                      a_\xi&=\tfrac12\int B[\xi(p,Y,x)]\,dm .
 \end{aligned}}                                                       \tag{3}
$$
为验证，先由 $4pH=-\partial_Y^2+\mathsf M^2$ 得 $\|\partial_Y\xi\|+\|\mathsf M\xi\|\lesssim_E e$。以 (2) 控制 $\|L_Y\xi\|$ 后，再从 $D$ 得 $\|P\xi\|\lesssim_E 1+e+d$。因此 $\psi=e^{-x}\xi$ 也有同样的 $P$ 图范数界。按[闭形式的频率表示](../modular/pencil.md#结论)，
$$
       \int \mathfrak a_\tau[\widehat\psi(p,Y,\tau)]\,
                        \frac{dp}p\,dY\,d\tau=\|\mathsf M\xi\|^2 .
$$
由于 $\sqrt{C[w]}\le\sqrt{\mathfrak a_\tau[w]}+|\tau|\|w\|$，得到 $\psi$ 在 $L^2(dm;\mathcal D)$ 的界，图范数取 $\|w\|^2+C[w]$ 的平方根。这里用 Hilbert 值 Plancherel，将频率端的 $L^2$ 图范数原样传回。再乘回 $e^x$ 得第一行。

第二行在 $H[e^{-isQ}\xi]$ 中读取一次项。按[抛物线的精确二次式](../action/speed.md#抛物线)和[一次项公式](../modular/oscillator.md#差算子的交换子界)，它等于 $2\Im\langle H\xi,Q\xi\rangle$。横向导数项给 $\langle\xi,L_Y\xi\rangle$。质量部分在 $\psi$ 上计算，$P$ 换为 $P-2sp e^{2x}$。除以 $4p$ 后，$P^2$ 的一次项给 $-\langle\xi,P\xi\rangle$，$\tau B$ 的一次项给 $-\tfrac12\int B[\xi]\,dm$。具体可先在 $x$ 光滑紧支、值在 $\mathcal D$ 的有限张量上计算，在 $H^1_x(\mathcal V)\cap L^2_x(\mathcal D)$ 中以共同紧支逼近。两范数同时逼近可先用 $C$ 的有界谱截断，再将 $x$ 作卷积并在值空间作有限秩投影。所有二次式都连续，因为 $|B[w]|\le2\|w\|\sqrt{C[w]}$，频率端乘 $\tau$ 后用 Cauchy 即可。相位在当前紧段的两种范数上均有界。逐 $p,Y$ 计算后按前述界积分，得 (3)。

在每个非零切片上取单位化的 $w=\xi/\|\xi\|$。若 $C[w]\le T^2$，用 $b_O(T)$。若 $C[w]>T^2$，用 $|B[w]|\le 2C[w]/T$。于是
$$
           |a_\xi|\le \tfrac12 b_O(T)+C_E(1+e+d)^2/T
                                \qquad (T>0).                       \tag{4}
$$
这是[可复制的闭条件](window.md#局部检验)。对 $E$ 中任一固定内紧盒，读数支在此盒内的全部同类张量态也满足 (4)，常数完全相同。

## 同一盒中添上任意多份

取任意单位向量 $\eta\in\operatorname{Dom}H\cap\operatorname{Dom}D$，只要求支在 $p$ 的正紧段及有界的 $Q$ 段。它的形状没有限制。对 $\lambda>0$，以楔推进将它换作 $\eta_\lambda$，使各 $P_f$ 的读数同乘 $\lambda$，包括 $p,Q$。则
$$
       e(\eta_\lambda)=\lambda^{-1/2} e(\eta),\qquad
       d(\eta_\lambda)=d(\eta),\qquad
       a_{\eta_\lambda}=a_\eta ,
$$
因为 $H$ 反向缩放，$D$ 与推进交换。取 $\delta>0$ 固定充分小，令
$$
                    \zeta_n=\omega\otimes\eta_{\delta/n}^{\otimes n}.
$$
这些向量在总读数 $z$ 上都支于 $E$ 的同一个内紧盒。确实 $P_f,p,Q$ 均按各份相加，新增总量、各测试和二次矩的变化至多为 $C_\eta\delta$，对 $\sqrt Q$ 也可一致控制。故 $\delta$ 可以先于 $n,T$ 选定。

在张量和下，
$$
 \begin{aligned}
       e(\zeta_n)^2 &=e(\omega)^2+n^2 e(\eta)^2/\delta,\\
       d(\zeta_n)&\le d(\omega)+n d(\eta),\\
       a_{\zeta_n}&=a_\omega+n a_\eta .
 \end{aligned}
$$
最后一式中 $H,Q$ 在两份不同因子上的交叉期望为实数。对 $\zeta_n$ 用 (4) 得
$$
            |a_\omega+n a_\eta|\le
                      \tfrac12 b_O(T)+C_{\omega,\eta,\delta} n^2/T .
$$
对于固定 $0<r<1$ 取 $n=\lfloor rT\rfloor$，沿 (1) 的频率列除以 $n$ 取极限，有 $|a_\eta|\le C_{\omega,\eta,\delta}r$。送 $r\to0$ 即得 $a_\eta=0$。

## 回到形式域

取任意 $w\in\mathcal D$ 及光滑紧支非零标量函数 $f(p,Y,x)$，$p$ 支撑远离零。$\eta=fw$ 在 $H$ 的形式域及 $D$ 的算子域内，$p,R$ 有正紧支，$Y,Q$ 有界。若它不在 $H$ 的算子域，仍可用[保持传播范围的平滑](window.md#保持传播范围的平滑)逼近。只需对 $p,\sqrt Q$ 保持共同的谱段，不要求平滑后仍有正半径。该逼近在 $H$ 形式图范数和 $D$ 图范数同时成立，用该文的两次极限将 $H$ 图范数改成形式图范数即可。因 $\sqrt Q$ 支持有共同上界，按[一次项的形式界](../modular/oscillator.md#算子域)，$L$ 对此次逼近连续。因此
$$
                    \langle\eta,D\eta\rangle-L[\eta]=0 .
$$
对本来的 $\eta=fw$ 直接按 (3) 的一次项计算，右式左端是 $\tfrac12\|f\|^2 B[w]$。由 $f$ 非零及极化，$B$ 在完整形式域上为零。应用[有界一次项的共形推论](../modulus/criterion.md#复制与有界性)得全阶共形。

(1) 只要求形式域中的局部测试。两枚磁腿的[二点形状上的迹](../coboundary/fiber.md)在反对偶中，尚不能代替这项局部上界。
