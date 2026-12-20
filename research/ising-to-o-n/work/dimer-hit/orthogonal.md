# 首根判据中的切向二次型与正交轴

取整数 $N=2\alpha\ge2$。沿用[高斯标记](cubic/first-delete.md)的记号。$A$ 为实对称正定逆 $M$ 矩阵，$A^{-1}\mathbf1\ge0$，第一个窗口已按正对角合同化为 $U=\mathbf1$。在有限非空标记集 $S$ 上，取 $x=r_S$ 为 $F_S$ 的首个正根。记
$$
 R_{ij}=\sum_{\gamma:i\to j}w_\gamma F_{S\setminus\gamma}(x),\quad
 D_{ij}=\sum_{\gamma:i\to j}L_\gamma w_\gamma F_{S\setminus\gamma}(x),
 \qquad M=R\mathbf1,\quad C=\alpha R-xD .
$$
记号均限于 $S$。$\gamma$ 是互异点的有向路，包括单点。$w_\gamma$ 是沿途边权 $A_{kl}$ 之积，$L_\gamma$ 是相应倒数之和。边权为零时把 $L_\gamma w_\gamma$ 按删去一条边后的乘积之和理解。

## 一条充分的切向比较

假定此处已知 $S$ 及其所有子集之间的首根删标比较，因而 $F_{S\setminus\gamma}(x)\ge0$。先把继续归纳所需的比较分成两项。下节的最大值原理将完全消去第二项。

1. 对所有 $h\in\mathbb R^S$ 满足 $M^{\mathsf T}h=0$，有 $h^{\mathsf T} C h\ge0$。
2. 在 $S$ 中任取一个已有标记 $j$，再插入一次完全相同的标记，所得多项式在 $x$ 处非正。

第一项只在一张超平面上要求半正定，无须 $C$ 在全空间半正定。

