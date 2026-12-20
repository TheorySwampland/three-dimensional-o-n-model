# 两端割的正源删点与分离点拼接

**研究稿，待复核。** 证明一族割秩可任意大的正源删点比较。核心情形是许多互不相接的区域同时接到同一对点，各区的条件场方向可以不同。对两端自旋的和与差分别作线性预测，差模要求在额外权 $4-x$ 下证明径向方差界。外部图允许任意回路。

## 结论

任取有限零场自由铁磁 XY 图，$z_j=e^{\mathrm i\theta_j}$，先验是乘积 Haar 概率，边权 $\exp(J_{ij}\operatorname{Re}z_i\bar z_j)$，$0\le J_{ij}<\infty$，零权边视为不存在。保留 $D$，删除 $S=V\setminus D$。令 $G_{ij}=\mathbb E z_i\bar z_j$，$B=G^D$ 为自由诱导子图的二点矩阵。给定 $w\ge0$ 支于 $D$，写 $W=\sum_i w_i z_i$。

先考虑下列两端情形。固定 $a\ne b\in S$。对 $D$ 中每个承载源的连通分量 $D_j$，允许它与 $S$ 的耦合为
$$
 J_{is}=2u_{ji}(A_j\mathbf1_{s=a}+B_j\mathbf1_{s=b}),
 \qquad i\in D_j,\ s\in S,\qquad u_{ji},A_j,B_j\ge0.              \tag{1}
$$
各分量内边、无源分量与 $S$ 的边、$S$ 内边任意。则
$$
 \boxed{\quad
 \min_{h\in\mathbb R^S}\mathbb E\Big|W-\sum_{s\in S}h_s z_s\Big|^2
 = w^{\mathsf T}(G_{DD}-G_{DS}G_{SS}^{-1}G_{SD})w
 \le w^{\mathsf T}B w .\quad}                                       \tag{2}
$$
只用 $z_a,z_b$ 预测已足够。等式来自配方，正定性来自正密度。常数一与图大小及耦合无关。特别地，$D$ 无内边且 $|S|=2$ 时完全不限制割边。末节把 (2) 推广至多组端点与任意秩。

## 两种径向权

设 $t$ 在单位圆上均匀，$x=2+t+t^{-1}\in[0,4]$。分别以 $\sigma=x$ 和 $\sigma=4-x$ 作权。给定 $y_l>0$，记 $\nu_\sigma$ 的密度正比于 $\sigma\prod_l(x+y_l)$。则对任意实 $c_l$，
$$
 \operatorname{Var}_{\nu_\sigma}\sum_l\frac{c_l}{x+y_l}
 \le \mathbb E_{\nu_\sigma}\sum_l\frac{c_l^2}{(x+y_l)^2}.             \tag{3}
$$
可任意添加 $c_l=0$ 的因子。

