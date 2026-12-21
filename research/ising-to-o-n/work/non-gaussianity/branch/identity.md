# 多次一阶微分消去二荷链的附加一荷

**研究稿，待复核。** 用[第二次插入的秩一公式](rankone.md)与该文的三维临界自由 XY 假设、$\alpha,H,F,B$。本页证明
$$
                  \boxed{\qquad H=G,\qquad v=\alpha e .\qquad}       \tag{1}
$$
因此在每个 $3/2<\rho<2$ 的二荷合格磁高斯子列上，对 $X=\sqrt2\Re Z$、$D=\Re U$，
$$
 \operatorname{cum}\big(X(a),X(b),D(x_1),\ldots,D(x_l)\big)
                    =\alpha^l\sum_{\pi\in\mathfrak S_l}
                                      \prod_{j=0}^l G(r_j).          \tag{2}
$$
距离顺序仍取 $a,x_{\pi(1)},\ldots,x_{\pi(l)},b$。各条链只读原磁二点。对其它实分量或复符号，用下文的高斯二次式读所有**含磁端**的连通核。

## 加腿前后的两份多项式

取正二荷 $U(x)$，另取任意 $n\ge1$ 枚负二荷 $\bar U(y_j)$，令所有 $y_j$ 在距 $x$ 为 $s>0$ 的同一个欧氏球面上且互异。取 $p$ 为到 $x$ 的普通负源 $G$ 读数，$q_j$ 为到 $y_j$ 的普通正源 $G$ 读数。以下 $G,H,K$ 无自变量时用距离 $s$。以 $P_U$ 表这组二荷的[分离磁源多项式](source.md)，$P_Z$ 把 $U(x)$ 换成 $Z(x)$，普通源不变。

由[三标记计算 (3)](rankone.md#稳定性给出上界)取共轭，用 $F=\alpha^2 H$ 及 $B(s,s)=\alpha^3 H^2$，得
$$
 \begin{aligned}
 \frac{P_U}{\prod_j\alpha q_j^2}
      &= \alpha p^2+
           \sum_j\left(\frac{4\alpha H p}{q_j}+
                                     \frac{K}{\alpha q_j^2}\right)
          + \sum_{i<j}\frac{8\alpha H^2}{q_i q_j},\\
 \frac{P_Z}{\prod_j\alpha q_j^2}
      &= p+\sum_j\frac{2G}{q_j} .
 \end{aligned}                                                       \tag{3}
$$
第二式直接用二磁腿定则。$Z(x)$ 或与一枚源内负磁端相连，或与一枚正磁端及一枚负二荷同块，其它负二荷都只能分别接入两枚正磁端。

由[加上一枚标签的比 (4)](source.md#多项式和允许的对角)，
$$
                           P_U+tP_Z
$$
在 $p,q_1,\ldots,q_n,t$ 的开右半平面中稳定。确实格点上的比实部非负，极限中可对这个和式直接用 Hurwitz，最高项保证非零。让每个中心的反号磁源从一个附近点移来，系数除以所在中心的 $G(\epsilon)$，从而所有这些变量都可独立取值。这里先取分离极限，再作上述近点操作；不让 $n$ 随格距变化。

## 每个负二荷恰微分一次

对这个和式施加 $\partial_{q_1}\cdots\partial_{q_n}$，再取所有 $q_j=r$。稳定性在每一步保留，非零由最高项可知。每项若含 $K$，必缺一整个 $q_j$ 因子，故都消失。含一份 $1/q_j$ 的项相对于最高项多付 $1/2$，含两份则多付 $1/4$。因此
$$
   \Re\left\{
      \frac{\alpha\,[p^2+2nHp/r+n(n-1)H^2/r^2]}{p+nG/r}
       \right\}\ge0,\qquad
                              \Re p,\Re r>0.                         \tag{4}
$$
此处用分母非零和 $t$ 的独立稳定性。令 $r\to\mathrm i$，取 $p=\mathrm i nG+\epsilon$，$\epsilon>0$。分母为 $\epsilon$，左侧的分子实部为
$$
                   \alpha\big[\epsilon^2+n H^2-n^2(H-G)^2\big].
$$
所以 $n(H-G)^2\le H^2$。对每个 $s>0$ 都能取任意大的 $n$，故 $H=G$。由 $\langle v-\alpha e,Y(s)(v-\alpha e)\rangle=\alpha^2(H-G)$ 及 $Y(s)>0$ 即有 (1)。

## 磁读数的全部后果

(2) 由[秩一链 (2)](rankone.md#实分量与主结论)得到。对两种实磁场的共同一粒子空间，$A_1$ 的核为
$$
       \alpha\big(e_1(m)e_1(n)^{\mathsf T}
                               -e_2(m)e_2(n)^{\mathsf T}\big).
$$
这用[二荷链的投影](rankone.md#两种二点的比较)及 (1)。$A_2$ 由旋转得到，系数为对称交叉型，所有质量上的磁腿都不会再接到额外正交方向。故含磁端的连通核全部与高斯场中的
$$
                 U_{\rm mag}=\alpha\,{:Z^2:}
$$
一致。确实该场的实部为 $\alpha({:X_1^2:}-{:X_2^2:})/2$，虚部为 $\alpha{:X_1X_2:}$，连通的两磁腿 Wick 配对正是[全链公式 (3)](chain.md#链公式)的各项。纯磁和多于两枚磁端的部分由磁高斯及[二磁腿定则](cumulant.md#结论)处理。

对纯二荷，现有 $K-2\alpha^2G^2$ 的正质量谱和 $K\le4\alpha^2G^2$。后者取[判别式矩阵](rankone.md#稳定性给出上界)的对角即可。这里仍允许纯二荷有额外读数，不影响 (2)。
