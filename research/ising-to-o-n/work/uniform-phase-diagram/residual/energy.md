# 轴向键能与无限访问总量的长波

三维有序点，整数 $N\ge2$。写 $\nu_n$ 为原单位球面上的磁化 $mn$ 纯态，$\beta=e^s$，$m>0$，$|n|=1$。记 $S$ 为原自旋，$d=i(\Pi_s)$。对平稳场 $F_x$ 用
$$
     [F]_L(f)= L^{-5/2}\sum_x f(x/L)(F_x-\mathbb E F_x),
                      \qquad f\in C_c^\infty(\mathbb R^3;\mathbb R).
$$
下文给一个[无限路径长波](../../phase-diagram/occupation.md)的补充，用真正的访问次数做条件预测。以下为研究证明，待复核。

## 一　邻边上的任意实轴

对内部单位轴 $a$，记
$$
     E_x(a)=\beta\sum_{j=1}^3(a\cdot S_x)(a\cdot S_{x+\mathbf e_j}).
$$
在 $\nu_n$ 中，
$$
 \boxed{\quad
    [E(a)]_L(f)-\frac{2d}{m}(a\cdot n)
                [(a-(a\cdot n)n)\cdot S]_L(f)
                    \longrightarrow0\qquad\text{于 }L^2 .
       \quad}                                                        \tag{1}
