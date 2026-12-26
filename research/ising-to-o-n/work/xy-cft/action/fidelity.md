# 两层局部酉修正下的交换保真度

**研究推导，待复核。** 给出适用于一般量子态的熵下界。在[两副本交换](../intersect/swap.md)中，它允许将补区的一份任意修正改成按指定方向依次作用在两段上的酉。用于三维自由 XY 的原格低能态时，以[逐边熵](edge.md)付严格次线性的对数代价。这里的辅助空间只作为两次作用间的存储，不是低能量的物理副本。

## 定理

给定纯态 $\psi$，全系统分为 $A,B,L,R$。另将 $AB$ 分为 $X,Y$，要求这两种分区都是同一组因子的划分，即
$$
           A=A_X A_Y,\quad B=B_X B_Y,\quad
                   X=A_X B_X,\quad Y=A_Y B_Y .
$$
某些因子可为空。以粗体表示两副本，例如 $\mathbf L=L_1L_2$，$\Psi=\psi^{\otimes2}$。记 $S_A$ 为在两副本间交换 $A$ 的酉。另取初始为纯态 $0$ 的系统 $M$。定义
$$
      \gamma=\sup_{M,U,V}
        \left|\left\langle \Psi\otimes 0,\,
                  S_A\,U_{\mathbf L M} V_{\mathbf R M}\,
                                     \Psi\otimes 0\right\rangle\right| ,
$$
其中两个酉可依赖 $\psi$。则
$$
  \boxed{\qquad
          \gamma\ \ge\
          \exp\{-2 I(A:B)-I(L:Y\mid X)-I(R:X\mid Y)\}.
        \qquad}                                                      \tag{1}
$$
右侧使用原来单副本 $\psi$ 的 von Neumann 互信息。对可分 Hilbert 空间，下文要求所列因子的单体熵都有限。

这里 $V_{\mathbf R M}$ 先作用。若一份算子 $Z$ 在 $\mathbf R M$ 上恒等，对它作上述总酉的共轭时，第一道门完全消失。第二道只会在 $\mathbf L M$ 上添支撑。因此式 (1) 能把两段上必须隔开的两种代数作用分开。没有要求 $U,V$ 自己保持低能量。

## 纯化变分的乘法

先处理有限维。令 $\mathbf D=\mathbf X\mathbf Y$，另记 $\Xi=S_A\Psi$。等价地，
$$
    \gamma=\sup_{U,V}
        |\langle V\Psi,U\Xi\rangle|,\quad
     V:\mathbf R\to\mathbf R M,\qquad
     U:\mathbf L\to\mathbf L M,\quad \|V\|,\|U\|\le1 .                \tag{2}
$$
取内积的共轭并将原先的第一份酉取伴随即得等距版本。收缩可补成等距，两份所添的余项用不同的 $M$ 直和标号，均不影响配对。再将等距延成酉即可。

对一般的两份输入 $a_{ldp},b_{drq}$ 考虑同一式，$l,r,d$ 分别为 $\mathbf L,\mathbf R,\mathbf D$ 的指标，$p,q$ 是两份输入中 $V,U$ 所作用的指标。令
$$
     K_{rp,lq}=\sum_d \bar a_{ldp} b_{drq}.
$$
(2) 是
$\left|\sum_{rp,lq,m} K_{rp,lq}\overline{V_{rm,p}}U_{lm,q}\right|$
的上确界。这个值对于两组资料的张量积恰按乘法组合。

确实，取 $M$ 指标为列，$V_{rm,p},U_{lm,q}$ 的行向量形成一个 Gram 矩阵
$$
      \begin{pmatrix} G & D\\D^*&J\end{pmatrix}\ge0,\qquad
      \operatorname{Tr}_{\mathbf R}G\le1_p,\quad
      \operatorname{Tr}_{\mathbf L}J\le1_q .
$$
部分迹是原有收缩平方的转置。任何这样的矩阵都可由某个 $M$ 实现。调节相位后，目标为 $\Re\operatorname{Tr}D^* K$，对偶为
$$
    \inf\frac{\operatorname{Tr}E+\operatorname{Tr}F}{2},\qquad
     \begin{pmatrix}
         1_{\mathbf R}\otimes E & K\\
         K^* & 1_{\mathbf L}\otimes F
       \end{pmatrix}\ge0 .                                          \tag{3}
$$
可由两个部分迹约束的拉格朗日乘子得到，非对角号的改变用一次酉共轭。两侧都有严格可行点，故有限维强对偶适用。对偶中把 $E,F$ 分别乘 $t,t^{-1}$ 可使两迹相等，零值时用极限。两份对偶可行矩阵作张量积，再取同步的两个对角块及其间的非对角块，就给出目标值相乘的可行解。反向用原收缩的张量积。因此，对 $n$ 份 $\psi$ 一起做同样的**两副本**试验，最优值恰为 $\gamma^n$。

## 一般态上的一次试探

