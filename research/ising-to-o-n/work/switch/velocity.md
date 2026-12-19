# 单侧根移动的有符号项

沿用[单侧随机源](random.md)的 $G,f,W,\xi,M,D,L,B$。这里将单点三次响应换成一个**无体积因子**的平均方向导数，并把剩余问题定位在实对称矩阵的异号谱项。这个推导使用 $XY$ 的单位长度等式。最终的谱项上界仍是条件。

## 同址微分

设
$$
K(a,b)=\log\mathbb E e^{\sum_i (a_i z_i+b_i\bar z_i)}
=\sum_{k\ge1}\frac{(-1)^{k-1}}k p_k(a,b).
$$
这里 $p_k$ 分别对 $a,b$ 是 $k$ 次齐次的实多项式，$p_k(a,b)=p_k(b,a)$。在 $a=f$ 时与前页一致。写
$$
J(ij;kl)=\tfrac12\left(G_{ik}G_{jl}+G_{il}G_{jk}-
\mathbb E z_i z_j\bar z_k\bar z_l\right),\qquad
R_a(i,j)=J(ij;aa).
$$
括号中的向量均作多线性延拓。由[双定向](identity.md)与[单侧源谱](../embedding/pencil.md)，$J$ 逐项非负，且对固定 $i,j$，$J(ij;\cdot,\cdot)$ 是半正定核。$p_1(a,b)=a^\mathsf T G b$，$p_2(a,b)=b^\mathsf T R_a b$。

逐点有 $\partial_{a_i}\partial_{b_i} e^K=e^K$。比较两边双次数为 $k-1$ 的系数得到
$$
\partial_{a_i}\partial_{b_i}p_k(a,b)
=k\sum_{l=1}^{k-1}
\frac{\partial_{a_i}p_l(a,b)\,\partial_{b_i}p_{k-l}(a,b)}
     {l(k-l)},\qquad k\ge2.                                    \tag{1}
