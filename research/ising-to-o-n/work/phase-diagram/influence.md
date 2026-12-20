# Q1　改变一条无限路径的磁化响应

固定有序 $\beta$ 和 $0<p<1$。用[横向配对环境](palette.md)的构造以及[访问量](occupation.md)的记号。$m=m_*(\beta)>0$，$a=\nu(X_0^2-Y_0^2)>0$，其中 $\nu$ 沿 $X$ 磁化。给定无色图和有限环各色，对每条双向无限路径 $P$ 独立投币，$\xi_P=1$ 的概率为 $p$，表示从横向图删去该路径。记
$$
   M_i=M_i(\beta,v(p)),\qquad
   \Delta_P M_i=M_i\big|_{\xi_P=1}-M_i\big|_{\xi_P=0}\ge0 .
$$
令 $\mathbb E_\xi$ 仅平均这些币。对非负光滑紧支测试 $f$，令 $f_i=f(i/R)$，
$$
  D_P(f)=\mathbb E_\xi\sum_i f_i\Delta_P M_i,\qquad
  T_P(f)=\sum_i f_i\frac{2n_i(P)}{N+2n_i},\qquad
                \lambda=\frac{m}{2a\sqrt p}.
$$
这里 $n_i$ 是未作任何删除的配对总数，$n_i(P)$ 是其中属于 $P$ 的配对数。

**定理。** 对每个这样的 $p$，有
$$
 \boxed{\quad \mathbb E\sum_P\Delta_P M_0=\frac{m}{2\sqrt p} .\quad}   \tag{1}
$$
还可以逐路径定位其空间响应，
$$
 \begin{aligned}
  R^{-5}\mathbb E\sum_P |D_P(f)-\lambda T_P(f)|^2&\longrightarrow0,\\
  R^{-3}\mathbb E\sum_P |D_P(f)-\lambda T_P(f)|&\longrightarrow0 .
 \end{aligned}                                                       \tag{2}
$$
在有限正场逼近中，下文证明相应响应没有逃到远离观测点的开链上，并给出开链端点的精确分布恒等式。

## 一　固定横向图后，标量涨落在自由场尺度消失

取 $e=\sqrt p\,\mathbf e_X+\sqrt{1-p}\,\mathbf e_Y$。另取正交于两者的第三轴 $Z$。用[标量条件分布](palette.md)的联合律，保留横向图 $H$ 及其横向各色。$x$ 是给定 $H$ 的标量正边界样本，边缘为 $\nu_e$ 的 $X$ 分量。记
$$
           S_R(F)=R^{-5/2}\sum_i f_i(F_i-\mathbb E F_i).
$$
用[纵向振幅为零](../longitudinal-zero/proof.md)式 (1)–(2) 及其中列出的低分量版本。具体地，$N=3,4$ 的二次多项式用[偶多项式公式](../embedding/association/harmonic.md)及[横向读数公式](../continuity/observable.md)，与自旋联合用[多项式联合极限](../embedding/polynomial.md)。由 $\nu_e(X)=m e_X$，$\nu_e(X^2)=\nu(Y^2)+a e_X^2$，其球面梯度成比例，$Z^2$ 的相应梯度为零。所以
$$
       S_R(x)-\lambda S_R(x^2)\to0,\qquad
                 S_R(Z^2)\to0\quad\text{于 }L^2 .                    \tag{3}
$$
第二式是对原自旋平方的陈述。

设 $v_i^Z$ 为横向图的 $Z$ 色配对数。给定 $H,x$，再按各点独立的球面平方后验分配横向各色平方，得到
$$
    \mathbb E[Z_i^2\mid H,x]=w_i(1-x_i^2),\qquad
                    w_i=\frac{1+2v_i^Z}{N-1+2v_i}.
$$
事实上横向单位方向各色平方的 Dirichlet 参数是各色配对数加 $1/2$，由插入平方后取矩直接验证。加上 $x$ 后与真实自旋的联合读数相同，只需平方坐标，不在图上指定横向符号。条件方差分解与 (3) 给出
$$
       R^{-5}\mathbb E\operatorname{Var}
          \left(\sum_i f_i w_i x_i^2\ \middle|\ H\right)\to0 .
$$
在给定 $H$ 的正边界态中绝对值满足 FKG，故所有平方协方差非负。对任意固定 $B$，把 $w_i$ 换成 $\mathbf1_{v_i\le B}$ 仍有此极限，因为各权最多放大 $N-1+2B$ 倍。