事实上令 $a_j=A e_j$。由[插入公式 (4)](cubic/first-delete.md#插入标记的公式)，第二项就是
$$
               a_j^{\mathsf T}C a_j\le2x M^{\mathsf T}a_j .          \tag{1}
$$
而新增任意一点时，只需将 $a_j$ 换成 $b=Av$，其中 $v\ge0,\ \sum_jv_j\le1$。后两个限制由扩大矩阵的逆 $M$ 性和扩大后窗口的超调和性作 Schur 消元得到。

先设 $A$ 逐项正，此时每行的 $M_i>0$，只须取遍历 $S$ 全部顶点的有向路。由第一项，
$$
                    b\longmapsto \frac{b^{\mathsf T} C b}{M^{\mathsf T} b}
$$
在 $M^{\mathsf T}b>0$ 上凸，且一次正齐次。确实，在 $M^{\mathsf T}b=1$ 上分子沿任何直线凸，推广到右半空间只需按两个分母加权插值。由次可加性和 (1)，
$$
 \frac{b^{\mathsf T} C b}{M^{\mathsf T} b}
       \le\sum_j v_j\frac{a_j^{\mathsf T}C a_j}{M^{\mathsf T}a_j}
       \le 2x\sum_j v_j\le2x .
$$
$b=0$ 时结论直接成立。扩大矩阵不逐项正的情形，可先在精度矩阵上加入小的完全图 Laplace 矩阵，经逐项正情形得到删标比较，再以根的连续性取极限。

还可把第一项削弱成只在方向 $a_i/(M^{\mathsf T}a_i)-a_j/(M^{\mathsf T}a_j)$ 上检验。因为对任意二次型，其在有限个向量上的加权平均减去在平均向量上的值，正好是各对差向量的二次型按两权之积求和，每个无序对只计一次。

## 用最大值原理消去重复标记

第一项本身已经足够。照旧只需验证两列的归一化差方向。为避免与上文的 $D$ 混淆，用 $B=A^{-1}$ 表示精度矩阵，$u=B\mathbf1\ge0$。继续取 $A$ 逐项正。令
$$
  m=AM,\qquad H=x(m\mathbf1^{\mathsf T}+\mathbf1m^{\mathsf T})-ACA,
     \qquad h_i=H_{ii}/m_i^2 .
$$
$H_{ii}\ge0$ 正是 (1)。第一项在 $a_i/m_i-a_j/m_j$ 上成立，等价于
$$
             H_{ij}\ge m_i m_j(h_i+h_j)/2 .
$$
由[行恒等式 (4)](cubic/first-delete.md#插入标记的公式)，$(CA)_{ii}=xM_i$，所以
$$
                      (BH)_{ii}=x u_i m_i\ge0 .
$$
取 $h_i$ 最小的一行。此时 $H_{ji}\ge h_i m_i m_j$ 对所有 $j$ 成立，在 $j=i$ 为等式。用 $B$ 的非对角元非正，
$$
       0\le x u_i m_i=(BH)_{ii}\le h_i m_i (Bm)_i=h_i m_i M_i.
$$
由于 $m_i,M_i>0$，得到 $h_i\ge0$。因此全部 $H_{ij}\ge0$。这样甚至不用对商作凸插值，直接取 $b=Av$ 即得 $b^{\mathsf T}C b\le 2x(v^{\mathsf T}m)(v^{\mathsf T}\mathbf1)\le 2x M^{\mathsf T} b$。

总结而言，若在每个归纳步骤都能单独证明上述两列差的切向比较，就得到所有标记的首根删点比较，进而有[任意有限图两键锐绝对值界](amplification.md)。还可以仅在 $B_{ij}<0$ 的列对上要求该比较以得重复标记的 (1)，但这时向任意 $v$ 的推广仍需别的论证。

## 同向导数确有切向符号

上述超平面上，若 $M\ne0$，则
$$
                   h^{\mathsf T}D h\le0 .                              \tag{2}
$$
这一条不需预设删标比较。令两个光锥坐标为 $p_i,q_i$，归一成单点权在确定性位移下为 $-p_i q_i$，即时间和第一空间坐标为 $(p_i+q_i)/\sqrt2,(p_i-q_i)/\sqrt2$。取[实根性证明](cubic/first-delete.md#实根性与归一化)中经波算子作用后的多项式 $P(p,q)$，其余空间坐标为零。这是关于 $2|S|$ 个变量的实稳定多仿射多项式，且 $F_S(x)=P(x\mathbf1,\mathbf1)$。开路径 $i\to j$ 在该式的权为 $-p_i q_j w_\gamma$，圈的权不变。这同样可从高斯生成函数中将开路径项改写为 $-p^{\mathsf T} T(I-AT)^{-1}q$ 得到。固定 $q=\mathbf1$，在 $p=x\mathbf1$ 处，
$$
             \nabla_p P=-M,\quad \nabla_p^2 P=D,\quad
                       \nabla_p\nabla_q P=xD-R .                    \tag{3}
$$
第二式中两次微分各保留一条指定起点的路，反向读第二条并用一条删去权的虚边接到第一条末端，恰是 $L_\gamma w_\gamma$。第三式在两次微分作用于同一路时给 $-R$，异路时同样接成一条，另保留一个 $x$。

置 $Q(z)=P(x\mathbf1-z,\mathbf1)$。该实稳定式在正正交象限严格正。确实在同步直线上 $Q(t\mathbf1)$ 的根都非正。沿正坐标增加 $z$，$Q(z+t\mathbf1)$ 的根表逐个不增。可直接沿任一非负方向 $u$ 考察稳定二元式 $Q(t\mathbf1+s u)$。去掉重复不可约因子，在简单根处，取 $\operatorname{Im}s>0$ 的小增量，$\operatorname{Im}t$ 不能为正，故各根对 $s$ 的速度非正。关于 $t$ 的最高项是非零常数，重根及因子交叉由连续性处理。所有 $z_i>0$ 时可先共同平移一个正数，使所有根严格负。

此式的系数非负。事实上它多仿射，在正正交象限严格正，按所取单项式的变量一并趋于正无穷，除去它们的乘积，再把未取的变量趋于零即可。因而它的最低两阶项是 $M^{\mathsf T}z+z^{\mathsf T}Dz/2$。现证明它在正正交象限的对数凹性。对任意正点 $z$ 及任意实 $w$，$t\mapsto Q(w+t z)$ 实根。将 $Q$ 齐次化，所得齐次式关于 $(z,0)$ 双曲，因为齐次化参数取任一非零实数时上述实根性仍成立。最高项是各变量之积，对参数零也成立。由沿非零分支移动双曲方向，在 $(z,1)$ 也双曲，因为从 $(z,0)$ 至 $(z,1)$ 不穿零。于是沿任何 $h$ 过 $z$ 的限制也实根，取对数后二阶导数非正。这里用到的齐次化和方向移动见[双曲方向](../continuity/cone-heat.md#三个实根事实)。

取 $z=\epsilon\mathbf1$，沿 $h$ 的一阶导数为 $O(\epsilon)$，函数值为 $\epsilon\sum M_i+O(\epsilon^2)$，二阶导数为 $h^{\mathsf T}D h+O(\epsilon)$。对数凹不等式给出 (2)。这只控制 $C$ 的第二项。第一项 $R$ 在此超平面上可能有负方向。例如 $A$ 趋于二阶全一矩阵时，$R_{11}=R_{22}$ 趋于 $\sqrt{\alpha+1}-1$，$R_{12}$ 趋于一。对 $\alpha=5/2$，可取足够近且对称的正定情形和方向 $(1,-1)$。故仍须比较两项的大小。

## 第二轴的全实根强化在三个标记时已失败

恢复一般窗口 $U=Au,\ V=Av,\ u,v\ge0$，不同时归一。取两根正交单位轴 $e_1,e_2$，设
$$
 P(s,t)=\mathbb E\prod_{i\in S}
       \frac{(X_i+\mathrm i\sqrt{2s}\,U_i e_1+
                         \mathrm i\sqrt{2t}\,V_i e_2)^2}{2} .
$$
$X$ 的各列独立且协方差为 $A$。在 $s$ 小于第一轴首根时，若 $P(s,\cdot)$ 只有正实根，则 $\partial_t P(s,0)\le0$。把这一条传至首根，正好给出横向插入不等式中的一个窗口版本。但全实根要求过强。

取 $N=5,\ |S|=3$，有理参数
$$
 \alpha=\frac52,\quad r=\frac1{50},\quad d=\frac1{1000},\quad
 h=\frac{921}{1000},\quad
 A=\begin{pmatrix}
    1&r&rd\\r&1&d\\rd&d&h
 \end{pmatrix},\quad
 u=(1,0,1/h)^{\mathsf T},\qquad
 v=(3/10,1,3/(100h))^{\mathsf T}.
$$
给定第二个坐标高斯量，第一和第三个坐标条件独立，回归系数分别为 $r,d$，残差方差分别为 $1-r^2,h-d^2>0$。这也证明 $A$ 是正定逆 $M$ 矩阵。

取 $s_*=23/10$。以下给出便于检查的有理数证书。写
$H_{ij}=s U_iU_j+t V_i V_j,\ B_i=\alpha A_{ii}-H_{ii}$，三点路径覆盖给
$$
 \begin{aligned}
 P(s,t)={}& B_1 B_2 B_3+2\alpha A_{12}A_{23}A_{31}\\
    &+\sum_{(i,j,k)}\left[
      B_k(\alpha A_{ij}^2/2-A_{ij}H_{ij})-A_{ij}A_{jk}H_{ik}
                          \right],
 \end{aligned}
$$
其中和遍历全部六个排列。代入可得
$$
 \begin{array}{c|c|c}
 j& [z^j]P(s_*-z,0)&10^4[t^j]P(s_*,t)\\ \hline
 0&(0.000859,0.000860)&(8.597,8.598)\\
 1&(0.5046,0.5047)&(-15.249,-15.248)\\
 2&(2.5001,2.5002)&(7.092,7.093)\\
 3&(0.000444,0.000445)&(-0.997,-0.996)
 \end{array}
$$
每个区间只表示对应有理数的范围。第二列说明第一轴从零至 $s_*$ 都严格正。将 $P(s_*,t)$ 除以其最高次项系数，写为 $t^3+b t^2+c t+d_0$。用上面六项公式的原有理数直接代入，不对表中区间作舍入运算，有
$$
 -9.21 < b^2 c^2-4 c^3-4 b^3 d_0-27d_0^2+18bc d_0 < -9.20 .
$$
因此第二轴有一对非实根。这一反例仍满足所需的一阶导数符号，不能否定首根删标本身。由于两处符号均严格，允许将 $u$ 的零项和原精度矩阵中缺少的边作任意充分小的正强度扰动。
