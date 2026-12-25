# 双层极点的额外质量只能落在高秩矩阵上

**研究推导，待复核。** 本页推进[投影临界剖面末段](../../../dimer-hit/projected.md#全分量仍缺的输入)提出的全分量比较。$N=3$ 时，双层极点预言的秩一主项与真实极限之差是支撑在**正定**矩阵上的正测度。$N=4$ 时差测度只可能在秩至少二处。另给出这份测度在任意一对互补坐标块上的联合密度上界。因此判定主项是否精确，可以只检验一个三阶或二阶子式。尚未证明这个子式趋零，也未由此排除单层高斯候选。

## 假设与尺度

取[投影临界剖面](../../../dimer-hit/projected.md#记号与结论)的三维假设。即零场最近邻铁磁单位球面模型，$N=3,4$，用[高温端点](../../../os/vector/endpoint.md)的周期磁化率阈值和高温侧极限态，不作自发磁化阈值相同的假设。取立方体窗，假定[平方尾部条件](../../../dimer-hit/highpass.md#临界自由态上的充分输入)。$Y_i$ 是自旋除以窗内单分量协方差算子范数的平方根，$K$ 为 $Y$ 的单分量协方差，$K v=v>0$，$\|v\|_2=1$，其特征值记为 $1=\ell_1>\ell_2\ge\cdots$。独立副本用撇号表示。设
$$
 M=\sum_i v_iY_i,\quad d=1-\mathbb E(M^1)^4/3,\quad
 \eta=d^{1/4},\quad
 W=\sum_i Y_i\cdot Y'_i,\quad U=M\cdot M',\quad
 D=\prod_{j\ge2}(1-\ell_j^2)^{-1/2}.
$$
所用二点条件保证一致次谱隙和特征值平方尾紧，特别 $1\le D\le C$。假设 $d\to0$，取[单层大场](../response/ising.md#固定空间分块的双层窗口)的零点子列，写
$$
 e^{-|u|^2/(2\eta^2)}\mathbb E e^{u\cdot M/\eta}\to {\cal L}(u),
 \qquad F(x)={\cal L}(\sqrt{x}e_1)^2\quad(x\ge0).
$$
由该页给出的乘积，$F(0)=1$，且若 $g=-\log F$，则
$$
 0\le g''(x)=\tfrac12(1-\sum_j a_j^2)+
     \tfrac12\sum_j a_j^2(1+a_jx/2)^{-2}\le\tfrac12.
$$
因而
$$
 0\le F(x)F(y)-F(x+y)\le F(x)F(y)\min(1,xy/2).                \tag{1}
$$
这些记号也适用于较低维的 $u$，用零补足。为从原稿换单位，令 $\psi(t)=t^2/2-\log\mathbb E e^{tM^1}$，$\psi(T_*)=1$。则 $\eta T_*\to r_*$，其中 $g(r_*^2)=2$。这是因为 $g$ 严格递增且无界，由局部一致收敛及单调性可夹逼根。

## 矩阵极限

在实 $N\times N$ 矩阵空间上取未归一测度
$$
 T=\eta^2\sum_i Y_i {Y'_i}^{\mathsf T},\qquad
 \mu_R(f)=\frac{\eta^N}{D^N}\,\mathbb E[e^W f(T)] .
$$
则 $\mu_R$ 弱相对紧，且对某个 $c>0$ 有 $\sup_R\mu_R(e^{c\|T\|_{\rm F}})<\infty$。每个弱极限均形如
$$
 \boxed{\quad
 \mu=\mu_*+\rho,\qquad
 \mu_*(f)=(2\pi)^{-N/2}\int_{\mathbb R^N} F(|u|^2) f(uu^{\mathsf T})\,du .
 \quad}                                                            \tag{2}
$$
$\rho$ 是正的、共轭旋转不变的有限测度，集中在实对称半正定矩阵上。下节确定秩限制。

先证紧性。将内部分成 $2$ 与 $k=N-2$ 两块，按[投影临界剖面](../../../dimer-hit/projected.md)的振幅比较及式 (3)，对某个 $b>0$ 有
$$
 \frac{\eta^N}{D^N}\mathbb E e^{(1+b\eta^2)W}
 \le \frac{\eta^2}{D^2} Z_2(1+b\eta^2)\,\frac{\eta^k}{D^k}Z_k(1+b\eta^2)\le C .
$$
右边按两块各计一次。对任意实矩阵 $A$，令 $Z(A)=\mathbb E\exp(\sum_i Y_i^{\mathsf T}A Y'_i)$。两层独立，指数的第 $n$ 项为同一矩张量在 $(I\otimes A)^{\otimes n}$ 下的二次型除以 $n!$。取算子范数即得 $Z(A)\le Z(\|A\|_{\rm op} I)$。取 $A=I+\eta^2 B$、$\|B\|_{\rm op}\le b$，得 $\mu_R(e^{\langle B,T\rangle})\le C$，这里用 Frobenius 内积。对各元素取正负号组合即得所需指数矩。

对每一正交矩阵 $O$，旋转第二层给
$$
 \mu_R\left(\exp\{\eta^{-2}\langle O-I,T\rangle\}\right)=\mu_R(1).
$$
故极限几乎处处 $\langle O,T\rangle\le\operatorname{tr}T$，取可数稠密集后对一切 $O$ 同时成立。沿任意旋转群的一参数子群在零处求导得 $T$ 对称。再取 $O=I-2ee^{\mathsf T}$ 即知 $T\succeq0$。共轭不变性来自两层的同时旋转。

为证 (2) 中的正性，在 $e^U$ 下用[余模式的实场逼近](../../../dimer-hit/transverse.md#余模式的实场逼近)式 (8) 及该页的秩一辅助场积分。沿再取的特征值收敛子列 $\ell_j\to l_j$，在归一化的 $e^U$ 律下有
$$
 (T,W-U)\ \Longrightarrow
 (uu^{\mathsf T},\mathcal R),\qquad
 \mathcal R=\sum_{j\ge2}l_jG_j\cdot G'_j ,
$$
$u$ 的密度正比于 $F(|u|^2)$，独立于所有标准高斯向量。这里补充从迹到矩阵的一步。给定辅助实场后，独立两层各自投影到 $P=I-vv^{\mathsf T}$。每一分量的投影均值二范数为 $o(1)$，投影协方差的 Frobenius 范数有界，见上述式 (8) 前的估计。故任意两个分量在两层间的投影内积有界于 $L^2$，只需对两层的二阶矩阵取迹乘积。乘 $\eta^2$ 后逐项趋零。在辅助场积分中差模式因子至多一，带 $\psi$ 的因子有可积上界，故结论可连同有界测试传递。余下 $\eta^2 M{M'}^{\mathsf T}$ 正给所示秩一矩阵。

对任意非负有界连续 $f$，先以 $e^{W-U}\wedge L$ 乘入上式，再令 $L\to\infty$。因
$$
 \eta^N\mathbb E e^U\to\mu_*(1),\qquad
 \mathbb E e^{\mathcal R}=\prod_{j\ge2}(1-l_j^2)^{-N/2}=\lim D^N ,
$$
得到 $\mu(f)\ge\mu_*(f)$。这里没有假定余模式指数一致可积。

## 两块的联合密度比较

令 $E$ 为任意二维正交投影，$x=\operatorname{tr}(ET)$，$y=\operatorname{tr}((I-E)T)$，$k=N-2$。记
$$
  w_m(x)=\frac{x^{m/2-1}}{2^{m/2}\Gamma(m/2)}\quad(x>0).
$$
用下标 $E$ 表示向 $(x,y)$ 的推前。则有如下**测度**比较，
$$
  \boxed{\qquad
 0\le d\rho_E(x,y)\le w_2(x)w_k(y)
                  [F(x)F(y)-F(x+y)]\,dx\,dy .
 \qquad}                                                           \tag{3}
$$
右边在开正象限外为零。只在实轴比较母函数大小未必给出 (3)，这里需要在展开阶数上使用负关联。

写 $W_E=x/\eta^2$，$W_{E^\perp}=y/\eta^2$。原始两层独立律满足对任意整数 $a,b\ge0$，
$$
 0\le\mathbb E W_E^a W_{E^\perp}^b
       \le\mathbb E W_E^a\ \mathbb E W_{E^\perp}^b .               \tag{4}
$$
确实，条件于两层的两块长度，方向积分独立。每一块的竖直点积之和的任意整数幂在方向积分后非负且随本块振幅递增。对二维块，把余弦差的乘积展开成非负系数的整荷余弦，再用两张独立角图上的 Ginibre 不等式。一维块同理用 Ising 的 Griffiths 不等式。两块振幅的变化方向相反，故由[振幅分解](../../../os/vector/cluster.md#振幅单调差与正链权)的 FKG 得 (4)。先在有限体积操作再传到每个固定窗。

把权
$$
 \frac{\eta^N}{D^N}\frac{\mathbb E W_E^a W_{E^\perp}^b}{a!b!}
$$
放在 $(\eta^2 a,\eta^2 b)$ 上，得正测度 $\pi_R$。相应地对单块 $m=2,k$ 定义
$$
 \pi_{R,m}=\frac{\eta^m}{D^m}
       \sum_{a\ge0}\frac{\mathbb E W_m^a}{a!}\delta_{\eta^2 a}.
$$
于是 $\pi_R\le\pi_{R,2}\otimes\pi_{R,k}$。由[投影临界剖面 (3)](../../../dimer-hit/projected.md#记号与结论)在 $q=e^{s\eta^2}$ 的形式，
$$
 \pi_{R,m}\ \Longrightarrow\ w_m(x)F(x)\,dx .
$$
确实其矩母函数在零附近收敛到 $(2\pi)^{-m/2}\int e^{s|u|^2}F(|u|^2)\,du$。这里 $(q-1)T_*^2\to s r_*^2$，可用非负系数夹逼到固定参数，再对积分改单位。对联合测度同样有
$$
 \int e^{sx+ty}\,d\pi_R
   =\int\exp\left(\frac{e^{s\eta^2}-1}{\eta^2}x+
                   \frac{e^{t\eta^2}-1}{\eta^2}y\right)\,d(\mu_R)_E
   \longrightarrow \int e^{sx+ty}\,d\mu_E
$$
对零附近的 $s,t$ 成立，最后一步用矩阵的一致指数矩。因此 $\pi_R\Rightarrow\mu_E$。比较传到极限后，扣掉 $\mu_*$ 的推前 $w_2(x)w_k(y)F(x+y)\,dx\,dy$ 即证 (3)。

## 额外质量的秩

写 $\lambda_1(T)\ge\cdots\ge\lambda_N(T)\ge0$ 为极限矩阵的特征值。对任意 $0<\delta\le1$、$j=1,\ldots,N-1$，有
$$
 \rho\{\lambda_{j+1}(T)\le\delta,\ \operatorname{tr}T\le A\}
 \le C_{A,N}\delta^{1+k/2-jk/2}.                                  \tag{5}
$$
只在右幂为正时使用。由 (1)、(3)，$\rho\{y\le2\delta\}\le C\delta^{1+k/2}$，对所有 $E$ 一致。反向随机均匀选取 $I-E$ 的 $k$ 维子空间。对固定满足左边事件的 $T$，要求此子空间在前 $j$ 根特征向量所张空间上的投影平方范数很小。在所需的 $j\le N-k=2$ 时，这个要求有概率至少 $c_{A,N}\delta^{jk/2}$。具体取标准独立高斯 $N\times k$ 矩阵 $G$ 的列空间，以 $T$ 的特征基为坐标。前 $j$ 行的 Frobenius 范数平方要求至多 $\delta/(1+A)$，余行组成的矩阵最小奇异值至少一。两个事件独立，后者概率有正底。于是 $G(G^{\mathsf T}G)^{-1/2}$ 的前 $j$ 行平方和仍至多 $\delta/(1+A)$，前 $j$ 根特征向量给 $y$ 的贡献至多 $\delta$，其余至多 $k\delta$。故在上述上界中改用 $y\le(1+k)\delta$ 即得 (5)。$j>2$ 时右幂非正，由总质量有限已足够。

令 $A\uparrow\infty$ 前先令 $\delta\downarrow0$，得
$$
 \begin{array}{ll}
 N=3:& \rho\{\operatorname{rank}T<3\}=0,\\
 N=4:& \rho\{\operatorname{rank}T<2\}=0 .
 \end{array}                                                       \tag{6}
$$
特别两种情形下真实极限在秩一集合上的限制恰为 $\mu_*$。

## 一个子式的判据

取 $r=3$（$N=3$）或 $r=2$（$N=4$），$T_{[r]}$ 为左上 $r$ 阶子矩阵。由 (2)、(6) 及一致指数矩，
$$
 \boxed{\quad
 \frac{\eta^N}{D^N}\mathbb E e^W\to\mu_*(1)
 \quad\Longleftrightarrow\quad
 \frac{\eta^N}{D^N}\mathbb E[e^W\det T_{[r]}]\to0 .
 \quad}                                                            \tag{7}
$$
事实上，每个极限中 $r$ 阶主子式均非负，总和为第 $r$ 个基本对称式。在秩至少 $r$ 处总和严格正，且共轭不变性使每个主子式积分相同。任一侧成立便排除全部额外质量。此时也得到 $\mu_R\Rightarrow\mu_*$，容许插入零附近的任意实矩阵指数测试，包括 $q=1+s\eta^2$ 的窗口。

右边在每个固定窗本身就非负。设 $J$ 遍及 $r$ 元空间点集，$A_J$ 为首 $r$ 分量在这些点所成矩阵的行列式。由 Cauchy–Binet 和双层展开，
$$
 \mathbb E[e^W\det T_{[r]}]
  =\eta^{2r}\sum_J\sum_{n\ge0}\frac1{n!}
    \left\|\mathbb E[A_J Y^{\otimes n}]\right\|^2 ,
$$
其中 $Y$ 拼入全部空间和内部坐标。这个等价条件只要求反对称张量的和在所示尺度消失，尚未给出该估计。尤其 (3) 限制的是两块迹的联合律，远离坐标轴的正定矩阵上仍可有额外质量。即使 (7) 成立，得到的也是 $d\to0$ 假设下的精确压力剖面，仍需独立的原图压力控制才能从此路线推出非高斯性。

## 只需余迹在极点尺度下消失

还可直接放宽[投影临界剖面末段](../../../dimer-hit/projected.md#全分量仍缺的输入)提出的余迹条件。设 $\mathbb E_W$ 为归一化的 $e^W$ 加权。仍在本页假设下，
$$
 \boxed{\quad
 \frac{\eta^N}{D^N}\mathbb E e^W\to\mu_*(1)
 \quad\Longleftrightarrow\quad
 \eta^2\mathbb E_W(W-U)\to0 .
 \quad}                                                            \tag{8}
$$
故不需先把 $\mathbb E_W(W-U)$ 控制成 $O(1)$。证明用的是在两块中插入磁化的高次幂。

将 $V=\eta M$、$V'=\eta M'$ 加到 $\mu_R$ 的变量中。先看只耦合二维块 $E$ 的 $e^{W_E}$ 律。对任一该块内单位向量 $e$，有
$$
 \mathbb E_{W_E}(e\cdot V)^2\le C.
$$
确实由[投影临界剖面 (1)](../../../dimer-hit/projected.md#记号与结论)，左侧至多 $\eta^2(1+\operatorname{tr}B)$，而 $2\operatorname{tr}B=\mathbb E_{W_E}W_E=O(\eta^{-2})$ 由其式 (3)、(4) 得出。以 $e$ 为特殊轴，竖边作用只耦合两轴，满足[实各向异性 Lee–Yang 条件](../../../continuity/cone-source.md#实铁磁图)。故此读数有一致高斯矩母函数上界，特别 $|EV|$ 的任意固定阶矩一致有界。这里 $EV$ 指投影作用于向量。由该稿的式 (4) 换单位，在只耦合这一块时，
$$
 (|EV|^2,\eta^2W_E)\Rightarrow (x,x),\qquad
 x\text{ 的密度正比于 }w_2(x)F(x).
$$
对原 (4) 两侧在二维块内插入 $|EV|^{2h}$，$h$ 为任意非负整数，右边插在对应的那一块上。比较仍成立，因为插入量也是非负系数的平面点积乘积之和。对层交换也同样成立。于是全耦合下 $V,V'$ 的每个固定阶矩均有界，得到与 $T$ 的联合紧性。

对任意联合极限 $\widetilde\mu$，以 $x,y$ 仍记 $T$ 的两个块迹，有
$$
 \int |EV|^{2h}\,\mathbf1_{(x,y)\in C}\,d\widetilde\mu
  \le\int_C x^h w_2(x)F(x)w_k(y)F(y)\,dx\,dy                         \tag{9}
$$
对任意 Borel 集 $C$ 成立。确实，重复 (4) 后的阶数测度比较，在二维块那一因子上插入磁矩。其极限多出 $x^h$，因为该块极点处联合收敛，且磁矩有任意高阶界、迹有一致小指数矩。全耦合侧同理由联合弱收敛及这些矩界识别加权测度。

在 $x\le a$ 上由 (9) 估计 $|EV|^2\ge b$ 的质量，对 $0<a<b$ 令 $h\to\infty$ 得零。取可数稠密的一组阈值及二维投影，再用连续性，得 $\widetilde\mu$ 几乎处处同时对所有二维投影有
$$
             |EV|^2\le\operatorname{tr}(ET).
$$
对坐标平面求和，故 $|V|^2\le\operatorname{tr}T$。若取等，则每一正交基的所有坐标平面均取等，于是 $T=VV^{\mathsf T}$。确实，取差矩阵的特征基，任意两个特征值之和均为零，而 $N\ge3$。

另外有不依赖窗口的差模式界 $\mathbb E_W|M-M'|^2\le N$。补入标准高斯向量 $G$，独立于已经按 $e^W$ 加权的双层，观测 $H=Y+Y'+G$。给定 $H$，两层独立同分布，因为联合权中
$$
 W-\tfrac12\|H-Y-Y'\|^2
 =-\tfrac12\|H\|^2+
   \left(H\cdot Y-\tfrac12\|Y\|^2\right)+
   \left(H\cdot Y'-\tfrac12\|Y'\|^2\right).
$$
记 $H_v=\sum_i v_i H_i$，则
$$
 0\le\mathbb E_W[(H_v/2-M)\cdot(H_v/2-M')]
       =\tfrac14(N-\mathbb E_W|M-M'|^2)
$$
由条件独立即得。因此 $V=V'$ 在联合极限下成立。

最后，沿任一联合收敛子列，
$$
 \lim\eta^2\mathbb E_W(W-U)
  =\frac1{\mu(1)}\int(\operatorname{tr}T-|V|^2)\,d\widetilde\mu .
$$
若此值为零，前面的取等条件给 $T=VV^{\mathsf T}$，由 (6) 无额外质量。反向若无额外质量，在 (2) 的证明中把 $V,V'$ 也带入测试。主项提升为 $(T,V,V')=(uu^{\mathsf T},u,u)$ 的正下界，因总质量相同即为全部联合极限，故上式为零。这就证明了 (8)。尚缺在全耦合原图上排除 $\operatorname{tr}T>|V|^2$ 的质量。