证明沿用[径向方差引理](obstacleloss.md#径向方差引理)的行和方法。令 $M_k=\mathbb E[\sigma x^k]$，$d_0=0$，$d_k=k M_{k-1}/M_k$。由 $\mathbb E x^k=\binom{2k}{k}$，对 $k\ge1$ 分别有
$$
 d_k=\frac{k(k+1)}{4(k+1/2)},\qquad
 d_k=\frac{k(k+1)}{4(k-1/2)} .
$$
两列均不减，第二列 $d_1=d_2$。置 $P=\mathbb E[\sigma\prod_l(x+y_l)]$。$\log P$ 的 Hessian 非对角元是两同向函数的协方差，故非负。用 $I$ 记录选取 $x$ 的因子，赋予概率正比于 $M_{|I|}\prod_{l\notin I}y_l$，则
$$
 \sum_l\partial_{y_l}\log P=\mathbb E_I d_{|I|},\qquad
 \partial_{y_i}\sum_l\partial_{y_l}\log P
   =y_i^{-1}\operatorname{Cov}_I(d_{|I|},\mathbf1_{i\notin I})\le0 .
$$
最后一步因给定 $|I|=k$，未选 $i$ 的概率 $e_k/(e_k+e_{k-1}/y_i)$ 随 $k$ 不增，$e_j$ 为其余 $1/y_l$ 的初等对称函数，用 Newton 不等式即可。故 Hessian 半负定，沿 $c$ 求二阶导数得 (3)。

从任意有限自由 XY 图只保留两点 $a,b$ 的相对角 $t=z_b/z_a$，其密度可由正倍数的 $\prod_l(x+y_l)$ 一致逼近。事实上将每条边替为
$$
 (1+J_{ij} z_i/(2m z_j))^m(1+J_{ij}z_j/(2m z_i))^m ,
$$
取 $2m>\max J_{ij}$。令 $z_a=1,z_b=t$，对其余点取 Laurent 常数项。先用单项式清去所有分母，所得多项式是非负线性因子的乘积，故实稳定。提取其余变量的指定系数保持稳定性或得零多项式，因可用偏导和置零完成。置 $z_a=1$ 后除去 $t$ 的多余幂，所得 Laurent 多项式非零，系数非负，又在 $t\leftrightarrow t^{-1}$ 下对称。全部非零根为负实数，且在单位圆上原积分严格正，故它们成对为 $-r,-1/r$，$r>0,\ r\ne1$。每对给出 $x+(r+1/r-2)$。取极限即得所述逼近。因此 (3) 中也可乘上任意这种两点密度，只须先添加零系数因子再取极限。

## 同时预测多个分量

给定 $S$，不同分量条件独立。写
$$
 U_j=\sum_{i\in D_j}u_{ji}z_i,\qquad W_j=\sum_{i\in D_j} w_i z_i,
 \qquad V_j=A_j z_a+B_j z_b,\qquad
 X_j=|V_j|^2=(A_j-B_j)^2+A_jB_j x .
$$
分量的附加权为 $\exp(U_j\bar V_j+\bar U_j V_j)$。以下分量量均先在其自由图上计算。省略下标 $j$，置
$$
 L(X,s)=\mathbb E_{D_j} e^{XU+\bar U+sW_j},\quad
 r(X)=\partial_s\log L(X,0),\qquad d(X)=-\partial_s^2\log L(X,0).
$$
以沿实轴、场强 $2\sqrt X\,u$ 的分量律定义 $K(X)=\mathbb E_X(\operatorname{Im}W_j)^2$ 和 $C(X)=\operatorname{Var}_X(\operatorname{Re}W_j)$。由总荷平衡与旋转，
$$
 \mathbb E[W_j\mid S]=V_j r_j(X_j),\quad
 \mathbb E[|W_j-\mathbb E[W_j\mid S]|^2\mid S]=K_j(X_j)+C_j(X_j),
 \qquad X d(X)=K(X)-C(X).                                             \tag{4}
$$
例如将 $V_j$ 转至正实轴后，$W_j^l$ 的条件期望为 $X^{l/2}\partial_s^l L(X,0)/L(X,0)$，取 $l=1,2$ 即可。零场情形由连续性处理。

使用[秩一割的二元稳定逼近](obstacleloss.md#条件均值随半径的变化)。写明所用输入，$L$ 有在复紧集上连同导数一致收敛的多项式逼近 $L_m$，除以正数后为 $\det(I+X P+s Q)$，$P,Q$ 半正定。此处使用 $u,w\ge0$。在 $P$ 的特征基中取正特征值 $1/\eta_l$，$c_l=\eta_l Q_{ll}$，则
$$
 L_m(X,0)\propto\prod_l(X+\eta_l),\quad
 r_m(X)=c_0+\sum_l\frac{c_l}{X+\eta_l},\quad
 d_m(X)\ge\sum_l\frac{c_l^2}{(X+\eta_l)^2}.                            \tag{5}
$$
这里 $c_0$ 是 $Q$ 在零特征空间上的迹，末式只保留二阶导数迹中的对角平方。

去掉所有有源分量后剩下的图仍是任意自由 XY 图。以其两端相对角密度乘 $\prod_j L_{j,m}(X_j,0)$ 并归一化，记为 $\mu_m$。对 $A_j B_j>0$，(5) 中每个分母等于 $A_jB_j(x+y_l)$，$y_l>0$，不同分量的因子全部列入同一乘积。$A_j B_j=0$ 时 $X_j$ 为常数，条件均值本身已是线性预测。

记 $a_j^\pm=(A_j\pm B_j)/2$，$R_\pm=\sum_j a_j^\pm r_{j,m}(X_j)$。由于
$$
 \sum_j V_j r_{j,m}(X_j)=(z_a+z_b)R_+ + (z_a-z_b)R_- ,
$$
右侧两向量按实内积逐点正交，最佳两个实常数的均方误差等于
$$
 \sum_{\pm} \mathbb E_{\mu_m}[\sigma_\pm]\,
       \operatorname{Var}_{\sigma_\pm\mu_m} R_\pm ,
 \qquad \sigma_+=x,\quad \sigma_-=4-x ,
$$
其中带权方差先归一化。分别应用 (3)，每个系数取 $a_j^\pm c_l/(A_jB_j)$。利用
$x(a_j^+)^2+(4-x)(a_j^-)^2=X_j$，误差至多为
$$
 \mathbb E_{\mu_m}\sum_j X_j d_{j,m}(X_j).
$$
紧区间上 $L_j(X,0)\ge1$，两权均值严格正，故可取极限。于是条件均值之和的线性预测误差至多为 $\mathbb E\sum_j(K_j-C_j)$，右侧各量均在 $X_j$ 处取值。加回条件方差 (4)，总误差至多为
$$
 2\mathbb E\sum_j K_j(X_j)\le 2\sum_j K_j(0)=w^{\mathsf T}B w .
$$
不等式用[横向二点随非负平行场下降](../lee/response.md#正场与分离源)及 $w\ge0$。这证明 (2)。

## 分离点与任意秩

把有源分量分成若干组 $g$，各组允许使用不同点对 $(a_g,b_g)$ 并满足 (1)。也允许一些组整体以秩一耦合接到任意多个 $S$ 点，即该组所有分量使用同一个非负外向量。对这类组用[秩一割比较](obstacleloss.md)及其式 (5)，将组外所有点作为外侧，预测只用到 $S$。对任一组，把该组的条件均值投影到**全部** $S$ 自旋的实线性张成空间，令 $e_g$ 为投影残差。以上证明给出
$$
 \mathbb E|e_g|^2\le b_g:=\sum_{j\in g}\mathbb E(K_j-C_j).
                                                                         \tag{6}
$$
整体秩一组可在此处视作单一分量。给定 $S$ 的条件均值只依赖该组与 $S$ 的耦合，故在单组论证中将其余分量并到外侧不改变条件均值。

若对每两个不同组，存在一个 $s\in S$ 使去掉 $s$ 后这两组之间没有通路，则 (2) 成立。事实上，对每组令 $F_g$ 为其自旋源减去上述投影，$F_g$ 与每个 $z_s$ 正交。若 $s$ 分离两组，给定 $z_s$ 后两组的自旋源条件独立。这里还须处理投影可能跨越分离点的问题。对 $V\setminus\{s\}$ 的每一连通分支 $H$，取
$$
 \mathcal L_H=\operatorname{span}_{\mathbb R}
 \{z_v-G_{vs}z_s:v\in H\cap S\}.
$$
旋转与共轭对称性给出 $\mathbb E[z_v\mid z_s]=G_{vs}z_s$。故各 $\mathcal L_H$ 两两正交，且均与 $z_s$ 正交。组源只在含本组的分支和 $z_s$ 上有投影，$F_g$ 在给定 $z_s$ 下均值为零。两个残差依赖互不相交的分支及 $z_s$，从而正交。逐组平方误差相加即证。也有 $e_g,e_{g'}$ 正交，因为减去条件均值后的分量噪声在不同组之间正交，且与全部 $S$ 可测量正交。

例如在 $S$ 上取一条链，每对邻点另接任意多个单点分量，每个新点用任意正强度接至这两个邻点。不同对可由链上一个点分离，割秩可随链长增长，源无需在割端满足额外大小条件。

## 两类分组的补偿

还有一个不要求每两组都能分离的情形。假设上述组可分成两类，同类中每两组可由某个 $S$ 点分离。在两端组的每个分量内再要求 $W_j=\alpha_j U_j$，$\alpha_j\ge0$，对整体秩一组要求整个组的源是其内向量的非负倍数。则 (2) 仍成立。特别地，$D$ 无内边时，允许全部点接到两种任意不同的点对，$S$ 内部任意。

确实，对 $W_j=\alpha_j U_j$，令 $p(X)=\log L(X,0)$。旋转分部积分给 $2K(X)=\alpha_j^2 p'(X)$，且 $d(X)=-\alpha_j^2 p''(X)$。第一式也可由对 $\operatorname{Im}U_j$ 作整体旋转微分得到。由 (5) 的乘积式，
$$
 2K(0)-2K(X)\ge X d(X)=K(X)-C(X),
$$
因为每个因子有 $1/\eta-1/(X+\eta)\ge X/(X+\eta)^2$。两类各自的残差和在类内正交，故总条件均值的预测误差由平方三角估计至多为 $2\sum_g b_g$。加回条件方差后逐项使用上式即得 (2)。与 $S$ 完全不相接的分量可直接取零预测，毋须源的比例条件。

以上结论均未使用临界性。三维大盒内的有源分量通常本身有许多不成比例的外接方向，不能按 (1) 拆开。这里尚未解决[临界坏尺度上的正源删点](criticalcapacity.md)或全尺度平方泡图比较。
