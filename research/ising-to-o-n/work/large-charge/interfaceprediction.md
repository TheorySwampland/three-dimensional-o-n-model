# 荷二的半空间预测有多少来自自旋符号

三维最近邻铁磁 XY，零场，$\beta=\beta_\chi$，取全空间自由态。记
$$
 z_x=e^{i\theta_x},\quad q_x=\cos 2\theta_x,
 \quad G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,
 \quad g(r)=G(re_1),\quad k(r)=K(re_1).
$$
设 $\mathcal S_-$ 由 $v_1\le0$ 的所有自旋生成，$\mathcal A_-$ 只保留同一半空间的全部 $q_v$，即两个分量的绝对值。令 $x=Re_1$，$y=-x$，
$$
 V=\mathbb E[q_x\mid\mathcal S_-],\qquad U=\mathbb E[q_x\mid\mathcal A_-].
$$

**结论。** 沿用[平坦磁谱](projectionlimit.md)的 $S(R)$，假设沿全列 $S(2R)/S(R)\to1$（二进半径）。则有无穷多个 $R\to\infty$ 满足
$$
 \boxed{\qquad \mathbb E(V-U)^2\ge c k(2R),\qquad
         \mathbb E V^2=\tfrac12 k(2R).\qquad}                         \tag{1}
$$
这里 $c>0$ 与半径无关。换言之，哪怕知道过去的全部振幅，保留界面上两个分量的符号仍能多解释荷二可预测方差的固定比例。这给出把普通自旋投影换成单纯振幅投影的障碍。证明中的估计用的是当前距离的 $k(2R)$，没有用含内壳的 $Y_R/R^3$ 作分母。

## 尺度与半空间

令 $R=2^j$，$w_j=2^{3j}k(2^j)$，$a_R=|Q_R|^{-1}\sum_{v\in Q_R}G(v)$，$Q_R=[-R,R]^3\cap\mathbb Z^3$。全列平坦保证磁场极限为无质量高斯自由场，和[平坦磁谱 (4)](projectionlimit.md)的 $Y_L/\log(2+L)\to\infty$。这里用到临界性。由 $K(v)\le k(|v|_\infty)$，$w_j$ 无界。另一方面由[荷二增长判据](chargecriterion.md)必有 $Y_L=L^{o(1)}$，否则存在非高斯磁子列，与全列平坦矛盾。这一应用中可用 $S(2R)/S(R)\to1$ 和 $S$ 单调把平坦性传给任意半径，再用[单步磁谱](exponent.md)的自由场结论。由 $K(v)\ge k(|v|_1)$ 也有 $w_j\le C Y_{2^j}$。

取 $w_m$ 的任一列发散新纪录，在 $i\ge m$ 上最大化 $2^{-(i-m)/4}w_i$，取最大点 $j$。次幂上界保证取到最大值。于是 $w_i\le 2^{|i-j|/4}w_j$ 对所有 $i\ge0$ 成立。以下只取这些 $j$，置 $b^2=k(2R)$。由 $k$ 的反射对数凸性及 $k(R/2)\le C k(R)$ 有 $b^2\asymp k(R)$。并且
$$
 k(d)\le C b^2(R/d)^{13/4}\quad(1\le d\le R),\qquad
 \sup_{c_0R\le |p-x|_\infty,|t-x|_\infty\le C_0R}
 \langle z_x^2\bar z_p\bar z_t\rangle=o(a_R b).                     \tag{2}
$$
第一式按二进分组，第二式用[平坦磁谱 (2)](projectionlimit.md)，因为该页 $W_{j,2j}\asymp w_j$。对任意固定 $0<c_0<C_0$ 均成立，$y$ 处同样适用。

自由态是平移不变 Gibbs 态，使用[无限平面的 Markov 性](../ising-ii/plane.md)作为研究稿输入。记第一坐标零面为 $\Pi$，其反射为 $\vartheta$。若实局部函数 $L$ 支撑在右半空间，则
$$
 \mathbb E[L\mid\mathcal S_-]=\mathbb E[L\mid s_\Pi],\qquad
 \mathbb E\big[D\mathbb E[L\mid\mathcal S_-]^2\big]
       =\langle D L\vartheta L\rangle                               \tag{3}
$$
对有界的整层测试 $D$ 成立，直接给出 (1) 的等式。特别地，只需在 $\mathcal A_-$ 上再加入界面符号就得到 $V$。

## 振幅预测在当前壳的尾部

先证对任意 $\mathcal A_-$ 事件 $E$ 及固定 $0<\delta<1/8$，沿所选半径充分大时有
$$
 \mathbb E[U^2\mathbf1_E]\le C b^2\left(\sqrt\delta+
                            \delta^{-13/4}\sqrt{\mathbb P(E)}\right).    \tag{4}
