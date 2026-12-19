# 单侧随机源的四次根和与整个复平面上的极限

这里用 [XY 单侧稳定性](../embedding/pencil.md)处理有任意符号的随机源。假设同一磁窗的四阶亏损趋零，并在另一窗口对二点平方核作归一化。则单侧配分函数在整个复平面上逼近一个随机指数二次式。其二次系数保留单点自旋的局部四阶缺口。证明只用两坐标同时可用的实对称行列式表示，不要求给全体格点选同一组矩阵。

## 记号与结论

在有限零外场铁磁 XY 图上取单位复自旋 $z_i$，也允许无限格点的自由局部极限和有限支撑测试。记 $G_{ij}=\mathbb E z_i\bar z_j$，这里是点积。取 $f_i,w_i\ge0$，$M=\sum_i f_i z_i$，$\mathbb E|M|^2=1$，
$$
D=2-\mathbb E|M|^4,\quad u=Gf,\qquad W=\operatorname{diag}w,\quad
L=u^\mathsf T W u,\quad B=\operatorname{tr}(W GW G).
$$
定义
$$
Q=\sum_i w_i z_i^2,\quad h=\tfrac12\mathbb E M^2\bar Q,\qquad
R_{ij}=u_i u_j-\tfrac12\mathbb E M^2\bar z_i\bar z_j,\quad
r=\operatorname{tr}(WR)=L-h .
$$
有 $0\le h\le L/2$，$0\le L\le\sqrt B$。前者用[同址荷二核上界](background.md#同时对所有端点的矩阵不等式)，后者由 $G^{1/2} f$ 为单位向量得到。由[单侧谱平方和](../embedding/pencil.md#多点累积量和矩阵范数)有
$$
R\succeq0,\qquad R_{ij}\ge0,\qquad
\operatorname{tr}(W R W R)\le C D B .
\tag{1}
$$
该文所用 $X_f$ 的负四阶累积量为 $3D/8$，$R$ 是该文的 $L_{ff;\cdot\cdot}$。

取独立 $\xi_i\sim N(0,w_i)$，用 $\mathbb E_\xi$ 区别自旋平均。定义整函数与幂和
$$
P_b(t)=\mathbb E\exp\left(M+t\sum_i b_i\bar z_i\right),\qquad
p_k(b)=(-1)^{k-1} k[t^k]\log P_b(t),
$$
其中 $b$ 为任意实向量，$P_b(0)=1$。电荷平衡给出 $p_1(b)=u^\mathsf T b$，$p_2(b)=b^\mathsf T R b$。有
$$
\boxed{\quad
0\le\mathbb E_\xi p_4(\xi)
\le 3\sum_{ij} w_i w_j \sqrt{R_{ii}R_{jj}}\,R_{ij}
\le 3r\sqrt{\operatorname{tr}(WRWR)} .
\quad}\tag{2}
$$
特别地，沿 $D\to0$、$B=O(1)$ 的任意图列，对每个固定 $T<\infty$ 及 $1\le p<\infty$，
$$
\boxed{\quad
\mathbb E_\xi\sup_{|t|\le T}
\left|P_\xi(t)-
\exp\!\left(t u^\mathsf T\xi-\tfrac12 t^2 r\right)\right|^p
\longrightarrow0 .
\quad}\tag{3}
$$
实随机量 $u^\mathsf T\xi$ 的方差恰是 $L$。若 $L$ 不趋零，则指数二次式中的 $r\ge L/2$ 也不趋零。该命题不需要先决定 $Q$ 本身是否在宏观尺度留下可测信号。

## 每两个位置的实矩阵

先用[有限二分匹配逼近](../sector/matching.md)替代配分函数，仍写 $P$，以各自零源配分函数归一。可先取全部正侧单体源 $f_i>0$。对任意两个不同的负侧坐标 $i,j$，有
$$
P_{s e_i+t e_j}(1)=\det(I+s A_i+t A_j),\qquad A_i,A_j\succeq0 .
\tag{4}
$$
这是[单侧源谱表示](../embedding/pencil.md#有限匹配与一条有符号方向)中的同一三元双曲多项式论证。具体地，把两个负源变量的多项式按实际次数齐次化，其沿 $s=t$ 的方向双曲。其余负源设零用稳定多项式的边界闭性，且常数项一排除恒等于零。最高次为所保留负侧克隆全部留下时的正系数单项式，因为正侧源全正，原图有完美匹配。用 [Helton–Vinnikov 定理](https://arxiv.org/pdf/1411.1661)对三元齐次式取实对称确定表示。正象限无零点，归一到原点单位阵后两方向的矩阵都半正定。单一坐标直接用实根分解即可。

于是 $\operatorname{tr}(A_i A_j)=R_{ij}$，$\operatorname{tr}(A_i^2)=R_{ii}$，在截断模型中这里按幂和重新定义 $R$。四阶系数由
$$
p_4(s e_i+t e_j)=\operatorname{tr}(sA_i+tA_j)^4
$$
给出。其 $s^2t^2$ 系数为
$$
4\operatorname{tr}(A_i^2A_j^2)+2\operatorname{tr}(A_i A_j A_i A_j)
\le6\operatorname{tr}(A_i^2A_j^2)
\le6\sqrt{R_{ii}R_{jj}}\,R_{ij}.
$$
第一步对 $A_iA_j$ 与转置作 Frobenius 内积估计，第二步依次用 $A_i^2\preceq\|A_i\|_{\rm op} A_i$ 及 $A_j$ 的同式。单坐标四次项至多 $R_{ii}^2$。

对任意实 $b$，单侧稳定性还给出 $P_b(t)=\prod_j(1+t\lambda_j)$，其中 $\lambda_j$ 为实数，可为负数。的确先把方向 $b$ 与一个严格正方向一并放入[单侧行列式](../embedding/pencil.md#有限匹配与一条有符号方向)，再把正方向的参数设为零。由此 $p_4(b)=\sum_j\lambda_j^4\ge0$。高斯取平均时只有前段的一点与两点系数，且单点四矩为 $3w_i^2$，所以得到 (2)。最后一个上界用 Cauchy–Schwarz。去截断、令正源趋于任意非负源、传到自由局部极限，只涉及至多四阶的幂和，系数收敛保证上述估计仍成立。

## 随机整函数

记 $m=p_2(b)$、$e=p_4(b)$。上节的实根分解在有限截断时给
$$
|P_b(t)|\le \exp(\operatorname{Re}(t)p_1(b)+|t|^2m/2)
\tag{5}
$$
因为 $|1+z|^2\le e^{2\operatorname{Re}z+|z|^2}$。若 $T e^{1/4}<1/2$，则 $T\max_j|\lambda_j|<1/2$，在 $|t|\le T$ 有
$$
\left|\log P_b(t)-t p_1(b)+t^2m/2\right|
\le 2T^3\sum_j|\lambda_j|^3\le 2T^3\sqrt{m e}.
\tag{6}
$$
局部一致逼近给出 (5)，也给出 (6) 在同一严格条件下成立，后者可用该盘上对数的统一有界性排除极限出现零点。

现令 $b=\xi$。有 $\mathbb E_\xi m=r$、$\operatorname{Var}_\xi m=2\operatorname{tr}(WRWR)$，所以由 (1)、(2)，$m-r$ 与 $e$ 均依概率趋零。(6) 给出所需的依概率收敛。为升级到任意有限阶矩，写 $m=\sum_j a_j Z_j^2$，其中 $a_j\ge0$ 是 $W^{1/2}RW^{1/2}$ 的特征值，$Z_j$ 独立标准高斯。因 $\sum a_j=r=O(1)$ 且 $\max a_j\to0$，任意固定 $c>0$ 的 $\mathbb E_\xi e^{cm}$ 最终一致有界。结合 $p_1(\xi)$ 的高斯律和 (5) 得到 (3)。

## 同汇点的高次比较在极限中饱和

对任意固定正整数 $k$，(3) 的直接结果是
$$
\frac{\mathbb E M^{2k}\bar Q^k}{(2k)!}=h^k+o(1).
\tag{7}
$$
事实上电荷平衡后 $[t^{2k}]P_\xi(t)=\mathbb E[M^{2k}(\sum \xi_i\bar z_i)^{2k}]/((2k)!)^2$。对 $\xi$ 取期望时，最后的幂给 $(2k)!\bar Q^k/(2^k k!)$。而 (3) 中指数的高斯平均是 $e^{t^2h/2}$，可在固定圆上用 Cauchy 公式逐项取极限。有限图上 (7) 左端在 $[0,h^k]$ 内，按[带标签的开迹反向](visit/bridge.md)把 $2k$ 条正磁腿按到达各个带标记汇点的两条一组分类即可，组数为 $(2k)!/2^k$。这里 $k$ 先固定，尚无关于增长阶数的一致逼近。
