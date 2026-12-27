# 两色均有远处强伙伴时的区间像

**原格推导，待复核。** 沿用[有限外端](../density/anchor.md)、[撤去端内作用](../density/bare.md)和[区间构造](../armmotion/interval.md)。$D$ 是固定紧面片，尺度 $s$ 的固定网只须 $O(s^{-2})$ 只盒。可把预定的有理网扩大固定倍数，始终对同一份样本取格距极限。结论对任意删弱边的临界自由 XY 成立。

## 符号图内的局部比较

在任一色 $Z$，按[实际开簇](carrier.md)定义互异点接线
$$
       r_Z(p,q)=\inf_{U\ni p,V\ni q} r_Z(U,V),\qquad
       R_Z(p,q)=\frac{1-r_Z(p,q)}{1+r_Z(p,q)}.
$$
右端先取固定邻盒的极限，再向点缩。相同点令 $r=1$。另一端可是一枚已给外端，也可以是固定外端组并到的一根。以下命题不要求本色 $f^\circ$ 在两点都趋零。若采用正负两组各成一根的版本，就在这份图中始终保留这两次合并。

设 $U$ 和 $B$ 互离，$p,q$ 在 $U$ 内部。若 $p,q$ 各自与 $B$ 内某个点的 $r_Z$ 等于一，或各自与 $B$ 内的某枚外端有此性质，则
$$
 \boxed{\qquad
                R_Z(p,q)\le 1-r_Z(p,q)\le 2 f_Z^\circ(U,B).
             \qquad}                                               \tag{1}
$$
用点作远端时，须在 $B$ 内部，且两个伙伴可以相同。更一般地，只须 $p,q$ 分别在 $B$ 整端成一根时与该根的关联达到一。

确实，取 $p\ne q$，在 $U$ 内以两个互离邻盒分别作两根 $i,j$，暂不添加 $B$ 的等号，符号律记作 $P$。再给 $B$ 全同号 $W_B$ 后，按端扩大和给等号的 Griffiths 单调性，$i,j$ 与 $B$ 根的关联在格距极限中都是一。因此
$$
      P(\sigma_i=\sigma_j\mid W_B)\longrightarrow1,\qquad
      P(\sigma_i=\sigma_j)\ge
          (1-f_Z^\circ(U,B))\,P(\sigma_i=\sigma_j\mid W_B).
$$
第二式先将等号事件 $\sigma_i=\sigma_j$ 扩大为 $W_U$，再撤两端内部作用，见[裸交比](../density/bare.md)。撤端时也撤 $U$ 中刚给的两次邻盒合并。送格距再缩邻盒得到 (1)。这里允许 $B$ 含整份给定的外端合并、改边和无号记录，因为估计只读中间环域。若仅有空端，则不出现相应伙伴。

取固定 $t>0$。以 $H_{Z,t}$ 表 $D$ 中在本色有距其至少 $t$ 的强伙伴的点，伙伴指 $r_Z=1$ 的另一点或外端。外端与面之间一律有固定正距，可把 $t$ 减小到该余量的一半。令 $H_Z$ 为对 $t\downarrow0$ 的可数并。下文可扩大这些集合，使 $p\in H_{Z,t}$ 只要求在以 $p$ 为心、内盒缩向 $p$、外端为半径 $t$ 外部全部点时接线关联趋于一。用有理盒内缩或外端略向内退让即可。

若 $U$ 为尺度 $s$ 的网盒、$s$ 充分小，选距其中心某个固定正距 $\epsilon<t/4$ 的全部外部作 $B$，记相应的 $f_Z^\circ(U,B)$ 为 $f_Z^\circ(U,\epsilon)$。同一只 $U$ 里的任意两个 $H_{Z,t}$ 点都满足 (1)。网盒可用开盒且预留一层余量。

## 区间与强伙伴

设两色各给一份非空闭区间 $I_Z(p)\subset[0,h]$，$h<\infty$，满足
$$
 \begin{gathered}
  \operatorname{dist}(I_Z(p),I_Z(q))\le R_Z(p,q), \\
  \text{任一点至少有一色的区间为单点。}
 \end{gathered}                                                     \tag{2}
$$
距离为集合间距离。另用[区间构造](../armmotion/interval.md)中宽度为正处的以下条件。对于有理 $a<b$，记
$$
   L_Z(a,b)=\{p:\inf I_Z(p)<a<b<\sup I_Z(p)\}.
$$
对每一固定的另一色 $Z'$ 及所需的充分小 $\epsilon>0$，可用一系列固定网盒族 $\mathcal U_n$ 覆盖 $L_Z(a,b)$，网宽趋零，且
$$
               \sum_{U\in\mathcal U_n} f_{Z'}^\circ(U,\epsilon)
                                  \longrightarrow 0.               \tag{3}
$$
允许盒族依赖样本。若对两色分别使用不同的网，须在第一次提取时将它们及统一细分的网列入。

记 $\mathcal I(E)=\bigcup_{p\in E} I_X(p)\times I_Y(p)$，$L_Z=\bigcup_{a<b} L_Z(a,b)$ 用有理并。则对平面外测度有
$$
 \boxed{\qquad
 \left|\mathcal I\big((H_X\cup L_X)\cap(H_Y\cup L_Y)\big)\right|_2=0.
                  \qquad}                                          \tag{4}
$$
更精确地，在 $L_X\cap H_Y$ 上，单点 $I_Y$ 的值集即为一维零测，交换颜色亦然。

先看 $p\in H_{X,t}\cap H_{Y,t}$ 且两色区间都是单点的情形。每只 $s$ 盒中这份像都包含在边长不超过 $2f_Z^\circ(U,\epsilon)$ 的矩形中，由 (1)、(2) 直接得到。对[裸交比的同时退火 (1)](../density/bare.md)，在每档所有盒上相加，再按[网盒的正质量截取 (2)](../density/anchor.md#第二色两种方向都不可用的点)，可同时要求
$$
    \sum_{U\text{ 为 }s\text{ 盒}}
                  f_X^\circ(U,\epsilon) f_Y^\circ(U,\epsilon)
                      \le C_\epsilon s^{4\gamma-2-\eta}
                                     \longrightarrow0 ,
                  \qquad 0<\eta<4\gamma-2 .
$$
这只使用可数个预定网和 $\epsilon$，亦可在可数联合分布极限中由期望和 Borel–Cantelli 得到。上述矩形的总面积趋零。送 $t\downarrow0$ 取可数并。

若 $p\in L_X(a,b)\cap H_{Y,t}$，则 $I_Y(p)$ 是单点。每一族 (3) 中各盒对这份单点值集的直径仍由 $2f_Y^\circ(U,\epsilon)$ 上盖，故其一维外测度为零。对 $t,a,b$ 取可数并，再用另一色的完全相同结论。$L_X\cap L_Y$ 为空，至此得 (4)。

因此可在任意正面积的阈值矩形内选一对阈值，使这一批点上至少一色的区间不含相应阈值。若各区间上半连续，严格位于阈值一边给出开区。两点分别给同色相反的号，只要两处的区间均与该阈值有严格余量，它们就不可能强关联。对互离紧子片，此条件再由[接线并集界](../clock/union.md)给出有限的整片交比。式 (4) 没有涉及一色区间是单点而该点在这一色无任何远处强伙伴的部分。