$$
令 $h=\lfloor\delta R\rfloor$，$x'=x+he_2$，$y'=\vartheta x'$，$U'=\mathbb E[q_{x'}\mid\mathcal A_-]$。由正交投影收缩和 (3)，
$$
 \|U-U'\|_2^2\le k(2R)-K(2Re_1+he_2)\le k(2R)-k(2R+h)\le C\delta b^2.
$$
末步用 $k$ 的凸性及 $k(R)\le C b^2$。给定 $\mathcal A_-$ 后振幅仍正关联，因此 $U U'\le\mathbb E[q_x q_{x'}\mid\mathcal A_-]$。于是
$$
 \mathbb E[U^2\mathbf1_E]\le C\sqrt\delta b^2+
 \sqrt{\mathbb P(E)}\,\langle q_x q_{x'} q_y q_{y'}\rangle^{1/2}.
$$
这里第二项先向 $\mathcal S_-$ 投影，再用 (3)。其中的四点至多 $C k(\lfloor h/8\rfloor)^2$。事实上展开余弦。$x,x'$ 两个双荷异号的项用[逐腿反射式 (3)](pointmirror.md)。若两者同号，则 $y,y'$ 反号于它们。这时沿第二坐标 $h/2$ 的镜面，对 $z_x^2\bar z_y^2$ 和它的共轭作反射 Cauchy–Schwarz，右边恰是 $x,x'$ 异号且 $y,y'$ 异号的项。由 (2) 得 (4)。因 $\|U\|_2^2\le b^2/2$，先取 $\delta$ 小再令 $T$ 大，得到
$$
 \lim_{T\to\infty}\limsup_{R\to\infty} b^{-2}
 \mathbb E[U^2\mathbf1_{|U|>T b}]=0 .                                \tag{5}
$$
这里没有假设条件均值的四阶矩。

下文也要用振幅的条件正关联。具体理由是在有限自由盒中用[振幅 FKG](../switch/observation.md)，振幅边缘有格条件，给定任意子集后仍有格条件。对有限子集可先把已知坐标逐个分到有序小区间内，这种限制保留格条件，并且递增函数的条件均值随区间编号递增。固定有限个区间分割后取自由极限，因为单点分布无原子。再细分区间并扩大已知有限子集，按鞅收敛得到上述结论。这样也能把 $F=(\Re\sum f_i z_i)^2$（$f_i\ge0$）当作相对于振幅递增的测试，在所有只涉及它一次的正关联式中使用，因为有限盒内给定全振幅的条件均值由 Ising 的 Griffiths 不等式递增。

## 界面磁窗

令 $M=\sum_i f_i z_i$，$f$ 是 $\Pi\cap Q_R$ 上的常数，归一为 $\langle |M|^2\rangle=1$，$F=(\Re M)^2$。有
$$
 f_i\asymp(R^2\sqrt{a_R})^{-1},\qquad
 u_x=\langle z_x\bar M\rangle=u_y\asymp\sqrt{a_R},\qquad
 \langle |M|^2 z_x\bar z_y\rangle=g(2R)+u_xu_y+o(a_R).                \tag{6}
$$
前两式由[平坦磁谱的尺度比较](projectionlimit.md)给出。具体地 $g(C_0 R)\asymp_{C_0} a_R$ 且 $g(t)\le C a_R (R/(1+t))^{9/8}$ 对 $0\le t\le 10 R$ 成立，后者在二维格面上局部可积。

说明末式所需的两个逼近。首先 $\langle |M|^4\rangle\to2$。令 $M_l$ 为窗沿第一坐标平移 $l$ 的版本。对 $0\le l\le\eta R$，
$$
 \sup_l\langle|M-M_l|^2\rangle\le C(\eta+1/R)^{7/8}.
$$
事实上对切向位移 $(t,u)$，可取 $t\ge0$，用对角面比较得 $G(l,t,u)\ge G(0,t+l,u)$。对 $t=0,\ldots,2R$ 将 $G(0,t,u)-G(0,t+l,u)$ 求和，只剩起初 $l$ 项作上界，按 $|u|\le 2R$ 求和用上述 $9/8$ 次幂界即得（每个位移的重数至多 $C R^2$）。换成 $0\le l\le\eta R$ 的平均窗，误差的四阶矩也小，因为[开迹交换式 (4)](isolation.md)取第二份真空，逐次抽走普通配对得到任意固定阶的复 Wick 上界，给出各窗的一致六阶矩。固定 $\eta$ 时平均窗可用三维无质量自由场极限，长方体指标由内外光滑逼近及同一二点界处理。先令 $R\to\infty$ 再令 $\eta\downarrow0$，得到所需四阶矩极限。