这一节以 $\psi$ 表任意单份输入，并不要求它有平谱。取同一空间内的向量 $\chi$，不必归一，另取两个正交投影 $P_{LX},Q_{YR}$，满足
$$
                         P_{LX}\chi=Q_{YR}\chi=\phi .
$$
它们可以在 $LX\mid YR$ 的 Schmidt 分解中同时选取一组指标。记
$$
     \mathcal C=\chi^{\otimes2},\quad
     \widetilde{\mathcal C}=S_A\mathcal C,\qquad
     \mathcal P=P_{LX}^{\otimes2},\quad
     \widetilde{\mathcal Q}=S_A Q_{YR}^{\otimes2} S_A .
$$
因为 $S_A$ 分别在 $\mathbf X,\mathbf Y$ 内换位，$\mathcal P$ 只作用在 $\mathbf L\mathbf X$，$\widetilde{\mathcal Q}$ 只作用在 $\mathbf Y\mathbf R$。

在 (2) 中以 $\mathbf L'\mathbf X'\mathbf Y'\mathbf R'$ 作为公共 $M$，撇号是同构副本。按前一节的指标，把 $\mathcal C$ 写成 $\mathcal C_{l d p}$，把 $\widetilde{\mathcal C}$ 写成 $\widetilde{\mathcal C}_{d r q}$。先取
$$
 \begin{aligned}
       (V_0)_{r;\,l'd'r',p}&=\delta_{rr'}\overline{\mathcal C_{l'd'p}},\\
       (U_0)_{l;\,l'd'r',q}&=\delta_{ll'}\overline{\widetilde{\mathcal C}_{d'r'q}} .
 \end{aligned}
$$
只在带撇指标上施加投影，
$$
          V=\overline{\widetilde{\mathcal Q}}\,V_0,\qquad
          U=\overline{\mathcal P}\,U_0 .
$$
记 $\chi_E$ 为 $|\chi\rangle\langle\chi|$ 在 $E$ 上的约化，范数取算子范数。则
$$
 \begin{aligned}
       \|V\|&\le \|\chi_R\|\,
                         \|\operatorname{Tr}_R Q_{YR}\|,\\
       \|U\|&\le \|\chi_L\|\,
                         \|\operatorname{Tr}_L P_{LX}\| .
 \end{aligned}                                                       \tag{4}
$$
第一式中，$V^*V$ 在 $r=r'$ 的收缩恰给出投影在 $\mathbf R'$ 上的部分迹，范数为 $\|\operatorname{Tr}_R Q_{YR}\|^2$。再把剩下的 $\mathcal C$ 看成从 $p$ 到 $l'd'$ 的矩阵，矩阵范数平方是 $\|\chi_R\|^2$。另一式同理。

配对的关键等式为
$$
 \begin{aligned}
      \langle V\Psi,U\Xi\rangle
        &=\operatorname{Tr}\big[D^{\otimes2}S_A (D^*)^{\otimes2} S_A\big]
          =\operatorname{Tr}\big[(N N^*)^2\big],\\
      D&=\operatorname{Tr}_{LR}|\phi\rangle\langle\psi|,\qquad
         N_{ac,bd}=D_{ab,cd} .
 \end{aligned}                                                       \tag{5}
