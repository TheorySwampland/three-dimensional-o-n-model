# 中心质量反项下二次响应的位移

**研究推导，待复核。** 使用[无去除区递推的中心选择与稳定区间](../diagonal/stability.md#结论)，在[共同反项](family.md)构造中保留原高度零的 `mm` 为零。该条件在 [`FlowA`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopG.lean#L19-L23) 提供，通常的 `Good` 界本身没有这一条件。以下另可把中心反项改为
$$
\delta m_*(N,n)+\sigma e^2\epsilon^2,\qquad |\sigma|\le c_*/d ,
$$
$b_N=d=\delta_0$ 固定充分小，$\epsilon=d5^{-N}$，$e=\exp(-\ell)/\sqrt d$。$\sigma$ 在固定区间，$c_*$ 为稳定性结论中的常数。每个 $\ell$ 按[原先的顺序](source.md#极限和全阶界)取允许的任意连续聚点。

## 结论

记 $\mu=\sqrt{8\kappa},\ c=-1/(4\kappa)=-2/\mu^2$，$a_e=\chi/c_e^2$，$c_e=e/(2\pi)$。则
$$
\boxed{\begin{aligned}
a_e&=1+e^2\,A(\kappa,d,\sigma)+o(e^2),\\
A(\kappa,d,\sigma)
 &= \frac{2c}{d}D(d)-c\sigma
 -\frac{\mu}{2\pi}-\frac1{\pi\mu^2}
 -\frac{\mu^2+\mu-2}{3\pi(1+\mu)} .
\end{aligned}} \tag{1}
$$
$D(d)$ 是[累积高斯行列式有限部](trace.md#粗格-bloch-坐标)，有收敛的 Bloch 积分与树相位级数。这一项保留原末层质量配平的选择。式 (1) 的比较对给定区间中的 $\sigma$ 和聚点一致。

结合[全动量首项](stieltjes.md#定理)，设 $r=|p|^2$，$F_e^{(\sigma)}(r)$ 为 $Y=J/c_e$ 的横向乘子。则任意两个固定扰动间有
$$
F_e^{(\sigma_2)}(r)-F_e^{(\sigma_1)}(r)
=e^2\,\frac r{(1+r)^2}\frac{\sigma_2-\sigma_1}{4\kappa}
+o(e^2)
$$
在 $r\ge0$ 一致，余项也可取为 $o(e^2)\,r/(1+r)$。这是质量平方扰动在弱耦合下的响应。没有证明固定 $e$ 时谱量关于反项的可微性，或者实际谱底按同一公式移动。

## 平面求和给粗能量导数

沿用[常量背景](background.md)的记号，$V=(M5^N)^3$，$L_j=5^j,\ b_j=\epsilon L_j$，第 $j$ 步后高度为 $N-j$。取任意**固定** $i\ge0$，停在 $k=N-i$，写 $l=L_k,\ b=b_k=d5^{-i},\ g=e\sqrt b$。[重排末层](restriction.md)使反项不变。记 $U$ 为该层粗幺正规范的经典能量，$H=U''(0)$。在标签上加常量键源 $-z\sum_x a_1(x)$，其驻点 $x(z)$ 在零附近满足 $D U(x(z))=z\,\mathbf1_1$，$\mathbf1_1$ 是每站第 $1$ 个键取一的表。令
$$
\mathcal S(x)=R(x)+\tfrac12\log\det U''(x).
$$
$R$ 含径向对数 Jacobian，见[末层的光滑项](expansion.md#附加的已有输入)。则[二阶修正公式 (1)](self.md#有限环面上的二阶式)中高斯主项之外的两项，对这个常向量两端收缩，恰为
$$
-\left.\partial_z^2\mathcal S(x(z))\right|_0 .
\tag{2}
$$
这是有限维恒等式。$x'(0)=H^{-1}\mathbf1_1$，$x''(0)=-H^{-1}U_3(x'(0),x'(0),\cdot)$。对数行列式的一次求导给三阶导数的单收缩，再求导给四阶导数的单收缩减去两个三阶导数的双收缩，代入即得。平移平均不改两端均为常向量的收缩。

说明为何 (2) 给磁通的零频系数。取 $(1,2)$ 面，所有粗位置的协方差沿第 $2$ 轴 Fourier 变换，其余两轴取零。由[倒格像公式](coefficient.md#倒格像不改首项)交换坐标轴，$u^2$ 系数恰为 $a_e/b^2$。在标签上该粗面为 $D a$，先作空间求和只剩第 $1$ 键的时间差。故两端差分使低频乘子多出 $2-2\cos u$，$u^2$ 系数就是键协方差在全零频率的值。等价地，乘 $-n^2/2$ 对粗时间步 $n$ 求和，两次分部求和后得到各站求和。这里仅在有限阶主项上使用实标签，不把真实模型直接换为标签概率。具体先把所有相对位置截在 $\ell_i^2/1000$ 内，$\ell_i=-\log g$。由[平面补尾](self.md#整个空间平面)，真实测度在过极限后和近似主项在有限环面上各自补尾，乘二次位置权仍只损失 $O_b(e^{-c_b\ell_i^2})$。主项在周期盒分部求和的最外层误差亦随热力学极限消失。高斯项的全零频率值为 $b^{-2}$，由[标签协方差 (2)](label.md#粗细三阶恒等式)直接读取。

在[矢量背景 $F_t^{\rm v}$](background.md#两条背景曲线)上，粗键常值为 $bt/g$，站标签为 $b(Q(t)A_k(t)-1)/g$。这正是 $x(z(t))$，因为恒定源通过块线均值成为细格恒定源，细针残差为零，标量与细键均驻定。由 $H^{-1}\mathbf1_1=b^{-2}\mathbf1_1$，有 $z'(0)=b^3/g$，而 $z''(0)=0$ 由共轭反号。$R$ 的相互作用部分在该构形上是 $V P_k(F_t^{\rm v})$，其余和对数行列式合成 $V l^{-3}D_{\rm c}(t)$ 加常数，用[式 (3) 的两个行列式](background.md#完整-hessian-与逐步行列式)的记号。因此
$$
\frac{a_e-1}{e^2}
=-\epsilon^{-3}\left.\partial_t^2
       [P_k(F_t^{\rm v})+l^{-3}D_{\rm c}(t)]\right|_0+o_b(1).
\tag{3}
$$
右端在各有限环面先计算，等号指沿原两次极限的偏差在 $\ell\to\infty$ 时为 $o_b(1)$。如果有限环面右端未先知收敛，可对绝对差依次取上极限。常数 $b^{-3}$ 来自 $b^2/(e^2 z'(0)^2)$，再乘每粗站到每细站的体积比 $l^3$ 即为 $\epsilon^{-3}$。

## 只用最后固定步数的压力余项

记 $P_j$ 为[相互作用的每细站总和](background.md#在固定高度的比较)，$\mathcal C_j=V^{-1}[c_0^2]\sum_{r=1}^j \tfrac12\log\det H_r(F_{c_0})$，$c_0$ 表示常量实标量。本节先证
$$
[c_0^2]P_N(F_{c_0})=\sigma\epsilon/2+o(\epsilon),\qquad
[c_0^2]P_k(F_{c_0})=\sigma\epsilon/2-\mathcal C_N+\mathcal C_k+o_i(\epsilon).
\tag{4}
$$
其极限含义同 (3)，第二式的 $i$ 必须在 $\ell$ 前固定。

为证第一式，置 $D_j=1-4\kappa b_j^2/\mathrm{pin}(j)$，$D_0=1$，$m_j=\mathrm{mm}(\mu_0,N-j)$。则
$$
[c_0^2]P_j(F_{c_0})=L_j^{-3} D_j^2 m_j .
\tag{5}
$$
最细格直接成立。由[递推和抽取定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L82-L128)，当步抽取所用的函数是当步密度加 $m_{j-1}$ 乘下方 $125$ 站的标量数据平方和。将前一步的 $W$ 替换为此二次项，在所考察总和的 $c_0^2$ 系数上没有误差，正是归纳假设。对当前函数取总和，逐站重排不改总和。其标量二次系数按抽取定义为每粗站 $m_j$，因为把两标量数据分别设为独立常量时，常相位对称使纯平方项消失，交叉系数是 $\sum_x\sum_q k_q(x)$，内和对每个 $x$ 等于 $m_j$。这里所需的局部类与求和条件同[共同反项的压强证明](../diagonal/counterterm.md#由局部相互作用限制二次系数)。当前数据的一阶系数为 $D_j$，故得 (5)。

中心选择时 $m_N=0$。偏离时 $\Delta\mu_0=\sigma\epsilon/2$。由[质量方向稳定性 (2)](../diagonal/stability.md#变量和局部界)，
$$
L_N^{-2}\Delta m_N
=L_N(\sigma\epsilon/2)/D_N^2+O(\Lambda_\ell L_N|\sigma|\epsilon),
\qquad \Lambda_\ell\longrightarrow0 .
$$
代 (5) 得 (4) 第一式。此处对允许区间内的统一局部类使用 (5)，必要时先按稳定性结论取固定公共小域再选 $d$。

再从 $k$ 到 $N$ 相减。[逐步压力误差](../diagonal/window.md#结论)在每步对 $[c_0^2]$ 系数按细体积给 $O(g_f^2)=O(e^2\epsilon)$，$g_f=e\sqrt\epsilon$ 为细格电荷。故 $i$ 个步骤的总误差是 $O(i e^2\epsilon)$，得 (4) 第二式。这里一直保持 $N$ 任意大，未用 $N e^2$ 小。

## 两种背景的消去

将[背景比较 (2)](background.md#在固定高度的比较)用于 $P_k$ 及前 $k$ 步的经典行列式，后者误差可和，因为 $\sum_{j\le k} b_j\le 5b/4$。再用[完整 Hessian 的组合 (3)](background.md#完整-hessian-与逐步行列式)，得
$$
\left.\partial_t^2[P_k(F_t^{\rm v})+l^{-3}D_{\rm c}(t)]\right|_0
=D_{\rm u}''(0)
+2\epsilon^2 c\big(\sigma\epsilon/2-\mathcal C_N\big)
+O(\epsilon^3 b)+o_i(\epsilon^3) .
\tag{6}
$$
特别地所有 $k$ 之前的高频行列式系数都抵消了，剩下原末层 $N$ 的配平项。$O(\epsilon^3 b)$ 的常数不依赖停止高度 $i$。此处 $\mathcal C_N$ 即[有限部定义](trace.md)的 $C_{N,M}$，所以
$$
\mathcal C_N=(8\kappa+1)G_*+\frac{\epsilon}{d}\big(D(d)+o(1)\big)
$$
按先热力学后去格距的顺序成立。

## 实模长与实键的行列式

最后计算 $D_{\rm u}''(0)$。按[幺正规范的细格能量](classical.md#消去粗标签)直接求导。取热力学极限后，设 $k_i=2\sin(p_i/2)$，$P=|k|^2,\ A=P+\epsilon^2,\ B=P+\mu^2\epsilon^2$，积分一律用 $[-\pi,\pi]^3$ 内的 $d^3p/(2\pi)^3$。记 $h=1-\cos(\epsilon t)$。用物理模长和动能归一键作变量，键取中点相位。实模长块、实键块及交叉列为
$$
P-h k_1^2+\mu^2\epsilon^2 Q(t)^2,\qquad
P I-kk^\mathsf T+\epsilon^2 Q(t)^2(I-h e_1 e_1^\mathsf T),\qquad
2\epsilon Q(t)\sin(\epsilon t)\cos(p_1/2)e_1 .
$$
第一块的 $-h k_1^2$ 来自非零背景下径向最近邻项，若只改径向质量会遗漏它。对数行列式的二次导数中，纵向常数 $c$ 被 $-\log Q(t)$ 抵消，得
$$
\begin{aligned}
\frac{D_{\rm u}''(0)}{\epsilon^2}={}&
 \mu^2 c\int B^{-1}+2c\int A^{-1}
 -\tfrac12\int k_1^2/B-\tfrac12\int(\epsilon^2+k_1^2)/A\\
 &-4\int \frac{\epsilon^2\cos^2(p_1/2)+\sin^2 p_1}{AB}.
\end{aligned}
\tag{7}
$$
由于 $\int k_1^2/P=1/3$，且对 $\sin p_1/P$ 分部积分给
$2\int\sin^2 p_1/P^2=G_*-1/6$，右端常数项是 $2c(8\kappa+1)G_*$。

为取一次余项，用
$$
\begin{aligned}
\int(P+a^2\epsilon^2)^{-1}
 &=G_*-a\epsilon/(4\pi)+o(\epsilon),\qquad a>0,\\
\epsilon\int\frac{\cos^2(p_1/2)}{AB}
 &\longrightarrow\frac{1}{4\pi(1+\mu)},\\
\epsilon^{-1}\int\sin^2p_1\left(\frac1{AB}-\frac1{P^2}\right)
 &\longrightarrow-\frac{1+\mu+\mu^2}{12\pi(1+\mu)} .
\end{aligned}
$$
首行先减 $G_*$。三式都在 $p=\epsilon q$ 后以 $C/(|q|^2(1+|q|^2))$ 控制，最后一式把 $q_1^2$ 角平均为 $|q|^2/3$。球面积分后分式分解即可，$\mu=1$ 时用连续性。式 (7) 第一行后两项的余差仅 $O(\epsilon^2)$。故
$$
\frac{D_{\rm u}''(0)-2c(8\kappa+1)\epsilon^2 G_*}{\epsilon^3}
\longrightarrow
\frac{\mu}{2\pi}+\frac{1}{\pi\mu^2}+\frac{\mu^2+\mu-2}{3\pi(1+\mu)} .
$$

代 (6)、(3)，按原顺序先热力学、再去格距、再令 $\ell\to\infty$，与 (1) 所给系数之差的上极限至多 $C b$。最后 $i\to\infty$ 即 $b\to0$。这证明 (1)，没有对窗口门槛作同步极限的假设。再用[以 $a_e$ 定标的公式](stieltjes.md#定理)即可得两种质量间的乘子差。