$$
当 $N\ge5$，直接使用[所有有限窗读数](../../longitudinal-zero/local.md#定理)，转动导数由
$\nu_n E_0(a)=c+d(a\cdot n)^2$ 给出，$c=(p'(s)-d)/N$。以下补足低分量的轴向不变部分。[非标量读数](../../continuity/observable.md#定理)已经处理了扣掉稳定子群平均后的全部项。

取 $P$ 为包含 $n$ 的正交投影，维数在 $N=2,3$ 时取一、在 $N=4$ 时取二。置
$$
       x_i=|P S_i|^2,\quad C_{ij}=P S_i\cdot P S_j,\qquad
       B_{ij}=(I-P)S_i\cdot(I-P)S_j .
$$
已知 $[x]_L(f)\to0$ 于二阶均方，分别见[圆周单点](../../continuity/transverse.md#圆周的单点论证)和[偶多项式](../../embedding/association/harmonic.md)。对任一近邻键 $ij$，有
$$
                       [C_{ij}]_L(f),\ [B_{ij}]_L(f)\to0
                          \qquad\text{于 }L^2,                       \tag{2}
$$
这里用键两端同时平移。为证 (2)，把[径向分部积分](../../embedding/association/longitudinal.md#一次径向分部积分)中另一窗的读数改为 $F=C_{ab}$，$ab$ 为键。给定全部半径后两块分别是 Ising 或圆周，场只在第一块且同向非负。在有限图上，$F$ 的条件均值随每个 $x$ 不减，条件于半径时与每个 $C_{ij}$ 的协方差非负，与所有 $B_{ij}$ 的协方差为零。所用的方向不等式及半径 FKG 正是该文第二节的输入。

因而在撤场极限，$i\notin\{a,b\}$ 时，
$$
 \begin{aligned}
    (N+12\beta)\operatorname{Cov}(x_i,F)
       &=\beta\sum_{j\sim i}\operatorname{Cov}\big(
             x_i+(1-x_i)C_{ij}+x_i(1-B_{ij}),F\big).
 \end{aligned}
$$
右侧每一键上的两项分别非负。固定 $0<\epsilon<1$，置
$U=\min(1,(1-x_i)/\epsilon)\,C_{ij}$。如该文 (3)–(4)，
$x_i+(1-x_i)C_{ij}-\epsilon U$ 与 $x_i+\epsilon U$ 同样和 $F$ 协方差非负，故
$$
       |\operatorname{Cov}(U,F)|
                \le C_\beta \epsilon^{-1}\operatorname{Cov}(x_i,F).
$$
对两键各自平移后乘测试求和，先取非负 $f$。被排除的重合只有 $O_f(L^3)$ 项。右边归一后趋零，因 $[x]_L\to0$ 且另一读数由[最大相关界](../../continuity/maximal.md)在同一尺度二阶有界。让 $\epsilon\downarrow0$，由单点绝对连续性有 $U\to C_{ij}$ 于 $L^2$，同一固定窗的最大相关界允许在求和后去截断。把两个键取同一模板即得第一部分。将两块互换，以 $1-x_i$ 为振幅变量，取 $F=B_{ab}$。此时场在另一块，在有限场径向分部时额外项有场强作因子，传到撤场极限为零。条件均值关于 $1-x_i$ 的单调性及条件协方差符号仍成立，故第二部分同理。一般实测试拆成两个光滑非负测试之差。

在 $N=4$ 时，两条横轴各自的键积之差由[非标量定理](../../continuity/observable.md#定理)趋零，因为该差稳定子平均为零且所有转动导数均值为零。$N=3$ 同样如此。结合 (2) 得到磁化轴及每根横轴的键积都没有该阶长波。因此任一 $E(a)$ 的稳定子平均也没有这一项，证毕。

## 二　有限和无限两部分分别没有总长度涨落

在 $G\sim\Pi_s$，用 $n_x^{\rm f},n_x^\infty$ 分别表示有限环与无限线的访问数。则
$$
 \boxed{\quad
           [n^{\rm f}]_L(f),\quad [n^\infty]_L(f)
                     \longrightarrow0\qquad\text{于 }L^2 .
       \quad}                                                        \tag{3}
$$
按[实坐标上色](../ordering/palette.md#读出概率向量)，全部无限线用第一色，有限环独立均匀上色。对一根轴 $a$ 的颜色，在每点将三个正向格边上该色的副本数相加。此读数在 $[\,\cdot\,]_L$ 下的方差与 $[E(a)]_L$ 的方差相差 $O_f(L^{-2})$，用的是第一色选向的原纯态。确实按相应色边强的对数求两次导数，同边多出一次均值，归一后即此误差。局部等式可先在选向场的有限图计算再撤场，也可用该文 (5) 的局部收缩。三个正向边上计数改成点访问数，差为格边重数的离散散度的一半；乘 $f$ 求和后差的二阶范数至多 $C L^{-5/2}L^3/L$，因为局部重数有二阶矩。

取一根横轴，其全部访问都来自有限环，给定 $G$ 的条件均值恰为 $n_x^{\rm f}/N$。由 (1) 和条件 Jensen 得 (3) 第一项。把各色相加再减有限部分得第二项。还得到每一色在**有限环上**的中心化访问读数都趋零，因为该部分的条件上色规则对每色相同。这在改变无限路径的上色概率时仍然成立。

## 三　红图与纵向自旋的精确比例

在[随机维数平稳态](state.md#定理) $Q_{r,m\sqrt{1-r}\,e}$ 下，写 $X_x=e\cdot\sigma_x$，$u_x$ 为环境的红访问数。对 $0\le r<1$，
$$
 \boxed{\quad
       [X]_L(f)+\frac{m}{2d\sqrt{1-r}}\,[u]_L(f)
                          \longrightarrow0\qquad\text{于 }L^2 .
       \quad}                                                        \tag{4}
$$
这不是把第一节的自旋函数逐样本换成边重数，而是要将它们的混合矩也用同一份耦合计算。

取 $k\perp e$，用[整份环境的超平面表示 (3)](state.md#二环境同投影的联合律也已确定)。原纯态的方向及平面内横轴可取
$$
                n=\sqrt{1-r}\,e+\sqrt r\,k,\qquad
                w=\sqrt{1-r}\,k-\sqrt r\,e .
$$
在这一耦合中，$X$ 是原自旋的 $e$ 坐标，红图为 $k$ 色图的全部无限线。将 $u$ 换为整个 $k$ 色图的访问数，中心化误差由第二节趋零。再改用正向边计数，混合一、二阶矩恰由原纯态的 $X,E(k)$ 计算，只有对两个边计数的同边误差。事实上[单轴展开 (2)](expansion.md#只展开一个坐标)允许任意可见测试，对 $k$ 色边强微分不改变 $e$ 坐标的读数。由 (1) 和原纯态的[纵向零振幅](../../continuity/transverse.md)，在计算这些二阶矩时，
$$
    [X]_L=-\sqrt r\,[w\cdot S]_L+o_{L^2}(1),\qquad
    [E(k)]_L=\frac{2d\sqrt{r(1-r)}}m[w\cdot S]_L+o_{L^2}(1).
$$
相加即得 (4)。特别是条件自旋律中纵向磁窗的**热方差**除以 $L^5$ 后在环境平均下趋零，但在两种随机性下的总方差有 $r$ 倍原横向振幅。
