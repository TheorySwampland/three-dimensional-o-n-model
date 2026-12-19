# 任意整数电荷背景下的开迹

本页沿用[定向数](identity.md)和[真空删环](../ising-i/trace.md)的有限图记号，$C(A)=Z_J(A)/Z_J(0)$。先证明任意背景的一访、双访和正半定核，再写出荷二三点函数需要的比较。一般图上的比较与三角乘积都被[双中心图](triangle.md)否定。临界立方格极限是否有对应比较，尚未解决。

## 定理

给定任意整数背景电荷 $P$ 满足 $C(P)>0$，定义

$$
K_{ij}=K^P_{ij}=C(P+i-j)/C(P).
$$

这是非负有向核。它的对角元为 1，非对角元可大于 1，通常不对称。对每对顶点 $i,j$ 存在从 $i$ 到 $j$ 的实际开迹上的有限正测度 $M^P_{ij}$。用 $x$ 代表开迹访问 $x$ 的事件，端点也算访问。则

$$
\begin{aligned}
M^P_{ij}(1)&=K_{ij},\\
M^P_{ij}(x)&=K_{ix}K_{xj},\\
M^P_{ij}(x,y)&\le 2(K_{ix}K_{xy}K_{yj}+K_{iy}K_{yx}K_{xj}).
\end{aligned}\tag{1}
$$

只有 $C(P)$ 在分母，允许其他电荷关联为零。由此得到 $K_{ix}K_{xj}\le K_{ij}$。当耦合正且图连通时，$-\log K_{ij}$ 虽不保证非负，仍满足有向三角不等式。

## 构造与证明

取原来两份副本的电荷为 $P+i-j,-P$，合并得到 $\alpha$ 层电荷 $i-j$ 和 $\delta$ 层电荷 $2P+i-j$。只在 $\alpha$ 层把进出半边均匀配对，加上 $i,j$ 处一正一负的带标签端头。所有权重相对于原真空双配分函数再除以 $C(P)^2$。总质量即 $K_{ij}$，开迹唯一。即使 $i=j$，仍保留两个带标签的端头。

拆开 $x$ 的局部配对，在访问事件上把 $j$ 到 $x$ 的末段反向，得到 $\alpha$ 电荷 $i+j-2x$，另一层保持不动。转回两副本即得电荷 $P+i-x,-P+j-x$，由此得单访式。双访需要保留同一条实际开迹。

