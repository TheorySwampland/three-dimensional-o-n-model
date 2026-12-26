# 混色稀疏表的任意读取前缀

**研究推导，待复核。** 在[真号擦除](erasure.md)的三维 $\beta_\chi$ 自由 XY 中假设非零全格距极限。用 $G(i,j)=\langle s_i^1s_j^1\rangle$，$a_R^2=G(0,Re_1)$，$X_R\asymp R^3 a_R^2$。本页给出整张混色随机表的有号预测界。既不限制保留点之间的最短距离，也不要求点表的二点平方和小。所得常数依赖固定的最大磁精度。

## 所有时刻的预测

在直径 $C_0 R$ 的区域，每点预定一个坐标，记其真号 $R_x$。以独立概率 $p_x\le T/X_R$ 选点，先知道保留集 $M$，再按任意顺序读它们的真号，次序可依赖已知答案。令 $\mathcal F_k$ 包含点集及前 $k$ 次读取。允许独立随机种子。另取固定阶的外标签表 $i_1,\ldots,i_n$，各自可取任一坐标或其真号，记读数为 $Z_1,\ldots,Z_n$，允许格点重复或与报告点重叠。外标签可依赖 $M$，须在读取答案前选定。写
$$
      v_i(B)^2=\sum_{x\in B}G(i,x)^2,\qquad v_i=v_i(M) .
$$
对外标签集合 $I\subset\{1,\ldots,n\}$，令
$$
       W_I=\sum_{\pi}\prod_{ab\in\pi}G(i_a,i_b)
                        \prod_{a\text{ 未配对}}v_{i_a}.
$$
$\pi$ 遍历 $I$ 的全部部分匹配，允许空匹配，$W_\varnothing=1$。对任意固定 $q\ge1$，
$$
 \boxed{\quad
  \left\|\frac{\sup_k|\mathbb E[\prod_{a\in I} Z_a\mid\mathcal F_k]|}
                  {W_I}\right\|_q\le C_{q,n,T,C_0}.
 \quad}                                                              \tag{1}
$$
这里及下文范数在真实律上，分母为零时相应分子为零，取商为零。特别地，设两枚外读数在 $i,j$，读数写作 $Z_i,Z_j$，令 $C_k=\operatorname{Cov}(Z_i,Z_j\mid\mathcal F_k)$。则
$$
 \left\|\frac{\sup_k|\mathbb E[Z_i\mid\mathcal F_k]|}{v_i}\right\|_q
    +\left\|\frac{\sup_k|C_k|}{G(i,j)+v_i v_j}\right\|_q\le C_q .    \tag{2}
$$
这没有断言 $C_k$ 非负。常数中省略的参数同 (1)。

## 追加一批真号

设按 $M$ 预定 $A\subset M$，先读完 $A$，再读 $N=M\setminus A$，各批内部均可按已知答案选次序。令
$$
   D^2=\sum_{x\in N}\sum_{y\in M\setminus\{x\}}G(x,y)^2,\qquad
   W'_I=D W_I+\sum_{a\in I}v_{i_a}(N) W_{I\setminus\{a\}}.
$$
则 (1) 的分子换成 $k\ge |A|$ 的预测减去 $|A|$ 时预测的绝对值上确界、分母换成 $W'_I$ 后，仍有同一形式的结论。尤其
$$
 \boxed{\quad
  \left\|\frac{\sup_{k\ge |A|}|C_k-C_{|A|}|}
        {D(G(i,j)+v_iv_j)+v_i(N)v_j+v_j(N)v_i}\right\|_q\le C_q .
 \quad}                                                            \tag{3}
$$
这允许先前已经有两种颜色，且包含与新增点所读颜色相同的资料。与[确定小表](batch.md)相比，这里对整张随机掩膜取平均。

## 外腿配对的 Walsh 比较

先固定 $M$，在其上取独立公平号 $y_x$，记这份参考律为 $\pi_M$。对 $B\subset M$ 定义
$$
 g_I(B)=\mathbb E\left[\prod_{a\in I}Z_a\prod_{x\in B}(1+y_xR_x)\right],
       \qquad f_B=g_\varnothing(B).
