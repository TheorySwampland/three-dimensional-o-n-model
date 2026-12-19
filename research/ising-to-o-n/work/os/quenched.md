# 纯接触尺度上的条件磁场与 Wolff 簇

三维、最近邻、零外场 XY。写 $s_x=(X_x,Y_x)$，$G(x)=\langle s_0\cdot s_x\rangle$，$X_R=\sum_{Q_R} G$，其中 $X_R$ 带半径下标时指易感率。令 $N_R=(R^3 X_R)^{1/2}$。在 $\beta_\chi\le\beta\le\beta_m$ 的无限体积自由态，假定某列整数半径 $R\to\infty$ 满足

$$
 X_{\lfloor tR\rfloor}/X_R\longrightarrow 1
 \qquad(0<t<\infty).                                                   \tag{1}
$$

这是纯接触假设。若另假设[标准柱扭转曲率](../lee/spectrum.md)一致有界，则下述结论也适用于偶数边长 $n$ 的普通周期立方体，$n/R\to A\in(0,\infty)$。环面只用[接触平台](../lee/plateau.md)的式 (5)，即点积总和为 $(1+o(1))X_R$，且在离原点任意固定比例距离以外的和为 $o(X_R)$。全格的测量限于固定 $L$ 下的 $Q_{\lfloor LR\rfloor}$，环面可测整个体积。

## 条件分布

取 $r_x=|X_x|$、$s_x'=|Y_x|$。给定幅度，两个符号模型在有限自由图或环面上相互独立，耦合分别为 $\beta r_xr_y$ 和 $\beta s_x's_y'$。在两个模型中独立抽样其 Edwards–Sokal 边，也即在同号边上分别以概率 $1-e^{-2\beta r_xr_y}$ 和 $1-e^{-2\beta s_x's_y'}$ 开边。记 $\mathscr H$ 为全部幅度和两套无符号边的记录。给定 $\mathscr H$，每个簇上有一枚公正符号，所有符号独立。在无限格上，[正边界比较](../continuity/arm.md)给两轴的任一指定点所在簇触及半径 $l$ 的概率至多为 $\pi m(l)/2$，$m(l)$ 是立方边界固定零角的中心磁化。这里 $m(l)\to0$ 由[临界连续性](../continuity/current.md)及其证明所用的临界自由态二点衰减和[正边界旋转不变量](../continuity/order.md)得到。因而几乎必然没有无穷簇。先限制有限多个指定点所在簇都在给定有限盒内，有限体积的独立翻转恒等式可逐个柱事件传递，再放宽盒子并用单调类，即得上述条件描述。

对一轴和一组确定实系数 $f_i$，写

$$
 F_f=N_R^{-1}\sum_i f_i X_i,\qquad
 b_C(f)=N_R^{-1}\sum_{i\in C} f_i r_i,\qquad
 V(f,k)=\sum_C b_C(f)b_C(k).
$$

另一轴用其自己的幅度和簇。$V(f,k)$ 是条件协方差，两个不同轴的条件协方差为零。以下所有确定系数允许依赖于 $R$，只要求绝对值一致有界并符合上述体积限制。以 $\mathbf1$ 表示测量区域的指示。

**命题。** 在 (1) 下，

$$
 \begin{aligned}
 &V(f,k)-\langle F_f F_k\rangle\to0\quad\text{于 }L^2,\\
 &\mathbb E\sum_C b_C(\mathbf1)^4\to0,\qquad
 \max_C b_C(\mathbf1)\to0\quad\text{于 } L^4 .                     \tag{2}
 \end{aligned}
$$

两轴各自满足这些结论。任取有限多个这样的测试，给定 $\mathscr H$ 后的联合矩母函数与具有同一**无条件**协方差的中心高斯矩母函数之差，在复参数紧集上一致地趋于零，收敛在 $L^p$ 中对每个固定 $1\le p<\infty$ 成立。特别地，若测试取分段连续的宏观轮廓 $f(i/R)$，条件极限为两分量独立的白噪声，每分量的协方差为 $\frac12\int f k$。环面坐标可等价取 $A i/n$。在本命题中，全格不需要曲率界。

### 条件方差的分块估计

先处理 $0\le f_i\le1$。把区域按每个方向等分为 $p$ 段，取格点矩形块 $B$，共 $p^3$ 块，$p$ 暂固定。记 $F_B=F_{f\mathbf1_B}$、$V_B=V(f\mathbf1_B,f\mathbf1_B)$，$v_B=\mathbb E V_B$。行和给 $v_B\le C/p^3+o(1)$，$\sum_B v_B\le C$。两块 $B\ne D$ 的 $\langle F_B F_D\rangle=o(1)$。确实，先去掉离块边界小于 $\epsilon R$ 的层，其贡献由行和至多为 $O_p(\epsilon)$，其余用 (1) 或环面相应估计，最后送 $\epsilon\downarrow0$。环面计入周期接缝。

独立簇符号给

