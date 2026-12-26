# 磁场真空表示上的局域流

**条件推导，待复核。** 取[共同重构](reconstruction.md)和[线性能量界](strong.md)，也可用[带权列](selected.md)。磁场有非零分离协方差。令 $\mathcal H$ 为共同真空空间，
$$
 \mathcal K=\overline{\{B\Omega:B\text{ 为纯磁多项式}\}},
 \quad P=1_{\mathcal K},\qquad
 \mathcal D_\Phi=\mathcal K\cap\mathcal D_\infty .
$$
在 $\mathcal K$ 上记磁场生成的 von Neumann 网为 $M(O)$，生成元取实磁涂抹的酉群。定义
$$
              k^\mu(f)=Pj_M^\mu(f)|_{\mathcal D_\Phi}.
$$

**定理。** $k$ 在纯磁真空表示中给出一个非零守恒 Lorentz 向量 Wightman 场。它在实测试上本质自伴，既与磁场又与自身强局域。对每个双锥 $O$，$\operatorname{supp} f\subset O$ 时有
$$
     e^{\mathrm i s\overline{k^\mu(f)}}\in
              M(O')'=\bigcap_{W\supset O}M(W),                         \tag{1}
$$
$W$ 遍历楔区。全部纯磁词之间的**单次**流插入保持不变，包括严格有序欧氏时间的值。截断荷 $Q^k_{\chi,g}$ 在内区实现单位内部旋转，也固定内区的 $k$。最后这一条对 $k$ 自身使用[远处二点界](selected.md#远处的截断荷)，其余结论只需局部输入。

(1) 给出磁网的局域对偶网内的实现。若另知磁网的双锥 Haag 对偶，则可将右端换为 $M(O)$。下面还给出判断压缩是否保留**所有**多流的单个数值条件。

## 约化与压缩

纯磁子空间在 Poincaré 群和内部群下不变，故 $P$ 与它们及能量谱投影交换。纯磁多项式真空域在 $\mathcal D_\Phi$ 中图稠密，沿用[时间卷积](strong.md#从板读出实时间算子)即可。于是磁场在 $\mathcal D_\infty$ 上保持 $\mathcal D_\Phi$。其限制仍满足[线性能量界 (2)](strong.md#从板读出实时间算子)，故实涂抹在 $\mathcal K$ 中本质自伴。全空间自伴闭包的两枚非实预解算子在 $\mathcal K$ 中限制为该限制的预解算子，因为后者已经解出 $\mathcal K$ 上的相应方程。因此 $\mathcal K$ 约化磁场，$P$ 在 $\mathcal D_\infty$ 上与它们交换。

压缩 $k$ 也继承线性能量界及该界所需的时间导数估计。在 $\mathcal D_\Phi$ 中，守恒、协变、对实磁场与 $k$ 的实测试对称性、类空分离时 $[k,\Phi]=0$ 及
$$
 [Q^k_{\chi,g},\Phi(f)]=-\mathrm i(\delta\Phi)(f)                       \tag{2}
$$
直接由压缩得到。内区条件按[局部电荷](charge.md#局部电荷)。由[酉群论证](strong.md#酉群和强交换)得本质自伴和与磁场的强局域性。若 $k=0$，(2) 迫使两个磁场都为零。任一带一枚 $k$ 的磁 Wightman 词与原来一致，因为可把 $P$ 移到真空。谱延拓保留这个等式。这里没有由单次插入指定新的欧氏接触处方。

## 磁楔

说明所用的楔对偶。可对照 [Guido，定理 3.3 与推论 3.4](https://arxiv.org/pdf/0812.1511#page=15)。在这里直接用[有序词的实闭包](../../../ising-to-o-n/work/xy-cft/action/pair.md#有序词的实闭包)的论证，不需其中关于热双态的假设。

取 $W_\pm=\{\pm y>|t|\}$。在 $W_+$ 内取实磁词，支撑的每一组点 $q_1,\ldots,q_n$ 满足 $q_l-q_{l-1}\in W_+$，$q_0=0$。这些词的向量属于 $\overline{M(W_+)_{\rm sa}\Omega}$。确实，各槽两两类空，酉群强交换，每个实槽可用有界的 $\sin(s\Phi(f))/s$ 逼近，乘积在真空上收敛由共同不变图域上的微分给出。取全部光滑紧支测试即可。各阶的有序构形含乘积开集，从真空出发的正谱管域唯一性保证这些词的复张成稠密。同理对负楔。故真空对两磁楔循环且分离。

若 $V(u)=e^{\mathrm i uB}$ 是 $(t,y)$ 平面上把 $(0,1)$ 推到 $(\sinh u,\cosh u)$ 的推进，$\Theta$ 是在实磁分量上作 $(t,x,y)\mapsto(-t,x,-y)$ 的反酉反射，则正楔的上述实词满足 $e^{-\pi B}\xi=\Theta\xi$。此处 $\Theta$ 可从欧氏实分量的共轭和空间 $y$ 反射得到。为看延拓，把每条差向量推进 $u+\mathrm i\theta$，$0<\theta<\pi$，虚部为未来类时。紧支在严格有序区的测试给谱变量上 $e^{-c\sin\theta\sum |p_l|}$ 的上界，$u$ 在紧集。靠近两边时按可逆的实部线性变换作分部积分，其余每次微分所生的 $\sin\theta\sum |p_l|$ 被这个衰减吸收，故有两个连续的向量边值。上边界正是反射后再实推进。先压到 $B$ 的任意有界谱段比较延拓，再去掉谱段即得公式。

有序词的复张成在实推进下不变，故是 $e^{-\pi B}$ 的图核心。具体地，先用推进的高斯卷积把 Hilbert 范数中的逼近变成图范数逼近，再对单个词用推进 Riemann 和恢复。于是两楔的 Tomita 算子分别满足
$$
      S_+\supset\Theta e^{-\pi B},\qquad
      S_-\supset\Theta e^{\pi B}.
$$
两右端互为伴随，而 $S_-\subset S_+^*$ 由局域性成立，故都是等号。由 Tomita 定理及 $\Theta$ 的几何作用，
$$
                      M(W_+)'=\Theta M(W_+)\Theta=M(W_-).
$$
协变性给所有楔。每个双锥的类空补由与之类空的楔覆盖，且相对开集覆盖可以用光滑分割作用于磁测试。分割后的酉均属于相应并生代数，原场的闭包亦从属该代数。后一句可用有限和的本质自伴性和 Lie 乘积公式，或以酉交换子保持各闭算子的公共定义域证明。由此得 (1) 的等号。前节的相对强局域性给 (1) 的从属。

特别地，对可被一对相反楔隔开的两枚 $k$，其酉群强交换。对任意严格类空的两紧支撑，先取充分细的有限分割，使任意跨组小片可被某对相反楔隔开。在 $\mathcal D_\Phi$ 上把小片的算子交换子加起来，再用[图域微分](strong.md#酉群和强交换)，得一般的强交换。这样补齐了自局域性。各阶真空矩由图域估计连续于 Schwartz 测试，谱条件由原表示限制，真空循环性由纯磁场已经满足，故得到所称的 Wightman 场。

## 实时间局域向量的低能部分

下面引理仅用两空间维、谱锥和局域性。设 $A$ 是任意紧支实时间局部多项式，或任意有界局部算子。则
$$
              \|\mathbf1_{0<H\le\epsilon} A\Omega\|^2
                    \le C_A\epsilon,\qquad 0<\epsilon\le1 .             \tag{3}
$$
记 $\mu,\nu$ 为 $A\Omega,A^*\Omega$ 的平移谱测度，约定 $U(t,x)=e^{\mathrm i tH-\mathrm i x\cdot\mathbf P}$。真空交换子
$$
 \langle\Omega,[A^*,\alpha_{t,x}(A)]\Omega\rangle
      =\int e^{\mathrm itE-\mathrm ix\cdot p}\,d\mu
         -\int e^{-\mathrm itE+\mathrm ix\cdot p}\,d\nu
$$
在 $t$ 有界时有紧的空间支撑，且绝对值至多两谱测度的总质量之和。取实光滑短时间窗 $h$，$\int h=1$。用紧支时间测试使 $e^{\mathrm itE}$ 的权为 $E|\widehat h(E)|^2$，即自相关核的一次导数乘常数。所得空间函数是正测度
$$
   \int_{E\ge0} E|\widehat h(E)|^2
                \big(d\mu(E,p)+d\nu(E,-p)\big)
$$
的 Fourier 变换。由紧支与有界，该测度有有界密度。对 $b$ 充分小，$b/2<E\le b$ 的谱落入 $|p|\le b$，此处权至少 $c b$，故该壳的 $\mu$ 质量至多 $C_A b$。二进求和并用总质量即为 (3)。常数可只依赖支撑直径和两向量范数。

## 压缩荷也固定压缩流

令 $R\ge1$，$\chi_R(x)=\chi(x/R)$，$\chi$ 在半径二球上为一，$g_R(t)=R^{-1}g(t/R)$，$\operatorname{supp}g\subset(-1,1)$，$\int g=1$。写 $Q_R=Q_{\chi_R,g_R}$。若有[远处的流二点界](selected.md#远处的截断荷)，令 $0\le\eta<1/2$ 为其中的损失，一致版本取零。对固定局部多项式或有界局部算子 $A$ 有
$$
       \big|\langle (1-P)Q_R\Omega,A\Omega\rangle\big|
                  \le C_A R^{-1/2+\eta}.                              \tag{4}
$$
这里去掉 $1-P$ 也成立。事实上，用 $d\lambda$ 表示 $j_M^0$ 的真空二点正谱测度。严格正欧氏时间的点核给
$$
 \int e^{-sE}d\lambda(E,p)=-S_{\tau\tau}(s,0)
               \le C s^{-4+2\eta}\qquad (s\ge1).
$$
故 $E\le b\le1$ 的 $\lambda$ 质量至多 $C b^{4-2\eta}$，特别无零点原子。对 $E\in(b/2,b]$，$Q_R\Omega$ 的范数至多
$C_N R^2 b^{2-\eta}(1+Rb)^{-N}$，因测试的 Fourier 乘子是 $R^2\widehat g(RE)\widehat\chi(Rp)$，空间符号任取一致约定。另一槽由 (3) 付 $C_A b^{1/2}$，$1-P$ 是与谱交换的收缩。二进求和，$E>1$ 用温和性付任意高次下降，即得 (4)。

对 $\mathcal D_\Phi$ 上固定的 $k^\mu(f)$，$[Q_R^k,k^\mu(f)]$ 对充分大的 $R$ 恒定，且等于满足[内区条件](charge.md#局部电荷)的任一截断所给的交换子。这由 $k$ 的守恒和自局域性给出。对固定空间窗，时间导数只读空间切口，故可先把时间窗收至靠近被测点的短窗。两空间窗之差就在类空处。对一般测试先分为足够小的支撑片，在每片各作这一调整。

在两纯磁词 $B\Omega,C\Omega$ 之间读这个交换子。记 $j=j_M^\mu(f)$。原交换子 $[Q_R,j]$ 为零，压缩造成的差只有
$$
          -P Q_R(1-P)j P + Pj(1-P)Q_R P .
$$
因 $[Q_R,B]$ 是纯磁词的线性组合，有
$(1-P)Q_R B\Omega=B(1-P)Q_R\Omega$，$C$ 同理。故两项分别归约到 (4) 对固定局部词 $B^*j C,C^*j^*B$ 的配对或其共轭。它们趋零，恒定交换子遂为零。由图稠密性，
$$
           [Q_{\chi,g}^k,k^\mu(f)]=0
$$
在 $\mathcal D_\Phi$ 上成立。结合 (2) 和[局部酉实现](strong.md#电荷的局部酉实现)的微分证明，压缩荷就在内区磁场和压缩流共同生成的代数上实现内部旋转。这里没有把 $Pe^{\mathrm i s Q_R}P$ 当成压缩荷的酉群。

## 一个数判断所有多流

固定任意 $t>0$。记
$$
  v_t=e^{-tH} j_M^0(0,0)\Omega,\qquad
  N(t)=\|v_t\|^2=-S_{\tau\tau}(2t,0),\qquad
  N_\Phi(t)=\sup_{B\Omega\ne0}
       \frac{|\langle B\Omega,v_t\rangle|^2}{\|B\Omega\|^2},
                                                                         \tag{5}
$$
$B$ 遍历纯磁多项式。这里的点态有一段正热隙，可用任意光滑近似恒等逼近。由正谱测度的温和性和谱锥，逼近在 Hilbert 范数收敛。分子只用带一个流的磁词，亦可用稠密的正时间有序纯磁准备取上确界。于是
$$
 0<N_\Phi(t)=\|Pv_t\|^2\le N(t),\qquad
 \boxed{\ \ N_\Phi(t)=N(t)\text{ 在某一 }t>0\text{ 成立}
                         \ \Longleftrightarrow\ \mathcal H=\mathcal K.\ \ }         \tag{6}
$$

确实，若 $(1-P)v_t=0$，实平移后仍为零，故对每个 $f$ 有
$e^{-tH}(1-P)j_M^0(f)\Omega=0$。热半群单射及 Lorentz 协变性使全部分量的真空向量都在 $\mathcal K$ 内。同理，若 $Pv_t=0$，全部 $k$ 的真空向量都为零。后一情形不可能，因为单个紧支 $k(f)$ 与类空处的所有磁词交换，故杀掉那些词作用于真空的稠密集，闭性就给零算子，与 (2) 矛盾。

回到等号情形。对每个紧支 $j=j_M^\mu(f)$，选与支撑类空的小开集 $D$。任意支在 $D$ 内的磁多项式 $A$ 满足 $j A\Omega=A j\Omega\in\mathcal K$。这些 $A\Omega$ 在 $\mathcal D_\Phi$ 中图稠密。先在 $D$ 内较小开集用正谱管域唯一性得 Hilbert 稠密，再用足够短的时间卷积使平移后的支撑仍在 $D$ 内，重复前节的图逼近。故每个 $j$ 保持 $\mathcal D_\Phi$。全体紧支共同多项式真空向量都在 $\mathcal K$ 中，得 $\mathcal H=\mathcal K$。反向显然。

因此若 (6) 严格不等，压缩已经改变分离的两流二点。若取等，原共同理论的全部实时间多流及其有序欧氏值就在纯磁空间中实现。此判断本身不比较两种不同的碰撞延伸。