$$
令 $S=\sum_i w_i J(ii;\cdot,\cdot)$。由[同址荷二矩阵序](background.md#同时对所有端点的矩阵不等式)，
$$
S\succeq\tfrac12 G W G .
$$
在 (1) 用 $k=3$，乘 $w_i$ 求和，再对高斯分部积分。对随机量
$$
T(\xi)=\tfrac13\partial_{a,\xi} p_3(f,\xi)
$$
得到
$$
\boxed{\quad
\mathbb E_\xi T(\xi)
=\operatorname{tr}(W G W R_f)+u^\mathsf T W S f .
\quad}\tag{2}
$$
确实，积分前两个被积项是 $(G\xi)^\mathsf T W R_f\xi$ 与 $(W u)^\mathsf T R_\xi f$。第一项的均值介于零和 $O(B\sqrt D)$ 之间，用逐项非负及[随机源 (1)](random.md#记号与结论)即可。第二项中的 $S$ 还有逐项非负性。在
$$
\lambda f_i\le w_i u_i\quad (i\in\operatorname{supp}f)
\tag{3}
$$
下，该项至少为 $\lambda f^\mathsf T S f\ge\lambda L/2$。这里特意使用逐项比较，不能从 $S\succeq GWG/2$ 直接比较两个不同向量间的矩阵元。

例如在 $n$ 点窗上 $f$ 为归一化的常数，取 $\chi=n^{-1}\sum_{ij}G_{ij}$、$w_i=1/\chi$，求和均限于该窗。若全窗行和在 $[c\chi,C\chi]$，则 $\lambda=c$、$L\ge1$。$B$ 有界恰好只再要求这窗的平方泡图上界 $\sum_{ij}G_{ij}^2\le C\chi^2$。在这种尺度 (2) 给出正的统一下界，尽管 [随机源 (2)](random.md#记号与结论) 在 $D\to0$ 时给 $\mathbb E_\xi p_4(f,\xi)\to0$。

## 四次有符号量有界

不需要任何尺度假设，有
$$
\boxed{\quad
\mathbb E_\xi p_2(\xi,\xi)=2B-\tfrac12\mathbb E|Q|^2,\qquad
\|p_2(\xi,\xi)\|_{L^2(\xi)}\le C B .
\quad}                                                       \tag{4}
$$
首式中 $Q=\sum w_i z_i^2$。证明用三个高斯配对及 $J(ia;ib)=G_{ia}G_{ib}/2$，包括重合标签。二阶矩中有八个标号，对应两个 $J$。在每个 $J$ 上用
$$
0\le J(ij;kl)\le (G_{ik}G_{jl}+G_{il}G_{jk})/2
$$
处理没有内部高斯配对的情形。八个标号的高斯配对跨两组时，每个缩并图为若干长度至少二的圈，每条边带 $W^{1/2}G W^{1/2}$，迹乘积至多 $B^2$。若有内部高斯配对，每组都有。先缩去这一对，两个同侧标签被配时使用 $0\le S\le GWG$ 的逐项比较，异侧配时使用同址公式，得到至多 $GWG$ 的二次核。剩下的两个跨组配对给出至多 $\operatorname{tr}((W^{1/2}GW^{1/2})^4)\le B^2$。全部内部配对时直接用首式的三种单项界。八标号配对数固定，证毕。

## 哪个谱项尚需控制

先在[二分匹配逼近](../sector/matching.md)上做。每个点的正负克隆均保留，先取 $f$ 全部正。将正单体源设为 $a$、负单体源设为任意实 $b=\xi$。这是关于 $a$ 的实稳定多项式，意思是各个 $a_i$ 虚部都严格正时无零。确实，把负侧的单体源反号，再乘以负顶点数决定的整体符号，得到每条匹配边另带负号的通常匹配多项式。对未覆盖权虚部全正时，各点删点比递推
$$
r_i=\left(x_i-\sum_j w_{ij}r_j(H-i)\right)^{-1}
$$
使其虚部为负，故无零。令负侧变量趋于给定实数，用 Hurwitz 和 $Z(0,b)/Z(0,0)=1$ 即得所需断言。

记 $P(t,s)=e^{K(t f+s\xi,\xi)}$，在本节先按匹配模型归一。对任意固定实 $s$，此式作为 $t$ 的多项式只有实零点。对几乎处处的 $\xi$，若各 $w_i>0$，最高次数来自所有单体，故[三元行列式论证](../embedding/pencil.md#有限匹配与一条有符号方向)可给出
$$
P(t,s)=\frac{\det(C+tI+sH)}{\det C},\qquad C=C^\mathsf T,\quad H=H^\mathsf T .
$$
这里定义在 $t$ 正轴而非原点的确定表示很重要。常数项一只说明 $C$ 可逆，并不说明 $C$ 正定。令 $A=C^{-1}$，则
$$
T=\operatorname{tr}(A^3 H),\qquad
p_4(f,\xi)=\operatorname{tr}A^4,\qquad
p_2(\xi,\xi)=\operatorname{tr}(A H A H).
$$
第一式是 $\operatorname{tr}(tA+s A H)^3$ 中 $t^2s$ 的系数除以三。取 $A$ 的正交本征基，特征值记为 $\lambda_j$。于是
$$
T^2\le p_4(f,\xi)\sum_j\lambda_j^2 H_{jj}^2
\le p_4(f,\xi)
\left(p_2(\xi,\xi)+
\sum_{j,k:\lambda_j\lambda_k<0}|\lambda_j\lambda_k|H_{jk}^2\right).
\tag{5}
$$
第一项只看沿 $a=f+s\xi$ 移动的根的一阶速度。在重根空间内可先将 $H$ 的压缩对角化。若不想作可测矩阵选择，可直接把第一个和定义为实根曲线的一阶速度平方和。具体地，沿方向 $a=f+s\xi$ 的逆根为 $(I+sH)^{1/2}A(I+sH)^{1/2}$ 的本征值，在 $s=0$ 附近有意义。它们有序排列的单侧差商极限给出上述块对角化的速度，故平方和可测。

**充分条件。** 若能在趋向 XY 读数的足够大匹配截断上证明
$$
\mathbb E_\xi\sum_j\lambda_j^2 H_{jj}^2\le C B,
\tag{6}
$$
则 (2)、(5)、[随机源 (2)](random.md#记号与结论) 及 Cauchy–Schwarz 给
$$
(\lambda L/2)^2\le C' B^{3/2} L\sqrt{D}.
$$
传极限时先固定有限图和测试，所有不含根速度的高斯多项式矩按系数收敛。给零权坐标加正小量再取极限亦可，需在这种逼近中保持 (6) 的统一常数。因而在 $\lambda,L$ 有正下界且 $B$ 有上界的尺度即可排除高斯性。(4) 表明只须对 (5) 中的异号项补充同阶控制即可。还可直接用 $\mathbb E_\xi[T^2/p_4(f,\xi)]$ 的上界代替 (6)，比值在分母为零时按零处理。

这条推导没有证明 (6)。特别是不能单由 $p_2(\xi,\xi)$ 的矩界略去异号项。实对称 $A=\operatorname{diag}(1,-1/2)$ 与 $H=(1,\sqrt2)^\mathsf T(1,\sqrt2)$ 已有 $\operatorname{tr}(AHAH)=0$ 和 $\operatorname{tr}(A^3H)=3/4$。该矩阵例只说明一般行列式表示不足，未声称它来自 XY 图。

## 方向导数在概率下也不能趋零

还可去掉 (2) 中对期望的依赖。令
$$
Y_i=\tfrac13\partial_{a_i}p_3(f,\xi),\qquad Z_i=(R_\xi f)_i .
$$
$Z_i$ 是 $\xi$ 的非负二次型，因其系数核是 $J(if;\cdot,\cdot)$。有逐样本估计
$$
|Y_i|\le p_4(f,\xi)^{1/4} Z_i .
\tag{7}
$$
在上面的实对称表示中将正侧的移动方向换成单点 $e_i$。此时 $H\succeq0$，因为最高齐次部分给 $\det(t I+sH)=\prod_k(t+s (e_i)_k/f_k)$，按克隆计重。故
$$
Y_i=\operatorname{tr}(A^3 H),\qquad Z_i=\operatorname{tr}(A^2 H),
$$
在 $A$ 的本征基中逐项比较即证。先在非零坐标及全支持上使用，再按系数连续性消去这些限制并取 XY 极限。

由 $Z_i$ 的非负二次型表示，$\|Z_i\|_4\le C\mathbb E_\xi Z_i=C(Sf)_i$。$0\le Sf\le GWu$ 逐项成立，故
$$
\mathbb E_\xi Y^\mathsf T W Y
\le C(\mathbb E_\xi p_4(f,\xi))^{1/2}\|W^{1/2}G W u\|^2
\le C(\mathbb E_\xi p_4(f,\xi))^{1/2} B L .
$$
设 $\xi=W^{1/2}\eta$，$\eta$ 标准高斯。对三次向量多项式 $v=W^{1/2}Y$，高斯分部积分给
$$
\mathbb E(\eta^\mathsf T v-\operatorname{div}v)^2
=\mathbb E\|v\|^2+\sum_{ij}\mathbb E\partial_i v_j\partial_j v_i
\le4\mathbb E\|v\|^2.
$$
最后用 Hermite 展开得 $\mathbb E\|\nabla v\|_{\mathrm F}^2\le3\mathbb E\|v\|^2$。因此在 $D\to0$、$B=O(1)$ 上，(1) 给出
$$
T=(G\xi)^\mathsf T W R_f\xi+(Wu)^\mathsf T R_\xi f+o_{L^2(\xi)}(1).
\tag{8}
$$
第一项在 $L^2$ 中趋零。事实上两个向量 $W^{1/2}G\xi,W^{1/2}R_f\xi$ 的二阶矩分别为 $B$ 与 $\operatorname{tr}(WR_fWR_f)=O(DB)$，四阶矩由高斯性控制。第二项由 (3) 及 $R_\xi$ 的逐项非负性至少为 $\lambda\xi^\mathsf T R_f\xi$。后者除去 $\lambda$ 后在 $L^2$ 中等于 $r+o(1)$。若 $Wu=f$，则 $T=r+o_{L^2}(1)$。

所以在 $\inf\lambda,\inf L>0$ 时，$T$ 以趋于一的概率大于某个固定正常数。另一方面 $p_4(f,\xi)\to0$ 依概率成立。因此 (5) 中的速度平方和与异号谱项都必须依概率发散，后者还用了 (4)。对有限图序列可逐图选择足够精细的全支持匹配逼近，因为这里只要求 $T,p_4,p_2$ 三个多项式的分布误差趋零。故即使只能在概率有正下界的一组随机方向上控制 (5) 中的一个谱项，也能排除所述高斯候选。
