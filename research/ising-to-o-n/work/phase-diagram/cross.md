# Q1　相邻两层的全穿越概率与真实变温

本页全在边长 $L\ge4$ 的三维偶周期立方体，零场，$N\ge3$。不再求转移算子的最优函数。给相邻两层各放相同数量的标签，只改变荷的分配，连标签总数都不变。由此消掉[压缩转移](planecharge.md)式 (10) 中的投影项，也无需对目标温度作磁化率假设。

## 一　有限盒定理

取 $A=L^2$，$z=X+\mathrm iY$，$Z_j=A^{-1}\sum_{x\in j} z_x$ 为第 $j$ 层的复均值。取偶数 $2\le q\le A$。定义
$$
 W=Z_0\overline{Z_1},\qquad
 B=\mathbb E |W|^q,\qquad F=\mathbb E W^q,\qquad
 s=B^{1/q},\qquad D=-\log(F/B).
$$
$F$ 表示零层全正荷、一层全负荷，$B$ 表示两层各有一半正荷和一半负荷。各自展开皆为正权。下文证明
$$
     \boxed{\qquad
          c\,\frac{q^2}{A s}\ \le D\le C\,\frac{q^2}{A s}.
          \qquad}                                                     \tag{1}
$$
常数只依赖 $N$ 及 $\beta$ 所在的正紧区间。不用任何热力学收敛速度。

取 $q=L$，$m=m_*(\beta)$。则 $s\to m^2$，故
$$
 \begin{array}{ll}
     m>0: & c/m^2\le\liminf D\le\limsup D\le C/m^2,\\
     m=0: & D\to\infty .
 \end{array}                                                         \tag{2}
$$
更一般地，$q\to\infty,\ q=o(A)$ 时把 (2) 的 $D$ 换成 $AD/q^2$ 亦成立。

在 $B$ 的配对展开中，令 $\mathcal C$ 为所有标签路径都从一层走到另一层的事件。只限制标签端点，不限制中途反复穿过层面。记 $K$ 为全部格边副本数。则
$$
     \frac FB=\binom q{q/2}\mathbb P_B(\mathcal C),
    \qquad
       \partial_{\log\beta}D=\mathbb E_B K-
                              \mathbb E_B[K\mid\mathcal C].           \tag{3}
$$
于是固定 $a<b$ 且 $m_*(a)>0$，只取 $q=L$，**目标失序当且仅当**
$$
 \boxed{\qquad
     \int_a^b\left(\mathbb E_B K-\mathbb E_B[K\mid\mathcal C]\right)
                \frac{d\beta}{\beta}\longrightarrow+\infty .
           \qquad}                                                    \tag{4}
$$
没有按层数或体积再除，也没有谱隙作分母。只要积分在某一列偶宽有上界就能传递有序。仍须控制这个带符号的差。

## 二　配对与尺度

每层给 $q$ 个有编号标签各自独立地在本层均匀选点，允许重合，赋荷 $+$ 或 $-$ 分别对应 $z,\bar z$。逐边展开指数，逐点作球面配对。每条闭环给 $N$，每条标签路径在两端异号时给 $2$，同号给零。这是复向量 $e_X\pm\mathrm i e_Y$ 的双线性内积。其余权只依赖点度和边副本数。$F$ 只允许 $\mathcal C$。在 $B$ 中可在两层独立均匀地决定哪一半标签为正。给定无色全穿越配对，零层正号集选定后，一层恰有一个正号集可行，故相对权为 $1/\binom q{q/2}$。特别 $K$ 在 $B$ 条件于 $\mathcal C$ 后的分布就是 $F$ 的分布。两配分共有零场分母，幂级数逐项求导得 (3)。

写 $M_j=\mathbb E |Z_0|^{2j}$。层转移半正定，周期相邻层联合核正比于 $T(x,y)T^{L-1}(y,x)$，也是半正定核（第二因子是算子幂的核）。故
$$
              M_{q/2}^2\le B\le M_q .
$$
由[单侧荷源](charge.md)式 (2)，$M_j/j!$ 对数凹，故对 $q/2\le j\le 2q$，
$$
      M_j^{1/j}\le (j!)^{1/j}
         \left(\frac{M_{q/2}}{(q/2)!}\right)^{2/q}\le C s .
$$
在 $M_{q/2}$ 展开中可只取 $X$ 均值的 $q$ 次矩，再只留 $q/2$ 个不同位置各出现两次。其余项由分量展开非负，所留平方乘积由单点条件密度下界至少为 $c^{q/2}$。于是
$$
 M_{q/2}\ge A^{-q}\binom A{q/2}\frac{q!}{2^{q/2}}c^{q/2},
 \qquad As\ge c q .                                                  \tag{5}
$$
以下记 $d\mathbb P_* =|W|^q d\mathbb P/B$。由 Cauchy 不等式、$\mathbb E|W|^{2q}\le M_{2q}$，
$$
 \mathbb P_*(E)\le C_0^q\mathbb P(E)^{1/2},\qquad
 \mathbb E_*|Z_0|^2\le C s .                                        \tag{6}