$$
 \mathbb E[F_B^2 F_D^2\mid\mathscr H]
 =V_B V_D+2\sum_{C\ne C'} b_C(f\mathbf1_B)b_C(f\mathbf1_D)
                            b_{C'}(f\mathbf1_B)b_{C'}(f\mathbf1_D)
 \ge V_B V_D .
$$

由[逐分量 Wick 上界](cluster.md)，
$\operatorname{Cov}(V_B,V_D)\le2\langle F_B F_D\rangle^2$，且
$\mathbb E V_B^2\le\mathbb E F_B^4\le3v_B^2$。故

$$
 \limsup_R \operatorname{Var}\left(\sum_B V_B\right)\le C/p^3 .
$$

而 $V(f,f)-\sum_B V_B\ge0$ 且期望趋零。该差的三阶矩由条件 Jensen 及 $\mathbb E F_f^6\le15\langle F_f^2\rangle^3$ 一致控制，故它在 $L^2$ 中也趋零。令 $p\to\infty$ 得第一结论，任意有界实系数由正负部分与极化处理。

对 $f=\mathbf1$，相同分块还给出

$$
 \mathbb E F_f^4=3\langle F_f^2\rangle^2+o(1).
$$

事实上保留同块四次及两块各二次中的后者即可，Ginibre 或条件 Ising 的 Griffiths 不等式与幅度正关联给
$\mathbb E F_B^2 F_D^2\ge v_B v_D$。亦可直接对 $V_B,V_D$ 用幅度及条件 FK 的正关联，再用上式。故下界为 $3[(\sum v_B)^2-\sum v_B^2]$，送极限即得，上界仍用 Wick。最后由条件 Rademacher 等式

$$
 \mathbb E[F_f^4\mid\mathscr H]=3 V(f,f)^2-2\sum_C b_C(f)^4
$$

和第一结论得其余断言。

### 条件特征函数和倾斜后的边缘

对一组测试的任意有界复线性组合，条件矩母函数是两轴各簇的 $\cosh$ 乘积，参数是对应 $b_C$ 的线性组合。由 (2)，以趋于一的概率，给定紧集上全部这些参数模长均小于 $1/2$，可统一使用 $\log\cosh w=w^2/2+O(|w|^4)$。和的四次余项由 (2) 消失，二次项按第一结论替换为无条件协方差，得所述依概率收敛。复紧集上的上确界由 $\mathbb E[\exp(M\sum_j|F_{f_j}|)\mid\mathscr H]$ 支配，$M$ 是紧集常数。对有限个确定符号选择展开上界，逐分量 Wick 估计及 Hölder 控制任意固定阶矩，故有 $L^p$ 收敛。对分段连续宏观轮廓，移位二点测度趋于原点单位原子，交叉乘积的离散平均在位移为 $o(R)$ 时趋于连续内积，协方差的极限如上。

若按磁场 $N_R^{-1} f$ 倾斜，$f$ 为任意一致有界的确定双分量系数，则 $\mathscr H$ 的新边缘相对于旧边缘的密度比是相应条件矩母函数除以通常矩母函数。因此

$$
 \left\|\mathcal L_{N_R^{-1} f}(\mathscr H)-
             \mathcal L_0(\mathscr H)\right\|_{\rm TV}\longrightarrow0.
                                                                         \tag{3}
$$

这里新律可由先倾斜自旋、再使用与原来相同的条件开边规则取得，未在图上另添到鬼点的边。结论对测试族的任意确定序列成立，不能把依赖于簇记录本身的自适应场放入 (3)。

## 宏观簇和分隔面

现在另假设标准柱曲率一致有界。在任一轴，记 $C(i)$ 为 $i$ 所在簇。对每个固定 $\epsilon>0$ 有

$$
 \mathbb E\sum_{C:\operatorname{diam} C\ge\epsilon R} b_C(\mathbf1)
 \longrightarrow0 .                                                     \tag{4}
$$

事实上若 $i$ 属于直径至少 $\epsilon R$ 的簇，则该簇触及以 $i$ 为中心、半径
$l=\lfloor\min(\epsilon R/4,n/10)\rfloor$ 的面，全格时略去 $n/10$。按[一臂上界](../continuity/arm.md)的有限图证明，这个概率至多 $\pi m(l)/2$。在周期图上相应小盒无绕接边，整层齐向后与外面解耦，故同一比较有效。由[接触平台式 (4)](../lee/plateau.md)和 (1) 的壳估计，$m(l)^2=o(X_R/R^3)$。逐点求和即得 (4)。同一结论甚至允许把 $b_C(\mathbf1)$ 中所有幅度换成一。

可在 $\mathscr H$ 上再揭示下列两类符号，(2) 的条件高斯结论和 (3) 仍成立。

* 两轴所有直径至少 $\epsilon R$ 的簇的符号。
* 所有与给定的有限张分隔面相交的簇的符号。更一般地，只需相交的确定集合在测量区域内及其邻域中，半径 $\delta R$ 管状邻域的体积除以 $R^3$ 的上极限随 $\delta\downarrow0$ 而趋零。

第一类的磁贡献绝对值由 (4) 以 $L^1$ 控制。第二类按直径 $\delta R$ 分拆，大者同理，小者只接触管状邻域。小簇的磁贡献未揭示时按簇符号独立取方差，至多是管状邻域中相同测量的方差，由行和一致控制在 $C$ 乘该体积比。故所有揭示符号的磁贡献在原律下趋于零。对其余簇仍是完全独立的公正符号，条件方差与原来之差由同样的论证及一致高矩趋零，复矩母函数的统一可积性不变。这就证明了结论。

以上结果允许全格外部角或有限多张面记录上的任意有界检验与磁场渐近解耦，只要其读数由上述揭示信息确定。它没有排除宏观穿越本身。若某个穿越事件的概率有一致正下界，(4) 只说明其中承载的全部簇质量在 $N_R$ 单位下趋于零。