尾项 $x_i^2\mathbf1_{v_i>B}$ 的无条件方差可在自旋侧估计。记 $s_i^\perp$ 为除 $X$ 外的向量，
$$
  U_i=\beta\sum_{j\sim i}s_i^\perp\cdot s_j^\perp,\qquad
  F_{i,B}=X_i^2 e^{-U_i}\sum_{k>2B}U_i^k/k! .
$$
在无场腿极限中，点 $i$ 的横向边总度为 $2v_i$。按接触该点的边展开，尾项的均值等于 $\nu_e(F_{i,B})$，两个不相邻点的乘积均值也等于相应的 $F$ 乘积均值，因为两组边不交。此式可先在正场图上按边总度读取，再用场腿局部消失。$\|F_{i,B}\|_\infty\to0$ 一致，故[任意块最大相关界](../continuity/maximal.md)给远点协方差上界 $C\|F_{0,B}\|_\infty^2/(1+|i-j|)$。近点只需有界。因此
$$
 \lim_{B\to\infty}\limsup_{R\to\infty}
    \operatorname{Var} S_R(x^2\mathbf1_{v>B})=0 .
$$
用无条件方差控制平均条件方差，先合并截断和尾项，再用 (3)，得到
$$
    \mathbb E\operatorname{Var}(S_R(x^2)\mid H)
           +\mathbb E\operatorname{Var}(S_R(x)\mid H)\to0 .           \tag{4}
$$

## 二　识别投币的一次项

在同一联合律中给定 $H$ 后可把标量绝对值再展开为第一色图的平方后验。其合法性只涉及平方坐标，在第一色边与场展开中所有奇次点积分为零。等价地，先抽全图和各色，按各点条件独立的平方后验抽 $x^2$。这两种方式的 $(H,x^2)$ 联合律相同，且 $M_i$ 是 $H$ 的函数。