$$
此处 $a,c$ 是 $A$ 的行、列，$b,d$ 是 $B$ 的行、列。为说明第一步，把 $M$ 上的两投影合并后对换顺序，
$$
       \sum_m\overline{V_{rm,p}}U_{lm,q}
        =\sum_{d'}(\mathcal P\mathcal C)_{l d' p}
                 \overline{(\widetilde{\mathcal Q}
                                     \widetilde{\mathcal C})_{d'rq}} .
$$
两个向量分别为 $\phi^{\otimes2}$ 和 $S_A\phi^{\otimes2}$。再与 $\bar\Psi_{ldp}\Xi_{drq}$ 求和即得。第二步把迹中的两份 $A$ 交换展开，四因子为
$D_{ab,cd}D_{ef,gh}\overline{D_{eb,gd}}\overline{D_{af,ch}}$，
求和即是重排矩阵的 Schatten 四范数的四次方。这个量为非负实数，$D$ 本身不必自伴。

对任意两份投影 $E_A,F_B$，以它们在 Hilbert–Schmidt 空间中的向量测试 $N$ 的算子范数，
$$
        \operatorname{Tr}\big[(N N^*)^2\big]
             \ \ge\ \frac{|\langle\psi,E_A F_B\phi\rangle|^4}
                      {(\operatorname{rank}E_A\operatorname{rank}F_B)^2}.
                                                                        \tag{6}
$$
因此只要 $\phi$ 与 $\psi$ 的距离小且两投影同时保留大部分 $\psi$，就不必将两副本交换前后的 $AB$ 边缘视为相同。

## 典型谱

现将 (4)–(6) 用于 $\psi^{\otimes n}$，保留 $S_Z$ 表示原来单份的熵。固定 $\epsilon>0$，各组 $Z$ 的典型投影取对应 $n$ 份边缘在
$$
     [\,e^{-n(S_Z+\epsilon)},\ e^{-n(S_Z-\epsilon)}\,]
$$
的谱投影。由独立谱值对数的大数定律，它在 $\psi^{\otimes n}$ 上的概率趋于一，秩至多 $e^{n(S_Z+\epsilon)}$。取
$$
           \chi=(\Pi_L\Pi_R\Pi_X\Pi_Y)\psi^{\otimes n}.
$$
四者作用处互不相交，故 $\|\chi-\psi^{\otimes n}\|\to0$，且
$\|\chi_Z\|\le e^{-n(S_Z-\epsilon)}$ 对 $Z=L,R,X,Y$ 都成立。确实在其余位置施收缩只减小未归一化的边缘。

在 $\chi$ 的 $LX\mid YR$ 分解中，保留 Schmidt 系数平方至少 $e^{-n(S_{LX}+2\epsilon)}$ 的项，取这两侧的配对投影 $P_{LX},Q_{YR}$。两侧熵 $S_{LX}=S_{YR}$ 由纯性相等。所得 $\phi$ 与 $\psi^{\otimes n}$ 的距离仍趋于零。事实上原 $LX$ 的典型空间秩至多 $e^{n(S_{LX}+\epsilon)}$，也保留了 $\chi$ 的 $1-o(1)$ 质量，故至多该秩的最大本征值已保留相同的下界。在这些值中低于新阈值的总质量至多 $e^{-n\epsilon}$。同时
$$
         P_{LX}\le e^{n(S_{LX}+2\epsilon)}\chi_{LX},\qquad
         Q_{YR}\le e^{n(S_{YR}+2\epsilon)}\chi_{YR}.
$$

因而 (4) 给
$$
            \|V\|\le e^{n(-I(R:Y)+4\epsilon)},\qquad
            \|U\|\le e^{n(-I(L:X)+4\epsilon)}.
$$
最后在 (6) 取原来 $A,B$ 的典型投影。它们只用来测试重排矩阵的算子范数，无需与第一组典型投影对易。分子趋于一。把 $U,V$ 除以各自范数后代入 (2)，并用乘法，
$$
     \gamma^n\ge (1-o(1))
       \exp\{ n[-2(S_A+S_B)+I(R:Y)+I(L:X)-12\epsilon]\}.
$$
由纯性与链式分解，
$$
         2(S_A+S_B)-I(R:Y)-I(L:X)
           =2I(A:B)+I(L:Y\mid X)+I(R:X\mid Y).
$$
取 $n$ 次根，再令 $\epsilon$ 趋于零，得到 (1)。乘法步骤将辅助的 $n$ 完全消去，在原来的一次两副本试验就有所得的下界。

## 无限维和几何

若各原子因子可分且熵有限，在 $L,R,A_X,A_Y,B_X,B_Y$ 逐个施趋于恒等的有限秩投影，并将所得向量归一。任意若干因子的并上，未归一边缘受原边缘的同一压缩支配，降序本征值逐项不大于原有值。由于归一化因子趋于一、各组原熵有限，熵级数尾一致可控，故各组熵均收敛。有限维选得的收缩在原空间补零再用 (2) 的等距延拓，允许再加一个空的无限维存储使酉延拓成立。内积误差由向量差控制。于是 (1) 传至此情形。

应用于[真格点逐边熵](edge.md)，取固定有界坐标矩形 $A\Subset W$ 和另一坐标矩形 $Q$，其中 $Q$ 的边不与 $A,W$ 的边重合。取
$$
   B=W^c,\qquad L=(W\setminus A)\cap Q^c,\qquad
   R=(W\setminus A)\cap Q,\qquad
   X=(A\cup B)\cap Q^c,\qquad Y=(A\cup B)\cap Q .
$$
$B_X$ 中加入所有参考及纯化标号。于是除该组外其余因子均是有限点集，熵有限，$B_X$ 的熵由纯性亦有限。$A,B$ 严格分离，$L,Y$ 和 $R,X$ 分别至多在网格顶点相接。用[任意中间条件的 (2)](edge.md#结论)，对支在任一固定原格能带的全部态一致有
$$
                          \gamma\ge e^{-C n^{1-\kappa}},
$$
这里 $1/n$ 为格距。两层的实际酉
$Z=S_A U_{\mathbf L M} V_{\mathbf R M}$
都只用 $W$ 的两副本和同一存储，所有参考不动。若输入算子 $F$ 在第一份物理平面只用 $A\cup Q^c$，且不作用于第二副本和存储，则
$$
       Z F Z^* \ \text{在第一份上仅用 }Q^c,\quad
              \text{在第二份上仅用 }A\cup L ,
$$
还可使用存储。独立的测试辅助不影响该支撑断言。这是原格上的严格位置关系。该重叠下界本身未说明从一个测量态到另一个不同态的转移幅度，也未断言 $Z$ 保持原能带。