其次把 $x,y$ 两点也分别换成以其为心、半径 $\eta R$ 的小立方体平均，归一取算术平均。在任意支撑在 $\Pi$ 上的非负或有符号测试 $D$ 中，把 $z_x$ 换到同一层相距至多 $\eta R$ 的点，投到 $s_\Pi$ 后的均方差至多 $C\eta a_R$，证明同 (4) 前的位移比较。沿第一坐标移动时，同一均方差为
$g(2R)+g(2R+2l)-2g(2R+l)\le C\eta a_R$
（$|l|\le\eta R$），也用凸性。故两端都用平均时，对 $D=|M|^2$ 的误差为 $o_\eta(1)a_R$。这里须控制带权乘积，详述如下。先截 $D$ 于常数 $B$，用 (3) 的双线性版本和 Cauchy–Schwarz 得误差 $C B\sqrt\eta a_R$。截去部分至多 $C a_R/B$，因为任一端 $p$ 在相应小盒内时
$$
 \mathbb E |M|^4 |\mathbb E[z_p\mid s_\Pi]|^2
 =\langle |M|^4 z_p\bar z_{\vartheta p}\rangle\le C a_R .
$$
最后一步把六个普通端按复 Wick 上界配对，使用 $\langle|M|^2\rangle=1$ 及 $\langle z_p\bar M\rangle\le C\sqrt{a_R}$。同一逼近适用于各个二点配对。固定 $\eta$ 时，两个三维平均窗与界面窗的联合四阶矩按上一段的界面逼近满足渐近 Wick 公式。再取 $\eta\downarrow0$，即得 (6)。

## 两种预测的带权二阶矩

振幅预测满足
$$
 0\le\operatorname{Cov}(F,U)\le\operatorname{Cov}(F,q_x)
      =\tfrac14\langle M^2\bar z_x^2\rangle=o(b).
$$
第一步因 $U$ 递增，第二步由条件正关联，最后一步由 (2) 和 (6)。记 $[u]_t=\max(-t,\min(t,u))$。两个函数 $2Tb\, u\pm [u]_{Tb}^2$ 都递增，故固定 $T$ 时
$$
 \big|\operatorname{Cov}(F,[U]_{Tb}^2)\big|=o_T(b^2).                \tag{7}
$$
递增性应用于有限分割的条件均值，按 (5) 后的说明过极限。

另一方面，由 (3)、整体旋转及[两向交换式 (7)](pointmirror.md)，
$$
 \begin{aligned}
 4\mathbb E[F V^2]
 &=\langle |M|^2 z_x^2\bar z_y^2\rangle\\
 &=\frac{b^2}{g(2R)}\langle |M|^2 z_x\bar z_y\rangle+o(b^2)
 \ge (1+c_0)b^2 .                                                    \tag{8}
 \end{aligned}
$$
交换余项至多 $\langle z_x^2\bar z_y\bar M\rangle\langle z_y^2\bar z_x\bar M\rangle/g(2R)=o(b^2)$，故 (6) 给出固定 $c_0>0$。还有
$$
 \mathbb E[F^2 V^2]\le \langle |M|^4 q_x q_y\rangle
 =\tfrac12\langle |M|^4 z_x^2\bar z_y^2\rangle\le C b^2.             \tag{9}
$$
第一步在 (3) 左边用 $F^2\le |M|^4$。末步按[平坦磁谱中多对磁腿的交换](projectionlimit.md)处理两对磁腿。主项至多 $C b^2$，用上一节的六普通端界。余项的第一因子是 $\langle z_x^2\bar z_y\bar M\rangle=O(b\sqrt{a_R})$ 或镜像。第二因子只有一个双荷，普通端为一个固定的对侧端和三个磁窗端。与真空交换抽出双荷的两条伙伴。若抽中固定端，三点为 $O(b\sqrt{a_R})$，余下两端配对为一。若只抽中窗端，三点为 $O(b)$，余下配对为 $O(\sqrt{a_R})$。选择数有界，再除以 $g(2R)\asymp a_R$。这里允许窗端重合，未调用要求普通端互相分离的极限式。

最后由 (7)、$\mathbb E F=1/2$ 和 $\mathbb E U^2\le b^2/2$，有 $\mathbb E F[U]_{Tb}^2\le b^2/4+o_T(b^2)$。从 (8) 减去这个上界。在 $V^2>[U]_{Tb}^2$ 处用 $V^2-[U]_{Tb}^2\le2|V||V-[U]_{Tb}|$，再由 (9) 得
$$
 c b^2\le 2\sqrt{\mathbb E F^2 V^2}\,\|V-[U]_{Tb}\|_2
 \le C b\left(\|V-U\|_2+\|U-[U]_{Tb}\|_2\right).
$$
由 (5) 取固定且充分大的 $T$ 即证 (1)。

结论在平坦分支上把符号带来的预测增益定量到当前壳量级。尚未排除这种增益在真实临界模型上发生，也未证明普通磁谱全列平坦。故 (1) 自身不推出非高斯性或刚度上界。
