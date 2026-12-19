# 等耦合反射正图上的发散

本节将[斜边机制](reflection.md)推广到任意固定的等边耦合。记号见[长接线放大](amplification.md)。

**定理。** 任取固定 $\beta>0$，有一列有限连通、简单、二分、最大度有统一上界的镜像图，边耦合全为 $\beta$，参考测度为单位圆 Haar 概率，零外场自由边界。关于指定镜面的反射正性成立，$a,b$ 与 $c,d$ 分别互为镜像，且
$$
I>0,\quad D>0,\qquad I^2/(DS)\longrightarrow\infty .
$$
最大度上界允许依赖 $\beta$。图中有斜跨镜面边，故这不反驳只允许同址镜边或三维全格的估计。

## 构造

左端半面中有 $a,c$，另一面有镜像 $b,d$。先接上四条跨面边 $ab,ad,cb,cd$。在 $a,b$ 之间另加 $m$ 条三步路，在 $c,d$ 之间也加 $m$ 条三步路，每条路被镜面交换两内点。最后在 $a,c$ 之间添加若干偶数长度的路，在 $b,d$ 之间添加对应的镜像路。所有这些路的内点各自独有，均无外场且全图只有强度 $\beta$ 的边。

这个图是二分图，因为可把 $a,c$ 放在同一类，$b,d$ 放在另一类。跨面耦合矩阵为 $\beta$ 乘以一个全为一的二阶块以及若干一阶单位块的直和。故由[跨面平方展开](reflection.md)有反射正性。这里只需在构造一个违反 $4I^2\le\chi_+^3\chi_-$ 的块时允许度数增加，最后将固定该块。

## 基准点的两种响应

积分掉一条 $l$ 步路的内点，除去常数后的角差核为
$$
W_l(t)=1+2\sum_{j\ge1} b_j^l\cos jt,\qquad
b_j=I_j(\beta)/I_0(\beta).
$$
它是严格正的圆周卷积，$W_3$ 只在 $0$ 模 $2\pi$ 取最大值，因为各个余弦系数均正。

用[双角参数化](reflection.md)
$$
(\theta_a,\theta_b,\theta_c,\theta_d)
=(A+\alpha,A-\alpha,B+\gamma,B-\gamma),
\qquad U=\cos(A-B),\quad V=2U^2-1,
$$
并写 $P=\cos\alpha\cos\gamma$、$Q=\sin\alpha\sin\gamma$。暂将同侧两组路的总有效对数核都取为 $\beta\cos t$。此时四个端头的基准分布在独立 Haar 参考下权重为
$$
e^{4\beta UP}
\prod_{v\in\{\alpha,\gamma\}}
e^{\beta\cos2v} W_3(2v)^m.
\tag{1}
$$
在这个基准点 $\chi_-=\mathbb E(2UQ)=0$，$I=\mathbb E(4PQ)=0$，$\chi_+=\mathbb E(2UP)>0$。前两式由独立反号对称性得到，最后一式由 $U$ 的严格正倾斜响应得到。

在同侧两组有效对数核上同时加 $l_1\cos t+l_2\cos 2t$。用 (1) 的基准期望定义
$$
a_m=\mathbb E U^2Q^2,\quad b_m'=\mathbb E VP^2Q^2,\quad
c_m=\mathbb E UPQ^2,\quad d_m=\mathbb E UVPQ^2.
$$
在零扰动处，
$$
\frac{\partial(\chi_-,I)}{\partial(l_1,l_2)}
=\begin{pmatrix}4a_m&16d_m\\ 8c_m&32b_m'\end{pmatrix}.
\tag{2}
$$
确实，$l_1$ 的插入在对 $\alpha,\gamma$ 均为奇的部分为 $2UQ$，$l_2$ 相应部分为 $8VPQ$。其余部分与两个奇读数的协方差为零。

### 响应行列式为负

