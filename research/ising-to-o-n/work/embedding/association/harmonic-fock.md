# 磁场高斯时二荷生成空间中的 Fock 分解

沿用[含二荷向量的实时间表示](harmonic-sector.md)，另假设该子列的磁场矩为高斯。这里的磁场可以是广义自由场，不要求无质量单粒子谱。取两个实磁分量 $\Phi$，$Jf=\Phi(f)\Omega$，对复的双分量 Schwartz 测试按复线性约定。记
$$
     \mathfrak h=\overline{\{Jf\}},\qquad
     \mathscr D_r=\operatorname{span}
        \{\Phi(f_1)\cdots\Phi(f_l)u:0\le l\le r,\
                 u=\Omega\text{ 或 }U_\pm(g)\Omega\},
$$
$\mathscr H_r=\overline{\mathscr D_r}$，$\mathscr H_{\rm fin}=\bigcup_r\mathscr H_r$。乘积测试的线性包在每种右词的联合 Schwartz 测试中稠密，故这些子空间的并稠密于该页的反射空间 $\mathscr H$。

## 结论

存在 Hilbert 空间 $\mathscr L$ 及酉等价
$$
     \boxed{\qquad
        \mathscr H\simeq\mathcal F_{\rm s}(\mathfrak h)\otimes\mathscr L,
           \qquad
        \Phi(f)=\big(a^\dagger(Jf)+a(J\bar f)\big)\otimes1.
     \qquad}                                                        \tag{1}
$$
算符等式先在上述有限层稠密域成立。$a$ 对其参数共轭线性。真空对应 Fock 真空乘 $\mathscr L$ 中一个单位向量。庞加莱群和内部 $O(2)$ 的作用均是磁单粒子作用的二次量子化乘 $\mathscr L$ 上的另一个表示。并且
$$
       \boxed{\qquad
           \mathscr H_r\subseteq
                    \bigoplus_{j=0}^{r+2}\mathfrak h^{\odot j}
                                                \otimes\mathscr L .
       \qquad}                                                       \tag{2}
$$
即 $U_\pm(g)\Omega$ 至多含两个磁粒子。$\mathscr L$ 是被所有磁湮灭算符消去的空间，允许其中有非真空能量，不能将它视为庞加莱不变向量空间。这里没有证明 $\mathscr L$ 一维。

## 实时间磁配对展开

