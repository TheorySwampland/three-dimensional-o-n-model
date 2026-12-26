# 以任意整数荷的实配对试验柱曲率损失

**有限图推导，待复核。** 在[转动恒等式](../../../ising-to-o-n/work/xy-cft/pressure/fractional.md#一对位置的损失)中可留任意多的正负腿。将场分成标签，再用[任意荷的流协方差支配 (2)](../../../ising-to-o-n/work/xy-cft/charge/domination.md#模长协方差及整值读数)，可把一枚磁端接到同向场时的曲率代价降至 $1/4$，同时得到任意角速度表的矩阵式。各次试验允许在前次留下的真实余图上选点。

## 两份路表的顺序

有限铁磁 XY，非负纵场 $h=\sum_a h^a$。允许预给逐点振幅，读数、相互作用与场都含振幅。记
$$
           G_{ij}=\langle z_i\bar z_j\rangle_h,\qquad
           K_{ij}=\langle Y_iY_j\rangle_h,\qquad m_i=\langle z_i\rangle_h .
$$
$P$ 是 $k$ 枚有编号的复腿，位置 $x_i$，符号 $\sigma_i=\pm1$。$C(P)=\langle z^P\rangle_h>0$。同址异号也保留两个振幅。按实分量配对，正负互配内积二，同号互配为零，任一复腿接到场内积一。故可在这份正权中按 $C(P)$ 归一，抽出全部含显式标签的路。这样一条路或连一对异号腿，或连一枚腿和一枚场端。记余振幅为 $p$，共计 $N$ 枚显式腿实际接到场，记
$$
     B_a=\sum_{i:\ i\text{ 接到 }h^a}\sigma_i,\qquad
                          \sum_a B_a=\sum_i\sigma_i .
$$
对这份概率用 $\mathbb E_P$。另在原图取[横向实际路](../../../ising-to-o-n/work/xy-cft/arm/pairing.md) $\mu_{ab}=\mu_{h^a h^b,h}$，质量 $K(h^a,h^b)$。对该路以 $q$ 表余振幅，$T_x$ 为在点 $x$ 的实际时间。上标 $p,q$ 均表示把相应振幅也乘入每枚读数。

两份路可在同一张配对表中分开选出。横向两标记必须**直接互配**，$P$ 中各腿的配偶保留原规则。先抽哪一组均可，真实时间按每个接合的绝对份额扣除，见[多桥的实际时间](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)。因此
$$
 \boxed{\quad
     D_{ab}:=K(h^a,h^b)-\mathbb E_P K^p(h^a,h^b)
       =\int\left(1-\frac{C^q(P)}{C(P)}\right)d\mu_{ab}\ge0 .
 \quad}                                                              \tag{1}
$$
最后一步用 Ginibre。固定某一份 $p$，无需假设横向核随内边单调。切开 $x$ 的一个接合还有
$$
 \frac12\int T_x C^q(P)\,d\mu_{hh,h}
       \ \le\ C(P+2x),\qquad
  \text{若全部 }\sigma_i=+1\text{ 则相等}.                            \tag{2}
$$
这里 $2x$ 是两枚新正腿。由[一枚标点 (2)](../../../ising-to-o-n/work/xy-cft/pressure/marked.md#保留被选格点)的接合公式，左侧恰限制新腿各自接到场。全正时限制自动满足。

## 总损失

令 $X_h=\sum h_i X_i$。则
$$
 \boxed{\quad
        \sum_{a,b}D_{ab}=\mathbb E_P N
                 -\frac{\operatorname{Cov}_h(X_h,z^P)}{C(P)}
              =\mathbb E_P N-\left.\frac{d}{dt}\log C_{th}(P)\right|_{t=1}
              \le\mathbb E_P N\le k .
 \quad}                                                              \tag{3}
$$
直接看同一配对表中场腿总数。其均值为对数配分在 $h\mapsto th$ 下的一次导数。插入后，已读部分使用 $N$ 枚场腿，余表的条件均值为 $\sum h_i m_i^p=K^p(h,h)$。无插入时为 $K(h,h)$。相减即得 (3)，末步由 Ginibre。特别 $P=x-y$ 时，接场概率为 $\langle z_x z_y\rangle_h/G_{xy}$，一旦接场恰用两腿，恢复单个中性磁对的公式。若只有两组标签 $u,v$，仅由 (3) 已有 $D_{uv}\le\mathbb E_P N/2$。

## 标签间的损失

记 $\mathcal L$ 为原图在标签位置的角曲率矩阵，即
$\phi^\top\mathcal L\phi=\sum_{a<b} K(h^a,h^b)(\phi_a-\phi_b)^2$。有
$$
 \boxed{\quad
      0\preceq \mathcal L-\mathbb E_P\mathcal L^p
                         \preceq \operatorname{Cov}_P(B).
 \quad}                                                              \tag{4}
$$
左边由 (1) 或[相位单调性 (2)](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)。右边只须把各标签转过角 $t\phi_a$。令 $Z_P(t)$ 是含显式标签、未除配分的积分，而 $Z^p(t)$ 是余图无插入配分。逐条读完这些显式腿，有
$$
        \frac{Z_P(t)}{Z_P(0)}
             =\mathbb E_P\left[
                  e^{\mathrm i t B\cdot\phi}
                    \frac{Z^p(t)}{Z^p(0)}\right].
$$
各路只在接到场端时带相位，其余未读路仍在余图内归一。余图比值在零处的一次导数为零，所以左边模长的负对数二阶导数等于
$\operatorname{Var}_P(B\cdot\phi)+\mathbb E_P[\phi^\top\mathcal L^p\phi]$。由任意荷特征函数支配，这个数至少为 $\phi^\top\mathcal L\phi$。

* $P=x$ 时 $B$ 是一枚位置标签，分布为 $\pi_a=K(x,h^a)/m_x$。若 $h=u+v$，则
$$
             T-\mathbb E_x T^p=D_{uv}\le\pi_u\pi_v\le1/4.            \tag{5}
$$
* $P=2x$ 时，令 $\pi$ 为其中一枚正腿接到各标签的分布。两次标签读数的协方差为非正二次型，故
$\operatorname{Cov}_{2x}(B)\preceq 2(\operatorname{diag}\pi-\pi\pi^\top)$。确实两标签的联合矩阵由[两端分配](../../../ising-to-o-n/work/xy-cft/arm/pairing.md#两端分配)的 $B_x(h^a,h^b)$ 除以 $C(2x)$ 给出，非负且至多一个正方向。它在与 $\pi$ 正交的向量上非正，对任意测试扣掉 $\pi$ 均值即可。因此此时 $D_{uv}\le1/2$。
* 对一般 $P$，(4) 还保留了正负场端分配的抵消。未证明任意多同号标签的落点两两负关联。

## 可适应的单腿试验

在同一有限柱上，每次看过当前余振幅后，自行选一点 $x$。按**当前**的 $m_x$ 归一抽一条真实 $x$ 至 $h$ 的路并扣除实际时间，若 $m_x=0$ 则可跳过。写 $T_j$ 为做了 $j$ 次以后的曲率，$\pi^{(j)}$ 是第 $j+1$ 次开始前所选点在两端的分配，跳过时乘积记零。于是
$$
     0\le T_0-\mathbb E T_n
           \le\sum_{j<n}\mathbb E[\pi_u^{(j)}\pi_v^{(j)}]\le n/4 .
$$
逐次直接用 (5)，且 $T_j$ 逐份不增。这种顺序试验不等同于一次归一 $C(x_1+\cdots+x_n)$ 的多腿律。

再看原图上一条未加权贯穿，归一律为 $\mu_{uv}/T$。对任一固定的 $P$ 以及 $0<\varepsilon<1$，有
$$
       \Pr\{ C^q(P)\le (1-\varepsilon)C(P)\}
           \le \frac{\min\{\mathbb E_P N/2,\operatorname{Var}_P B_v\}}
                         {T\varepsilon}.
$$
特别对同一个正荷，即使它的实际磁化极弱也有 $1/(4T\varepsilon)$。这给假想大曲率下的相对损失控制，只针对预先选定的探针。若根据所抽贯穿选取低响应位置，不能把它当成同一上界。
