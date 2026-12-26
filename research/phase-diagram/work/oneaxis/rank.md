# 用壳互信息控制预测迹的加权合成

**研究推导，待复核。** [高斯观察](observe.md)还可用于从一个内区看远端时的线性降维。单层 Ising 的加权式无附加条件。对两层分别使用一次时，信息量**相乘**。在固定模长的两张圆周图上提出一项单层条件，给出该条件成立时的估计；本页没有证明该条件。

## 单层符号

有限零场 Ising 铁磁图。在点集 $D$ 上记 $X=(\sigma_i)_{i\in D}$，$G=\mathbb E X X^{\mathsf T}$，$Y$ 为任意记录。置
$$
       a_i=\mathbb E|\mathbb E[X_i\mid Y]|^2,\qquad I=I(X;Y).
$$
对任意非负实权 $w$ 有
$$
 \boxed{\quad
    \left(\sum_{i\in D} w_i a_i\right)^2
                    \le 4 I\sum_{i,j\in D} w_i w_j G_{ij}^2.
       \quad}                                                       \tag{1}
$$
令 $W=\operatorname{diag}(w)$，观察
$V_s=s W^{1/2}X+B_s$，其中 $B$ 是独立标准布朗运动。按[两种先验的预测平方公式](observe.md#固定图)，
$$
  2\partial_s I(V_s;Y)=
           \mathbb E|\mathbb E(W^{1/2}X\mid V_s,Y)|^2
                  -\mathbb E|\mathbb E(W^{1/2}X\mid V_s)|^2.
$$
第一项不小于 $\sum_i w_i a_i$。第二项在零处为零，导数等于
$\sum_{ij}w_iw_j\mathbb E[\operatorname{Cov}(X_i,X_j\mid V_s)^2]$。
给定 $V_s$ 后只增加实的符号场，故由 [Ding、Song、Sun 推论 1.3](https://arxiv.org/abs/2107.09243) 及正关联，该导数至多为 (1) 右侧的二次型。积分到 $s$ 并用数据处理，得到
$$
         2I\ge s\, w\cdot a
                        -\frac{s^2}2\sum_{ij}w_i w_j G_{ij}^2 .
$$
对 $s$ 优化得到 (1)。

## 两层相乘

设 $C_A,C_B$ 为逐项非负、对称半正定矩阵，$a,b$ 为两张预测平方表，满足
$$
     (w\cdot a)^2\le C I_A\, w^{\mathsf T} C_A w,\qquad
     (w\cdot b)^2\le C I_B\, w^{\mathsf T} C_B w
                 \quad\text{对每张非负表 }w .
$$
则
$$
    \boxed{\quad
       a\cdot b\le C\sqrt{I_A I_B}\,
              \|C_A^{1/2}C_B^{1/2}\|_{\rm op}
           \le C\sqrt{I_A I_B\,\operatorname{Tr}(C_A C_B)}.
         \quad}                                                     \tag{2}
$$
事实上在第一式取 $w=b$。在第二式取 $w=C_A b\ge0$，给
$$
       (b^{\mathsf T}C_A b)^2
           \le C I_B\, b^{\mathsf T}C_A C_B C_A b
           \le C I_B\|C_A^{1/2}C_B^{1/2}\|_{\rm op}^2
                                           b^{\mathsf T}C_A b .
$$
约去公共因子即得。零值直接成立。单层 (1) 中 $C_A=G_A^{\circ2}$ 是逐项平方，另一层同理。

例如在[绝对值记录下的两色符号](../centerstep/shell.md#固定半径表)上，给定记录后两层独立，$X^A_i X^B_i$ 在读取两层各自外侧符号后的预测平方恰为 $a_i b_i$。两层符号的联合互信息是 $I_A+I_B$。一般不能把 (2) 中的 $I_A I_B$ 换成这个和。取 $d\times d$ 个点，第一层每行共用一个公平符号，第二层每列共用一个公平符号，两组独立。分别读出全部行、列符号即可预测整个乘积表。这时 $a\cdot b=d^2$，$G_A\circ G_B$ 是单位阵，$I_A+I_B=2d\log2$。同一现象也可在先固定 $d$ 后令各行、列内部 Ising 强度趋于无穷时出现。

## 单层圆周所缺的估计

对于任意有限铁磁圆周图，记 $X_i=\cos\theta_i$，$Y_i=\sin\theta_i$，$G=\mathbb E XX^{\mathsf T}$。保留全图，权支在 $D$。仍取 $V_s=s W^{1/2}X+B_s$，置
$$
    F(s)=\mathbb E|W^{1/2}\mathbb E[X\mid V_s]|^2.
$$
若存在与图无关的 $C$ 使得
$$
            F(s)\le C s\sum_{ij}w_iw_j G_{ij}^2,                    \tag{3}
$$
则 (1) 及 (2) 在圆周图上也成立，常数允许固定倍数。复相位先拆成两根实轴即可。对给定模长的两张角图，内区 $Q_R$ 和 $Q_{3R}^c$ 的各层互信息至多 $C_\beta R$。事实上在[最后一个圆周](../../../ising-to-o-n/work/ising-ii/prism/joint.md#最后一个圆周)中只用自由子图的扭转比较，在两个集合之间保留固定比例的厚度，线性角剖面代价为 $O_\beta(R)$。整图已是圆周，无需控制任何其它记录的密度比。由这个相对于乘积律的上界及熵分解即得互信息界。对 (2) 用此输入，若 (3) 成立，圆周乘积的远端预测平方和便至多
$$
           C_\beta R \left(\sum_{i,j\in Q_R}
                               G_A(i,j)^2 G_B(i,j)^2\right)^{1/2}.
$$

为看清 (3) 与 (1) 的差别，记 $m=\mathbb E[X\mid V_s]$，
$K=\mathbb E[YY^{\mathsf T}\mid V_s]$，$C=\operatorname{Cov}(X\mid V_s)$。有
$$
              F(s)=s\,\mathbb E\operatorname{Tr}(W C W K),\qquad
              F'(s)=\mathbb E\operatorname{Tr}(W C W C).
$$
对首式，在给定读数的圆周图中整体转动，$\dot Y=X,\ \dot X=-Y$。由观察似然可得
$$
     m_i=\sum_j \sqrt{w_j} (V_s)_j K_{ij}
                     -s\sum_j w_j\mathbb E[X_jY_iY_j\mid V_s].
$$
乘 $w_i m_i$ 求和平均，对 $(V_s)_j$ 以混合高斯密度分部。命中 $m_i$ 时产生 $\sqrt{w_j} C_{ij}$，命中 $K_{ij}$ 与密度偏移时的两项之和恰抵消末项。第二式用预测平方公式。按[实配对路](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)有 $|C_{ij}|\le K_{ij}$，但这条逐项上界本身没有给出 (3)。尤其不把 $K-C$ 逐个读数当作半正定矩阵。

另有一个充分条件不涉及高斯观察。对同律独立副本 $X'$，若
$$
     \mathbb E_{X'}\log \mathbb E_X
             \exp(\lambda X^{\mathsf T} W X')
         \le C\lambda^2\operatorname{Tr}(W G W G) \qquad(\lambda\ge0), \tag{4}
$$
则给定 $Y$ 对 $X$ 作熵变分，再按 $X'\mid Y$ 对对数矩母函数作 Jensen，即有
$$
  \lambda w\cdot a-I\le
       \mathbb E_Y\log\mathbb E_X
           \exp(\lambda X^{\mathsf T}W\mathbb E[X'\mid Y])
       \le C\lambda^2\operatorname{Tr}(W G W G).
$$
这里右式内的 $X$ 独立取样，$(X',Y)$ 按原联合律。优化即得所需的 (1)。也可用整张复相位表的实内积直接提出 (4)。

## 真实模长下的二次迹

取三维偶周期零场球面图 $\mu_L$，体积 $V=L^3$，固定 $N\ge5$。用[两张平面](free.md)的记录 $D,x$。给定记录后，两张铁磁圆周图独立。记
$$
    H_A(i,j)=\mathbb E[\cos(\theta_i-\theta_j)\mid D,x],
     \qquad H=H_A\circ H_B,\qquad
     g_L(i,j)=\mu_L(s_i\cdot s_j),
$$
其中 $H_B$ 用第二张图的角 $\phi$，$\circ$ 是逐项乘积。于是 $H$ 是复相位 $e^{\mathrm i(\theta_i-\phi_i)}$ 的条件协方差。无须 (3) 或 (4) 就有
$$
     \mu_L H_{ij}\le Cg_L(i,j)^2,\qquad
     \mu_L H_{ij}^4\le Cg_L(i,j)^4,\qquad
     \mu_L H_{ij}^2\le Cg_L(i,j)^{8/3}.                              \tag{5}
$$

对 $k=1,2$，由[整数电荷下界](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)，$H_{ij}^{k^2}$ 至多是两层中各自 $k$ 倍荷二点的乘积。在每个平面内固定两根正交轴，用第一轴的单位分量表示一次实谐波，用两根轴的单位分量之积的两倍表示二次正弦谐波。圆周整体旋转给出，$k$ 倍荷二点等于所选实谐波二点的两倍。因此只须估计 $i,j$ 两点相同的 $2k$ 个互异实坐标的单项式二点，先在两个平面各除去模长的 $k$ 次方。由[模长比较](free.md#不带模长的谐波)补回分母，常数只依赖 $N,\beta$。两点相同时直接用一。

未归一化单项式二点是 $\mu_L(z_i^{2k}\bar z_j^{2k})$ 的 $1/[2^{2k}(2k)!]$ 倍，$z$ 是任意两个正交坐标合成的复数。可在实配对展开中保留两端外腿。单项式只留下每一色外腿从一端配到另一端的唯一匹配。对 $z,\bar z$，同端配对为零，跨端配对每对贡献二，$(2k)!$ 个匹配的内部权由外腿置换相同。再用[整倍复制 (1)](../centerstep/repeat.md#有限图的标签)取两枚标签、$q=2k$ 即得前两式。最后一式对一、四次矩作 Hölder。

设 $m_*(\beta)=0$。取任何周期局部极限，由遍历分解和磁化为零，块平均的二阶矩趋于零。周期红外界于是给边长 $R$ 的块平均二阶矩至多 $C/R$，因为非零频部分有此上界，有限体积零频贡献先由更大固定块控制再令其趋于无穷。按[块平均到点态](../../../ising-to-o-n/work/continuity/maximal.md#从大盒方差到两块)得到 $\limsup_L g_L(0,j)\le C/(1+|j|)$。故对固定边长不超过 $2R$ 的立方块 $Q$，以 $H_Q$ 表示主子阵，
$$
         \limsup_L\mu_L\operatorname{Tr}H_Q^2
                       \le C |Q| R^{1/3}.                            \tag{6}
$$
这一步先在原有限图对条件相关取 (5)，无需假定给定无限模长表的角 Gibbs 态唯一。

## 条件谱尾结论

若单层圆周的 (1) 成立，例如有 (3) 或 (4)，则
$$
   \limsup_{L\to\infty} V^{-1}\mu_L
             \operatorname{Tr}(H\mathbf1_{H>k})\le C k^{-1/2}
                             \qquad(k\ge1).                          \tag{7}
$$

固定 $R$，把周期盒划成各边长在 $R$ 到 $2R$ 的长方块，分成有界多类，每类中各块向外扩 $4R$ 后仍不相邻。可对每方向先均分为整段，再按扩块冲突图的有界度贪心着色。以下取 $L$ 充分大。给定模长表，令 $P$ 为 $H$ 在 $(k,\infty)$ 上的谱投影。用正定性和类数有限，有 $H\preceq C\bigoplus_c H_c$，其中 $H_c$ 为各类主子阵。

在同类中读出各扩块并集外的两层相位，写 $H_c=D_c+M_c$ 为所余条件协方差的平均与条件均值的 Gram 矩阵之和。由空间 Markov 性，$D_c$ 按原块分块对角，且各对角块均不超过对应 $H_Q$。记录对各块给出的信息不超过读取该扩块外的全部相位。由上面的跨壳界、(2) 及两层独立性，
$$
     \sum_c\operatorname{Tr} D_c^2\le S,\qquad
     \sum_c\operatorname{Tr} M_c\le C R\sum_Q\sqrt{\operatorname{Tr}H_Q^2},
          \qquad S=\sum_Q\operatorname{Tr}H_Q^2 .
$$
因此 $T=\operatorname{Tr}(PH)$ 满足
$$
       T\le C\sqrt{(T/k)S}
                  + C R\sqrt{(V/R^3)S},
$$
其中第一项用 $\operatorname{rank}P\le T/k$。吸收第一项的一半并取平均，由 (6) 得
$$
    \limsup_L V^{-1}\mu_L T
         \le C\big(R^{1/3}/k+R^{-1/3}\big).
$$
取 $R=\lceil k^{3/2}\rceil$ 即得 (7)。如果能将 (6) 的 $1/3$ 换成 $0<\xi<1/3$，则 (7) 的衰减次幂可换成 $(1-\xi)/(1+\xi)>1/2$。以上谱尾只针对零场原始模长律。改变模长律时，单靠每点相对熵小还不能直接引用 (6) 或 (7)。

## 改变模长记录律时

令 $\mathcal R=(D,x)$，先按任意 $\lambda$ 取记录，再按 $\mu$ 的条件律补齐两层相位，所得全图律为 $\nu$。令
$$
  \limsup_L V^{-1}D(\lambda\Vert\mu_{\mathcal R})\le d,\qquad
  0\le d\le1,\qquad
  \alpha=(2a+e)/3>0.25241
$$
其中 $a,e$ 取[相位预测](free.md)中充分接近端点的值。记
$U_i=\exp(\mathrm i(\theta_i-\phi_i))$。有以下两种估计，不需要单层圆周的 (1)。
$$
 \begin{aligned}
     \limsup_L V^{-1}\mathbb E_\lambda
                      \sum_Q\operatorname{Tr}H_Q^2
          &\le C R^3(d+R^{-3})^{2\alpha},                           \tag{8}\\
     \limsup_L V^{-1}\mathbb E_\lambda
                       \operatorname{Tr}(H\mathbf1_{H>k})
          &\le C\big(d^\alpha+k^{-\alpha/(1-\alpha)}\big).
                                                                       \tag{9}
 \end{aligned}
$$
第一式按上节的长方块分割。第二式对 $k\ge1$，也对任意周期长方体极限成立。

先证 (8)。令 $P$ 是各块平均的正交投影，秩至多 $C V/R^3$。用[低秩投影的熵估计 (2)](../response/entropy.md#任意低秩投影)于 $\Re U,\Re U^2$，允许的齐次体压强见[去模长 (2)](free.md#不带模长的谐波)。这两种有界单点读数都可直接用于实场棋盘，零模长处任取有界定义。对虚部作整体旋转。故
$$
        \limsup_L V^{-1}\nu|P U^l|^2
                      \le C(d+R^{-3})^{2a_l},
                   \qquad a_1=a,\quad a_2=e ,
$$
其中幂按各坐标取。由整数电荷下界及条件角独立性，
$$
     \mathbb E_\lambda \sum_Q\sum_{i,j\in Q} H_{ij}^{l^2}
                    \le C R^3\,\nu |P U^l|^2 .
$$
对 $l=1,2$ 作 Hölder 即得 (8)。

证 (9) 时可直接加一个高斯观察。保留 $\nu$，给定 $\mathcal R$ 选 $P=\mathbf1_{H>k}$，记 $T=\operatorname{Tr}(PH)$。以独立标准复高斯向量 $Z$ 定义
$$
                Y=k^{-1/2}P U+Z ,
        \qquad \widehat U=\mathbb E[U\mid\mathcal R,Y].
$$
每个复数的实虚部各有方差 $1/2$。相对于 $\mu$ 与独立标准复高斯表的乘积律，带观察的联合相对熵为
$D(\lambda\Vert\mu_{\mathcal R})+\mathbb E_\lambda T/k$，由给定全图后高斯均值平移的熵得到。将参考高斯表换成 $Y$ 的边缘只会减小这个熵。另一方面，给定 $\mathcal R$，有
$$
    \mathbb E |P Y|^2=T/k+\operatorname{rank}P\le 2T/k,\qquad
    \Re\mathbb E\langle\widehat U,PY\rangle=T/\sqrt k.
$$
故条件下 $\mathbb E|\widehat U|^2\ge T/2$。这里均值为零，第二式只用条件投影和塔式。对 $\widehat U$ 的实虚部各用一次[允许额外记录的相位预测 (1)](free.md)，得到
$$
             h\le C(d+h/k)^\alpha,\qquad
             h=\limsup_L V^{-1}\mathbb E_\lambda T .
$$
若总预算超过一，用 $h\le1$。分 $h/k\le d$ 及其余情形即得 (9)。

真正普通记录有更强的[钉扎壳面估计 (4)](../centerstep/horizon.md#高谱尾)，它将 (6) 与全对齐扭转合并，给出的衰减幂超过 $0.602$。相比之下 (9) 的 $k$ 幂只略大于 $0.337$。这里的损失源于预测平方指数 $\alpha$，在 $k=d^{-2/3}$ 尺度两式仍未给出改变记录律后的 $o(d^{1/3})$。