先考虑每端至多一枚二荷、内部为任意多磁端的有序矩。设实际二荷标签合计绝对荷为 $d\in\{0,2,4\}$。由[有限磁阶 (1)](harmonic-chaos.md#结论)，其欧氏展开可写成所有普通磁端部分配对之和，每项乘积包括以下两部分。

* 每一对的真空磁二点函数。
* 全部二荷端连同余下未配对的普通端作磁 Wick 排序的矩，仅对磁端排序。

未配对的普通端超过 $d$ 时此项为零。对每种实分量同样成立。相同展开在实时间 Wightman 分布中成立，各真空二点依词的次序取值，未配对部分也保留原来次序。为说明这点，在欧氏各相邻时间隙实部正的域中，每个抽出子词的相邻时间隙是原来若干时间隙的和，端点条件保持。故由[时间延拓](harmonic-chain.md#高荷在两端时的复时间界)及全纯唯一性，有限展开与全部消失项都延拓到该域。向实时间取边界时，每个项是**不交自变量组上分布的张量积**，不同配对及余词之间没有公用的点变量。由[正谱边界公式 (3)](harmonic-sector.md#温和边界与能量)可按任意正深度同时送到边界。故没有在相同点上相乘奇异分布的操作。

## 对易关系从纯磁空间扩展到全部右词

对实测试 $f,g$ 定义
$$
   B=[\Phi(f),\Phi(g)]-
             \langle\Omega,[\Phi(f),\Phi(g)]\Omega\rangle\,1 .
$$
在共同代数域 $\mathscr D=\bigcup_r\mathscr D_r$ 上，任意矩阵元内出现一份 $B$ 时，先按上节展开。若这两个相邻普通槽有一个与该对以外的端相配，交换两槽不改变该配对所乘的有序二点，未配对部分的相对位置也不变。按端头名字一一对应，两次序相消。若两槽彼此配对，则恰与减去的常数相消。因此剩余项中两槽必须都未配对。该论证可对互不相交的若干相邻对同时做，即使有配对跨过其它相邻对也成立。

所以三个 $B$ 的乘积在 $\mathscr D$ 上矩阵元全零，因为至少需要六根未配磁腿。$\mathscr D$ 稠密且不变，故 $B^3=0$。又 $B$ 在该域反对称，先由
$\|B^2u\|^2=\langle u,B^4u\rangle=0$，再得 $\|Bu\|=0$。对复测试按双线性延拓，有
$$
        [\Phi(f),\Phi(g)]=
            \big(\langle J\bar f,Jg\rangle-
                     \langle J\bar g,Jf\rangle\big)1
                             \quad\text{在 }\mathscr D\text{ 上}.    \tag{3}
$$
仅凭纯磁真空矩是高斯，本来不能把此式传给未必由磁场循环生成的部分。

## 单粒子范数控制

对实测试 $f$，置 $\sigma=\|Jf\|$。给定 $u\in\mathscr D_r$，实矩
$m_n=\langle u,\Phi(f)^n u\rangle$ 满足
$$
       \sum_{n\ge0}\frac{m_n z^n}{n!}
                   = e^{\sigma^2 z^2/2} P_{u,f}(z),
               \qquad \deg P_{u,f}\le 2r+4 .                        \tag{4}
$$
先作形式级数。在连续的 $n$ 个 $f$ 槽中，只有至多 $2r$ 个能与两端已有的普通槽相配，另至多四个能留作未配，其余槽都彼此配对。若有 $l$ 个 $f$ 槽未在这段内配对，选出它们有 $\binom nl$ 种方法，合计剩余矩阵元不依赖这些槽在同一段中的具体编号。抽去段内的普通配对即给 (4)。特别右边整，且 $P_{u,f}(0)=\|u\|^2$。

该级数在 $z={\rm i}t$ 处模至多 $\|u\|^2$。例如对 $\Phi(f)$ 的闭包用[加倍空间的自伴延拓](harmonic-limit.md#联合复时间延拓)，在对角嵌入的 $u$ 上全部幂矩不变。由 (4) 偶数矩的整级数及非负性，谱测度有全部指数矩，故可在谱积分内求和。$\sigma=0$ 时 $P$ 在虚轴有界，只能为常数。$\sigma>0$ 时在 $|t|\le1$ 上
$|P_{u,f}({\rm i} t/\sigma)|\le e^{1/2}\|u\|^2$。对固定次数的多项式取系数界，再读二阶矩，得
$$
        \|\Phi(f)u\|\le C_r \|Jf\|\,\|u\|
                           \qquad(f\text{ 实},\ u\in\mathscr D_r).
$$
复分解后有
$$
        \|\Phi(f)u\|\le C_r(\|Jf\|+\|J\bar f\|)\|u\|.                 \tag{5}
$$
可逐层延拓为 $\mathscr H_r\to\mathscr H_{r+1}$ 的有界算子，各层一致。所有固定长度的代数域关系与伴随配对仍在 $\mathscr H_{\rm fin}$ 上成立。

## 分开频率

取 $f$ 的频率支撑只在使 $J\bar f=0$ 的严格正能量侧，定义
$$
            a^\dagger(J f)=\Phi(f),\qquad a(Jf)=\Phi(\bar f).
$$
由 (5) 只依赖单粒子向量。此类 $J f$ 在 $\mathfrak h$ 中稠密，因单场真空谱在原点无原子，见[唯一时间不变向量](harmonic-limit.md#反射空间与谱)和磁场居中。具体可在时间频率上平滑截去零附近，再取正负两半；在单粒子范数中截去部分趋零。用 (5) 逐层延拓到全部 $e\in\mathfrak h$，得到
$$
  \Phi(f)=a^\dagger(J f)+a(J\bar f),\qquad
    [a(e),a^\dagger(e')]=\langle e,e'\rangle,\quad
    [a(e),a(e')]=[a^\dagger(e),a^\dagger(e')]=0 .                    \tag{6}
$$
对易关系用 (3)。此处用 (5) 同时控制测试与共轭的单粒子范数，因而没有给频率零处另留下一个算符分布。

对 $u\in\mathscr D_r$ 及任意 $r+3$ 个单粒子向量，
$$
                        a(e_1)\cdots a(e_{r+3})u=0 .                  \tag{7}
$$
先用上述严格单侧频率测试。取左侧范数平方，中间连续 $r+3$ 个产生槽在左、同样多的湮灭槽在右，因真空湮灭关系，它们之间所有真空配对都为零。两端原有的普通槽至多 $2r$ 个，故尚需至少六个未配对的槽，矛盾。用 (5) 和稠密性得所有参数的 (7)，并可将 $u$ 放大到 $\mathscr H_r$。

## 实现张量积分解

令 $\mathscr L_0$ 为 $\mathscr H_{\rm fin}$ 中所有湮灭算符共同的核，$\mathscr L$ 为其闭包。由 (6)，把 Fock 空间有限粒子向量乘 $\mathscr L_0$ 的代数张量积映到 $\mathscr H$，即将每串产生算符施于相应的 $\mathscr L_0$ 向量。交换到真空的标准内积计算给出等距性，得到闭像。

为证满射，设 $u\in\mathscr H_r$ 被任意 $n+1$ 个湮灭算符的积消去。对单粒子空间的正交归一基，取有限子集 $I$，构造
$$
   u_{n,I}=\frac1{n!}\sum_{i_1,\ldots,i_n\in I}
       a^\dagger(e_{i_1})\cdots a^\dagger(e_{i_n})
                      a(e_{i_n})\cdots a(e_{i_1})u .
$$
内侧的系数向量在 $\mathscr L_0$ 中。按 (6) 及伴随关系，这正是 $u$ 在相应有限模的 $n$ 粒子空间乘 $\mathscr L$ 上的正交投影。增加 $I$ 使其并穷尽基，投影强收敛到 $u_n$，且 $u_n\in\mathscr H_{r+2n}$。有限个基模的任一串 $n$ 个湮灭作用于 $u-u_{n,I}$ 为零，只要 $I$ 包含所用基模。由逐层连续性，$u-u_n$ 被任意 $n$ 个湮灭消去。对 $n$ 递降到零，便知原向量只在第零至第 $n$ 层。用 (7) 取 $n=r+2$，得 (2) 及满射。相同投影计算或直接交换一个算符给出 (1) 中的算符对应；逐层极限可在固定扩大后的 $\mathscr H_{r'}$ 内完成。

各群作用保持 $\mathscr H_r$，由 (6)、磁场协变性与正能谱，产生和湮灭分别按单粒子酉作用变换。对 $J\bar f=0$ 的测试，变换后仍满足这个条件，故即使使用时间频率切分，协变性也不依赖于所选时间轴。于是 $\mathscr L$ 不变，群的张量积分解随之成立。