给定全图及颜色，$x_i^2$ 的后验均值为 $(1+2n_i^X)/(N+2n_i)$，加权和的中心噪声在 $R^{-5/2}$ 尺度是 $O(R^{-1})$ 于 $L^2$。从后验均值中减去所有币的均值，有限环的随机着色贡献也趋零。这由[访问量第三节](occupation.md#三选择四阶累积量为正的染色)的有限环两色差估计给出，有限环单色减其平均是有限个颜色差的线性组合。对所有轨道都平均颜色后的单点值为
$$
        \frac1N+\left(p-\frac1N\right)\sum_{P\ {\rm infinite}}
                                    \frac{2n_i(P)}{N+2n_i}.
$$
由[访问量式 (2)](occupation.md)，此项的中心化长波也消失。因此 (3)–(4) 及 $\mathbb E[x_i\mid H]=M_i$ 给出
$$
  \boxed{\quad
    R^{-5/2}\left[\sum_i f_i(M_i-m\sqrt p)
             -\lambda\sum_P(\xi_P-p)T_P(f)\right]\to0
                          \quad\text{于 }L^2 .\quad}                 \tag{5}
$$
给定无色图和有限环颜色，变量 $(\xi_P-p)/\sqrt{p(1-p)}$ 正交归一。方括号对它们的投影系数为
$\sqrt{p(1-p)}(D_P(f)-\lambda T_P(f))$。Bessel 不等式给出 (2) 第一式。

## 三　总响应没有缺项

先仅对经过固定盒的无限路径把投币概率从 $p$ 增为 $p+\epsilon$，其余仍取 $p$。这组路径给定图后几乎必然有限，由单调性，磁化期望增加不超过 $m(\sqrt{p+\epsilon}-\sqrt p)$。固定图对有限组求右导，用 Fatou，再增大盒，得到
$$
             \mathbb E\sum_P\Delta_P M_i\le m/(2\sqrt p) .           \tag{6}
$$
等号不能仅凭全体币的期望可微而直接交换无限求导。

取 $Q_L$ 包住所有 $f_i\ne0$ 的点及其邻居，$L\asymp R$。按 $P$ 在盒内的边数 $K_L(P)$ 是否至少为 $L^2/u$ 将其分为两组，先固定 $u\ge1$。第一组期望条数为 $O_u(R)$，第二组的 $T_P(f)$ 之和的期望不超过 $C_f R^3\log(2+u)/u$，分别用[计数源](count.md)式 (3)、(6)。对第一组用 Cauchy 和 (2) 第一式，绝对误差和的期望为 $o_u(R^3)$。另一方面，
$$
        \mathbb E\sum_P D_P(f)
         \le \frac m{2\sqrt p}\sum_i f_i
          =\lambda\mathbb E\sum_P T_P(f).
$$
所有项非负，所以第二组 $D_P(f)$ 总和的期望最多为第二组 $\lambda T_P(f)$ 总和的期望加 $o_u(R^3)$。先令 $R\to\infty$ 后令 $u\to\infty$ 即得 (2) 第二式。取积分严格正的 $f$，由平移不变性得 (1)。

## 四　正场端点公式和撤场极限

在偶环面取正场 $he$。记 $M(h)=\langle e\cdot s_0\rangle$，$K_{ij}$ 为任一垂直于 $e$ 的分量的二点。给定横向图后，标量均匀场为 $h\sqrt p$，标量均值写作 $g_i$，截断二点写作 $C^H_{ij}$。全图的每条开链投币，$\xi_P=1$ 表示该链给第一色，$\Delta_Pg_i$ 同前。$b_j(P)$ 是链在 $j$ 的场腿数，两个端点同点时计二。则
$$
   \sqrt p\,\mathbb E\sum_{P\ {\rm open}} b_j(P)\Delta_Pg_i
           =h\big(K_{ij}-\mathbb E C^H_{ij}\big).                   \tag{7}
$$
特别 $\mathbb E C^H_{ij}\le K_{ij}$。

只转动 $j$ 点的单位场方向，使其导向量为
$\mathbf e_X-\sqrt{p/(1-p)}\,\mathbf e_Y$。在自旋侧 $\langle X_i\rangle$ 的导数为 $hK_{ij}$。在图侧，对于任一开链，两端场方向内积的一阶变化为零，故无色图的律一阶不变。该链给第一色的概率等于两端方向的 $X$ 坐标之积除以内积，导数为 $\sqrt p\, b_j(P)$。另有标量场的显式导数给 $h\mathbb E C^H_{ij}$。有限场腿数有任意固定阶指数矩，逐项求导合法。对 $j$ 求和，全局旋转给
$$
       2\sqrt p\,\mathbb E\sum_{P\ {\rm open}}\Delta_Pg_0
          + h\sum_j\mathbb E C^H_{0j}=M(h).                          \tag{8}
$$
两项非负。

沿 $h\downarrow0$ 且环面体积 $V$ 满足 $hV\to\infty$，有
$$
 \boxed{\quad
   h\sum_j\mathbb E C^H_{0j}\to0,\qquad
   \lim_{L\to\infty}\limsup
     \mathbb E\sum_{P\ {\rm open},\,P\cap Q_L=\varnothing}
                                     \Delta_Pg_0=0 .\quad}          \tag{9}
$$
这里的第二式只要求链本身经过固定盒，其端点可以很远。

证明如下。由[小场选态](recolor.md)及[染色收敛](occupation.md)，$M(h)\to m$，图与固定窗中开链访问的分组收敛，连同对应的币也收敛。对任何给定有限盒，$g_0$ 受该盒标量正边界均值上界控制。取图与有界数 $g_0$ 的任意联合极限，先固定盒传递上界再增大盒，得极限不超过 $M_0$。因 $\mathbb E g_0=\sqrt p M(h)\to\mathbb E M_0$，必然取等。

对经过固定 $Q_L$ 的开链，按其在窗内的第一次标号出现枚举，枚举只看无色图及分组。强制其中第 $k$ 条的币为某个值，其余币不动，新带色图的律在该条存在的事件上受原律的 $1/\min(p,1-p)$ 倍支配。更直接地，对应期望差可写成
$$
 \mathbb E[\mathbf1_{\{k\ {\rm 存在}\}}\Delta_{P_k}g_0]
 =\mathbb E\left[\mathbf1_{\{k\ {\rm 存在}\}}g_0
                        \frac{\xi_{P_k}-p}{p(1-p)}\right].
$$
故逐条响应期望也收敛。窗内条数受局部度数控制，有一致二阶矩，求和后得极限为经过 $Q_L$ 的无限路径响应之和的期望。令 $L\to\infty$，(1) 恰用尽 (8) 的总量，得 (9)。

这些式子只控制改变给定图上无限路径的归属。变温还会重新分配无色图及其中的有限环，尚未给出这部分造成的净磁化变化的下界。