任取集合 $W$，披露 $\alpha$ 层所有碰到 $W$ 的闭迹及相应 $\delta$ 边方向。按[删环分解](../ising-i/trace.md#真空删环)，可在一个共同的正测度 $\rho_W$ 上取实非负向量

$$
F_A=Z_{J^p}(q+A),\qquad J^p_{uv}=p_up_vJ_{uv},\qquad 0\le p_u\le 1,\qquad p_u=0\ \ (u\in W),
$$

其中 $2q$ 是已披露边在 $\delta$ 层给出的偶电荷。$\alpha$ 真空、$\delta$ 电荷 $2A$ 的总质量给出 $\|F_A\|^2=C(A)^2$。可有 $F_0=0$ 而 $F_A\ne0$，全程只用 $L^2(\rho_W)$ 内积。未披露的端头各自贡献 $p$ 因子。因而对 $x\notin W$，

$$
\begin{aligned}
M^P_{ij}(\gamma\cap W=\varnothing)
 &=\langle p_i F_{P+i-j},p_j F_P\rangle/C(P)^2,\\
M^P_{ij}(x,\gamma\cap W=\varnothing)
 &=\langle p_i F_{P+i-x},p_j F_{P+x-j}\rangle/C(P)^2 .
\end{aligned}
$$

第二行是在余图执行一次单访反向，原来的端头因子保持。令

$$
u=p_i F_{P+i-x}/C(P),\quad v=p_j F_{P+x-j}/C(P),\quad e=F_P/C(P),\quad
L_{ij}=M^P_{ij}(\gamma\cap W\ne\varnothing).
$$

于是 $\|e\|=1$，$\|u\|\le K_{ix}$，$\langle u,e\rangle\ge K_{ix}-L_{ix}$，后者使用 $0\le p_x\le1$。同理 $\|v\|\le K_{xj}$，$\langle v,e\rangle\ge K_{xj}-L_{xj}$。故

$$
\|u-K_{ix}e\|^2\le 2 K_{ix} L_{ix},\qquad
\|v-K_{xj}e\|^2\le 2 K_{xj} L_{xj}.
$$

把 $u,v$ 在这两个参考向量处展开，用 Cauchy–Schwarz 与算术几何平均不等式得到

$$
M^P_{ij}(x,\gamma\cap W\ne\varnothing)
=K_{ix}K_{xj}-\langle u,v\rangle
\le 2(K_{xj}L_{ix}+K_{ix}L_{xj}).
$$

$x\in W$ 时右侧直接为 $4K_{ix}K_{xj}$。取 $W=\{y\}$ 即得 (1)。

## 同时对所有端点的矩阵不等式

固定总电荷为 1 的整数向量 $B$ 和顶点 $x$。则

$$
\left(C(B-i)C(B-j)-C(B-x)C(B+x-i-j)\right)_{i,j\in V}\succeq 0.\tag{2}
$$

证明只需在 $W=\{x\}$ 时取向量族 $p_i F_{B-i}$。其 Gram 矩阵是 $\alpha$ 电荷 $j-i$、$\delta$ 电荷 $2B-i-j$ 下开迹避开 $x$ 的未归一化质量。拆点并反向给出访问质量 $C(B-x)C(B+x-i-j)$，总质量是 $C(B-i)C(B-j)$。这一步不必假设任何 $C(B-i)>0$。除了矩阵半正定外，其各项也非负。

例如 $B=x$ 给出 $\big(G_{xi}G_{xj}-H_{ij}(x)\big)_{ij}\succeq0$，这里 $H_{ij}(x)=C(i+j-2x)$。因此任意实测试 $f$ 都满足 $\langle (\sum_i f_i z_i)^2\bar z_x^2\rangle\le (\sum_i f_i G_{ix})^2$。对一般 $B$，(2) 等价于固定 $B-x$ 的二次插入核在一个秩一核下的上界。

## 对荷二的应用

现在假设图连通、耦合正。取 $U=a-b$、$g=G_{ab}$、$k=C(2U)$，并写

$$
H_a=H_{bc}(a),\quad H_b=H_{ac}(b),\quad H_c=H_{ab}(c).
$$

在 $P=U$ 背景上，$K^U_{ab}=k/g$，$K^U_{ac}=H_a/g$，$K^U_{cb}=H_b/g$。因此两种开迹的归一化访问概率为

$$
p_1(c)=G_{ac}G_{bc}/g,\qquad p_2(c)=H_aH_b/(kg).\tag{3}
$$

另有整个正整数电荷序列的同类表示。取 $W=\{c\}$、$V_j=F_{jU}/C(jU)$，则

$$
p_j(c)=1-\langle p_a V_j,p_b V_{j-1}\rangle,
\qquad j\ge1,
$$

其中左边为背景 $(j-1)U$ 下的归一化访问概率。故 $2p_j(c)$ 恰为相邻两向量 $p_aV_j,p_bV_{j-1}$ 的距离平方再加各自的范数平方损失。不能在这里直接去掉端头因子 $p_a,p_b$。

对任意顶点分隔集 $S$，(3) 中的第二条开迹必经过 $S$。更一般地，若非负函数 $w$ 在每条 $a,b$ 间简单路径上总和至少 $L$，则

$$
\sum_c w_c H_aH_b\ge L k g.\tag{4}
$$

这是一个无条件的积分下界。这里 $H_a,H_b$ 均随 $c$ 改变。特别地，在整个有限图取 $w=1$，可取 $L=1+\operatorname{dist}(a,b)$。在格点自由盒极限中，任取有限个内外分离的格点壳，每壳都给出 $L=1$ 的贡献。这还不够达到预期的易感度量级。

## 比较问题

若在相应尺度上有 $p_2(c)\ge c_0 p_1(c)$，则 $H_aH_b\ge c_0 k G_{ac}G_{bc}$。若三对端点均可比较，三式相乘得

$$
H_a H_b H_c\ \ge\ c_0^{3/2} G_{ab}G_{bc}G_{ca}
\sqrt{C(2a-2b)C(2b-2c)C(2c-2a)}.\tag{5}
$$

在树上取 $c_0=1$ 全是等号。事实上，以三条路径的中位点为根，三个枝上的角增量独立。设 $u_i,v_i$ 为第 $i$ 枝总增量的一阶、二阶 Fourier 系数，则 $G_{ij}=u_i u_j$，$C(2i-2j)=v_i v_j$，$H_a=v_a u_b u_c$，代入即得。这个等式也说明仅靠树上计算无法区分两条归一化开迹的访问概率。

一般有限图上单对比较的常数 1 失效。取三角形 $J_{ab}=J_{bc}=1,J_{ca}=10$，则

$$
\frac{H_a H_b}{k G_{ac}G_{bc}}<\frac{9999}{10000}.
$$

[有理数验证](triangle.py)把 $\theta_c$ 固定为零，保留指数展开到 60 次，所有 Fourier 系数都非负。每个系数的尾和至多 $12^{61}/61!\,(1-12/62)^{-1}$。脚本以此上界估计分子三个系数的乘积，以截断值下界估计分母三个系数的乘积。可运行 `uv run research/ising-to-o-n/work/switch/triangle.py`。

这个三角形只排除常数 1 的逐对比较。[双中心图](triangle.md)进一步否定任意正的统一常数以及三式相乘后的版本。需要区分这些比较与同图上的实际双访估计，后者的强形式另有[长链反例](visit/bridge.md)。