用 $Q^2$ 再倾斜 (1) 并归一化，则 $a_m,b_m',c_m,d_m$ 同除以 $\mathbb E Q^2>0$。在这个新分布中 $|P|\to1$ 依概率成立。确实，$Q^2$ 在最大点虽为零，但最大点任意开邻域内有正测度且 $Q^2>0$ 的部分。由 $W_3$ 的严格最大性，邻域外质量按 $m$ 指数衰减。

故归一化四项依次趋于
$$
a=\mathbb E Y^2,\qquad b=\mathbb E(2Y^2-1),\qquad
c=\mathbb E Y,\qquad d=\mathbb E Y(2Y^2-1),
$$
其中 $Y=\cos X$，$X$ 的密度正比于 $e^{4\beta\cos X}$。具体地，先条件于 $\alpha,\gamma$，$U$ 受 $e^{4\beta UP}$ 倾斜，$P\to1$ 或 $P\to-1$ 时 $UP$ 的极限律相同。

下式中的 $I_j$ 均在 $4\beta$ 取值，
$$
2I_0^2(ab-cd)
=(I_2^2-I_1 I_3)-(I_1^2-I_0 I_2)<0 .
$$
严格不等式由[二角积分](ladder.md)得到。两个括号分别对 $I_4(8\beta\cos\phi)$、$I_2(8\beta\cos\phi)$ 积分，具有相同的权 $1-\cos2\phi$。对非零实参数 $I_4<I_2$，因两者均为偶函数且在正参数下 $I_j$ 随 $j$ 严格递减。于是可以且现在固定一个有限的 $m$ 使
$$
a_m b_m'-c_m d_m<0.
\tag{3}
$$

## 用偶长路调谐

令偶数 $n\to\infty$，$s=b_1^n$。以下对数核均去掉常数项。由 $b_2<b_1^2$ 及 $b_j\le b_1^j$，
$$
\log W_n(t)=2s\cos t-s^2\cos2t+o(s^2)
$$
在整个圆周上一致成立。取 $l_n$ 为其精确首谐波系数，取足够大的固定正整数 $M$，每侧先放
$$
N_n=\lfloor\beta/l_n\rfloor-M
$$
条 $n$ 步路。对充分大 $n$ 此数为正。首系数 $t_n=N_n l_n$ 满足
$Ml_n\le\beta-t_n<(M+1)l_n$，其余项总和为
$$
R_n(t)=-\tfrac{\beta}2 s\cos2t+o(s).
$$

固定 $R_n$，先用连续变量 $t_*$ 取有效核 $t_*\cos t+R_n(t)$。在原点附近，四角积分对有界对数核的扰动有一致的二阶 Taylor 余项界，这由指数的二阶余项与分母正下界得到。由 (2) 中 $4a_m>0$ 及连续性，存在 $\widehat t_n$ 使 $\chi_-=0$，且
$$
\widehat t_n=\beta+\frac{2\beta d_m}{a_m}s+o(s).
$$
在该点
$$
I=-16\beta\left(b_m'-\frac{c_m d_m}{a_m}\right)s+o(s)>0
$$
由 (3) 得到。上式的首阶系数均与固定的 $M$ 无关，故一开始可取 $M$ 充分大，使 $0<\widehat t_n-t_n=O(s)$。

每侧再放 $\lfloor (\widehat t_n+s^3-t_n)/l_{4n}\rfloor$ 条 $4n$ 步路。因 $l_{4n}\sim 2s^4$，首系数为 $\widehat t_n+s^3+O(s^4)$，新增的其他谐波范数为 $O(s^{-3}s^8)=O(s^5)$。由连续微分，
$$
\chi_-=(4a_m+o(1))s^3,\qquad I\asymp s,\qquad
\chi_+\longrightarrow \chi_+^{\rm base}>0.
$$
所以 $4I^2/(\chi_+^3\chi_-)\to\infty$。

最后选定一个已使该比值严格大于一的有限 $n$，固定整块并应用[长接线放大](amplification.md)。每个接线长度取充分大的偶数以保持二分性，所有接线仍用耦合 $\beta$。对每个块数，接线充分长时 $I,D$ 均为正。块数趋于无穷即得结论，最大度至多为这个固定块的最大度加一。