$$
后式可先用 $\mathbb E_*|Z_0|^{2q}\le M_{2q}^{1/2}(\mathbb E |W|^{2q})^{1/2}/B$，再开 $q$ 次方。

## 三　上界

写 $b_0=\beta A$。若 $b_0 s\le C_1 q$，按[直接纵边](flux.md#三直接纵边的试探)在 $F$ 中取 $q$ 个互异且上下相同的位置，直接得到
$$
       F\ge A^{-2q}(q!)^2\binom Aq c^q
                  \ge(c' q/A)^q .
$$
故 $D\le C q$，足以得 (1) 上界。下设 $b_0s>C_1 q$，$C_1$ 可取充分大。

对相邻层核依[移项证明](flux.md#四有序时平面平均的两组整数幂)拆出 $e^{b_0\Re W}$，余下半正定，因为还乘了半正定的反向长弧核。两层各乘 $|Z|^q$，按 $W,\bar W$ 的两个幂展开，除以 $B$ 得对称非负概率权 $w_{kl}$。写 $n=k+l$。由移项及配对凸性，
$$
 \frac FB\ \ge\ \mathbb E_w
             \prod_{j=1}^{q/2}\frac{(n/2-j+1)_+}{n/2+j},
 \qquad \mathbb E_w(1-\eta)^n=\mathbb E_* e^{-\eta b_0\Re W}.        \tag{7}
$$
这里试探相位的径向因子与用于分母的完全相同，故没有径向变化的代价。

证明
$$
                   \mathbb E_w(1+n)^{-1}\le C/(b_0s).               \tag{8}
$$
只需对 (7) 第二式从 $\eta=0$ 积到 $1/2$，因为左边积分至少为 $(2+2n)^{-1}$ 的期望。在 $\Re W\ge |W|/2$ 上直接积分，贡献至多
$2\mathbb E |W|^{q-1}/(b_0 B)\le2/(b_0s)$。在其余部分记 $Y=|Z_0-Z_1|^2$，有 $Y\ge |W|$，$-\Re W\le Y/4$。由[层差高斯支配](flux.md#四有序时平面平均的两组整数幂)，$\mathbb E e^{b_0Y/4}\le2$。故此部分至多
$$
     \frac{\mathbb E[Y^q e^{b_0Y/8}]}{B}
        \le 2\left(\frac{8q}{e b_0 s}\right)^q\le C/(b_0s)
$$
（末步取 $C_1$ 充分大）。

(7) 的乘积与一的差至多 $C q^2/(1+n)$，逐因子估计即可。因此 $q^2/(b_0s)$ 充分小时，(8) 已给上界。其余情形由 (8)，至少一半权在 $n\ge c b_0s$，增大 $C_1$ 可令此处 $n\ge2q$。在此集合上乘积至少为 $\exp[-C q^2/(b_0s)]$。常数 $1/2$ 可吸收到指数，得一般上界。

## 四　小损失的下界

先给一个粗界。对第零层的所有平面角作虚移 $\mathrm i u$，只影响上下两组层间边。角积分的周期性及绝对值界给
$$
            F/B\le e^{-q u+2\beta A(\cosh u-1)} .
$$
取 $u=c q/A$，得到 $D\ge c q^2/A$。因此下文可假设 $s$ 小于任意固定正常数，由 (5) 还可设 $q/A$ 充分小。

用[局部旋转流](planecharge.md#二小均值上的旋转)第二节的黑点 $S$、$w,T_a,V_{ia},J$，此处写 $Z=Z_0$，$T=(T_1,T_2)$ 为两个散度和。设
$$
  V=\sum_{i\in S,a}(JZ)_a V_{ia},\qquad
  U=\sum_{i\in S,a}Z_a V_{ia},\qquad
  H=JZ\cdot T .
$$
则 $VZ=wJZ$，$UZ=wZ$。相对于 $\mathbb P_*$ 的散度分别为
$$
             \operatorname{div}_* V=H,\qquad
             \operatorname{div}_* U=Z\cdot T+(q+2)w .
$$
这里 $U$ 对 $|Z|^q$ 求导产生 $qw$，另外两维迹产生 $2w$。$V$ 保持径向权。均可直接对非归一化密度分部积分。

一个重要的抵消是
$$
 \begin{aligned}
   \mathbb E_* H^2
        &=-\mathbb E_* VH
          =\mathbb E_*[w Z\cdot T-JZ\cdot VT],\\
   \mathbb E_*[w Z\cdot T]&=-\mathbb E_*[Uw+(q+2)w^2].
 \end{aligned}
$$
每个散度和的各局部项导数有界，所以 $|VT|\le C A|Z|$，$|Uw|\le C|Z|$。由 (5)–(6) 得
$$
                       \mathbb E_* H^2\le C A s .                    \tag{9}
$$
若对 $H^2$ 直接用高阶矩与 Hölder，可能多出 $q$ 因子。

记 $\theta=\arg W$。由[黑点条件集中](planecharge.md)式 (5) 及 (6)，只要 $q/A$ 充分小便有 $\mathbb E_* w\ge c_2>0$。若 $1-F/B<c_2/2$，则 $\mathbb E_*[w\cos(q\theta)]\ge c_2/2$。分部积分给
$$
    q\mathbb E_*[w\cos(q\theta)]
        =-\mathbb E_*[H\sin(q\theta)] .
$$
在零点无需对角函数本身求导，乘回 $|W|^q$ 后就是多项式的虚部。用 (9) 及 $\sin^2(q\theta)\le2(1-\cos(q\theta))$，得到
$$
               D\ \ge\ 1-F/B\ \ge\
                       c\min\{1,q^2/(As)\}.                         \tag{10}
$$

## 五　大损失的下界

以下常数 $K_1$ 选得充分大，设 $t=K_1\sqrt{s}\le1$，否则第四节粗界已足够。由 (6) 的高阶矩证明，
$$
                 \mathbb P_*(|Z|>t)\le (C/K_1^2)^q .
$$
对 $I=\mathbb E_*[\mathbf1_{\{|Z|\le t\}}e^{\mathrm iq\theta}]$ 重做[局部流第三、四节](planecharge.md#三流的复延拓只作用在密度上)。这里说明换律的全部影响。

* 实流 $\Phi_x$ 在第零层保持 $|Z|$，不动第一层，故加权后的密度比仍是该文 (8) 的 $W(u)$，以下写作 $W_{\rm flow}(u)$。直接在实轴得到此等式，再用原比值的全纯延拓即可。
* 好集仍取 $G=\{|Z|\le t,\ w\ge2\kappa,\ |T|\le2At\}$。实轴换元后漏掉的部分在原律下概率至多 $Ce^{-c At^2}$。由 (6)，在新律下至多 $C C_0^q e^{-c At^2/2}\le C e^{-c' At^2}$，因为 (5) 给 $At^2\ge c K_1^2 q$。这一步只把原律用于坏事件。
* 令 $G_1(u)=\mathbb E_*[\mathbf1_G e^{\mathrm iq\theta}W_{\rm flow}(u)]$，则 $e^{\mathrm iqu}G_1(u)-I$ 的实轴误差已如上控制。全纯圆盘上的界为 $2e^{CAt^2}$（对差只取上半盘），虚轴上 $|G_1(\mathrm i v)|\le e^{CAt^2v^2}$。两常数原理与选取 $v$ 完全相同，因为被积相位的模为一。

因此
$$
   F/B\le e^{-c\min(q^2/(At^2),q)}
                       +Ce^{-c'At^2}+(C/K_1^2)^q
         \le C' e^{-c'' q^2/(As)} .
$$
最后常数可依赖选定的 $K_1$，用到 $As\ge c q$。与 (10) 合并，得到 (1) 下界。

## 六　极限

若 $q\to\infty,\ q=o(A)$，则
$$
                          s\longrightarrow m^2 .
$$
先证上界。任一固定平面单位向量 $e$，偶周期立方体上有
$$
   \mathbb E e^{h A e\cdot Z_0}
      \le \exp\{A[p_L(h)-p_L(0)]\} ,
$$
此处 $p_L$ 是**立方体**的每点对数配分。确实写 $Q=T^{1/2}e^{h A e\cdot Z}T^{1/2}$，分子迹 $\operatorname{Tr}(Q T^{L-1})$ 用 Schatten Hölder 控制为 $(\operatorname{Tr}Q^L)^{1/L}(\operatorname{Tr}T^L)^{1-1/L}$。如[大均值估计](planecharge.md#一排除大均值上的试探函数)，由压强右导数及有限方向网，对任意 $t>m$ 得 $\mathbb P(|Z_j|>t)\le C_t e^{-c_t A}$。故 $B\le t^{2q}+2C_t e^{-c_t A}$，给出上界。

反向，整层自旋均值与全盒均值之差的各分量二阶矩由周期红外界至多为
$$
        \frac1{\beta L^3}\sum_{j=1}^{L-1}
               \frac1{2-2\cos(2\pi j/L)}=O_\beta(1/L).
$$
全盒均值趋于半径 $m$ 的均匀球面律，可用[球面分类](../continuity/sphere.md)与红外界比较固定大窗和全盒，亦见[零场宏观环](partition.md)中所用的零场均值极限。若 $m>0$，任意 $0<t<m$ 时两层同时满足 $|Z_j|>t$ 的概率有正下界，给出 $\liminf s\ge t^2$。这证明 (2)。与 (3) 积分即得 (4)。

若体点积二点可和，[固定切面收缩](../continuity/cut.md)在充分大偶立方体给出一致可和界，故 $M_1\le C/A$。由 $M_q\le q! M_1^q$ 及 (5)，$s$ 为 $q/A$ 阶，(1) 给 $D$ 为 $q$ 阶。此时 (4) 的积分在 $q=L$ 上须增长到 $L$ 阶。

这里的判据把所有温度依赖放在同一个正权配对律中。全穿越条件约束的是端点配对，不等于要求每条路径只走相邻层之间的一步。路径内部与闭环的重新加权仍会影响总副本数，单看端点位移给不出 (4) 的上界。