$$
$g_I$ 内的期望只对原自旋取。$f_M$ 为实际真号表相对 $\pi_M$ 的密度。在 $M$ 也按原来的独立选点律抽取时，由[擦除正负矩 (2)](erasure.md#自由圆周自旋)有 $\mathbb E_{M,\pi_M}(f_M^q+f_M^{-q})\le C_q$，对 $f_A$ 同样如此，因它是 $f_M$ 在已知 $M$ 和 $A$ 各位后的条件平均。

对同一张表上的两个多项式，记 $U\preceq V$ 表示逐个 Walsh 系数有 $0\le\widehat U\le\widehat V$。这蕴涵对每个正偶数 $k$ 有 $\int U^k d\pi_M\le\int V^k d\pi_M$，只须展开并留下每个变量为偶数次的项目。取 $c=\pi/2$，定义
$$
    F=\mathbb E\prod_{x\in M}(1+c y_x s_x^1),\qquad
    L_i(B)=\sum_{x\in B}G(i,x)y_x,\qquad
    Q=\sum_{x\in N,\ y\in M\setminus\{x\}}G(x,y)y_x y_y .
$$
$F$ 作为多项式无需逐点为正。其系数非负，在联合参考律上满足任意固定阶 $\|F\|_q\le C_q$。确实，对偶数 $k\ge q$ 展开 $F^k$，先在公平号上取均值，再按保留集平均。每个出现的格点至多付 $c^k p_x$。第一坐标积的期望不超过相应的第一坐标真号积的期望，因为给定振幅后的符号矩非负。故总和至多为以概率 $c^k p_x$ 取点、全部读第一色的真号密度的 $k$ 次矩。对充分大的 $R$ 直接用擦除正矩，其余有限尺度可用表大小上界处理。

以 $\mathcal W_I$ 表将 $W_I$ 中所有未配对项 $v_i$ 换成 $L_i(M)$ 后的多项式。则
$$
 \begin{aligned}
    g_I(M)&\preceq C_n F\mathcal W_I ,\\
    g_I(M)-g_I(A)&\preceq C_n F
          \left(Q\mathcal W_I+
                  \sum_{a\in I}L_{i_a}(N)\mathcal W_{I\setminus\{a\}}\right).
 \end{aligned}                                                       \tag{4}
$$
第一式的系数左边是全部外腿和指定一组内部报告腿的混合矩。由[混色符号矩](../risk/mask.md#混合符号矩)的证明，它非负且至多为按每腿付 $c$ 后的全第一坐标矩。外腿若为真坐标，在给定振幅后先去掉其绝对值因子即可。对全第一坐标矩依次从尚未接通的外腿抽路。每次按实际配偶分类，接一条路的代价至多为相应的 $G$。余图同色矩不超过原零场矩，因为可旋成余弦乘积再用 Ginibre 增边，见[逐色抽路](../arm/vacuum.md#记号与抽路)。这样得到外腿中的部分匹配，未配对的各接一枚不同的报告标签。余下报告表即由 $F$ 支付，至多 $2n$ 枚已处理标签的 $c$ 并入常数。右端乘积还允许内部标签重复，因非负系数，只会增加可用项。

第二式系数只含至少一枚 $N$ 标签的情形。若它接一枚外腿，保留相应的 $L_i(N)$。若全部 $N$ 标签均不接外腿，从其中任取一枚抽路到另一枚内部标签。报告表是集合，故这两点不同，代价由 $Q$ 支付。其余同上。这证明了 (4)，尤其 $Q$ 不含会按报告数增长的对角项。

## 取矩与读取顺序

对固定 $M$，任意正偶数 $k$ 下有
$$
 \|L_i(B)\|_{L^k(\pi_M)}\le C_k v_i(B),\qquad
 \|Q\|_{L^k(\pi_M)}\le C_k D .
$$
这是[公平号齐次式](batch.md#在公平答案上展开)的一阶和二阶情形，二阶的同一无向标签对至多计两次。故 $\mathcal W_I/W_I$ 的各固定阶矩在 $\pi_M$ 下有共同上界，(4) 第二行括号除以 $W'_I$ 也如此。先用 (4) 比较偶次矩，再用 Hölder 及 $F$ 的矩，得到
$$
  \|g_I(M)/W_I\|_{L^q(M,\pi_M)}
       +\|(g_I(M)-g_I(A))/W'_I\|_{L^q(M,\pi_M)}\le C_q .             \tag{5}
$$
该证明也给 $g_I(A)/W_I$ 的同一界，因为可对 $g_I(M)$ 作条件平均。

真实律的最终预测为 $g_I(M)/f_M$，先读完 $A$ 时为 $g_I(A)/f_A$。二者之差为
$$
          \frac{g_I(M)-g_I(A)}{f_M}
      -\frac{g_I(A)}{f_A}\frac{f_M-f_A}{f_M}.
$$
以 $f_M$ 把参考律换成真实律，对 $f_M,f_A$ 用正负矩。第一项用 (5)，第二项还用 $I=\varnothing$ 时的 (5)，此时 $W'_\varnothing=D$。于是最终预测和预测差分别除以 $W_I,W'_I$ 后有全部固定阶矩。这两个分母由初始掩膜决定，预测沿读取顺序为鞅。用稍高阶的 Doob 不等式即得 (1) 及其差量版。最后扣除两个单点预测的乘积，乘积之差按两项分别用 Hölder，即得 (2)、(3)。

## 与报告区分离的外端

若 $i,j$ 与报告区相距至少 $c_0R$、彼此相距至多 $C_1R$，则 $G(i,j)\ge c a_R^2$，$v_i+v_j\le C a_R^2\sqrt{|M|}$。$\mathbb E|M|\le C/a_R^2$ 且为独立 Bernoulli 和。因此 (2) 可将两个分母分别换成 $a_R,G(i,j)$。若 $N$ 来自逐点独立的三选一机制，在每点属于 $N$、属于 $A$、未读三者中选一个，且属于 $N$ 的概率至多 $\delta/X_R$，$0<\delta\le1$，则
$$
    \limsup_{R\to\infty}
       \left\|\frac{\sup_{k\ge |A|}|C_k-C_{|A|}|}{G(i,j)}\right\|_q
                             \le C_q\sqrt\delta .                    \tag{6}
$$
事实上 $v_i(N)/a_R,v_j(N)/a_R$ 各固定阶范数的上极限至多 $C_q\sqrt\delta$，用 $|N|$ 的阶乘矩即可。又 $\mathbb E D^2\le C\delta$，因为
$$
     \sup_x\sum_{y\in Q_{C_2 R}(x)}G(x,y)^2\le C R^3 a_R^4
$$
由 $4\Delta<3$。$D^2-\mathbb E D^2$ 的任意固定阶范数趋零，说明如下。展开 $D^{2k}$，把所选有向边按端点重合组成图。无公共顶点的项由逐点独立性与 $(\mathbb E D^2)^k$ 中相同。其余项以及后者中相应的项按每个不同端点付 $T/X_R$ 估计。任一含 $v\ge3$ 个顶点的连通分量只保留一棵树上的 $G^2$，逐叶求和至多
$$
         C_k (R^3/X_R)(R^3a_R^4/X_R)^{v-1}=O_k(a_R^{2v-4}).
$$
恰有两点而边数至少二时，用 $\sum_y G(x,y)^4\le C$ 得到 $O_k(R^3/X_R^2)=o(1)$。单边分量有界，图型只有有限种，故每个固定 $k$ 都有 $\mathbb E D^{2k}-(\mathbb E D^2)^k\to0$。展开中心偶次矩便得所称收敛。结合 (3) 即得 (6)。

本页处理预定强度下的稀疏问询。它没有控制给定整片高密度符号夹层以后的比值，也没有取得随 $T\to\infty$ 的屏蔽。
