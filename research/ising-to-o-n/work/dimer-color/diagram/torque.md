# 两份圆周场的切向旋转

本页给出两种等价层面的计算。一个微观角速度完全保留逐点重叠，在大窗口的线性自旋读数上则接近副本之间的旋转。若高斯窗口存在且平方泡核紧，则一个 $L^2$ 范数趋零的高通重叠，乘以此角速度的 Gibbs 散度后，与低频能量的相关并不趋零。后半部分把带源热响应写成带权离散方程，并给出同质铁磁图上源项变号的解析反例。

## 角速度与散度

取有限零场铁磁 XY 图。写 $z_i=e^{\mathrm i\theta_i}$，第二份独立副本为 $z'_i=e^{\mathrm i\theta'_i}$。记
$$
 E_{ij}=\Re z_i\bar z_j,\quad
 G_{ij}=\mathbb E E_{ij},\quad
 A_i=\sum_k J_{ik} E_{ik},\quad
 u_i=\Re z_i\bar z'_i ,
$$
耦合 $J_{ik}=J_{ki}$，指数中每条无向边计一次。考虑向量场
$$
 V=\sum_i V_i,\qquad
 V_i=\sin(\theta'_i-\theta_i)(\partial_{\theta_i}+\partial_{\theta'_i}).
$$
于是
$$
 Vu_i=0,\qquad
 V z_i=(z'_i-z_i^2\bar z'_i)/2,\qquad
 V z'_i=(-z_i+(z'_i)^2\bar z_i)/2 .
 \tag{1}
$$
每个 $V_i$ 对双 Haar 体积无散。用 $L_i$ 表示它作用于双份 Gibbs 指数的结果，得
$$
 L=\sum_iL_i=\sum_i u_i(A'_i-A_i),\qquad
 \mathbb E[L W]=-\mathbb E[V W].                                      \tag{2}
$$
第一式也可用单位实向量记号核对。$Vz_i=z'_i-u_i z_i$，$Vz'_i=-z_i+u_i z'_i$，边的两项交叉旋转相消，只剩径向修正。

若图的最大度为 $d$，边强度至多 $b$，有
$$
 \mathbb E\left|\sum_i r_i L_i\right|^2
 \le (d+1)(2db)^2\sum_i |r_i|^2.                                      \tag{3}
$$
事实上 $|L_i|\le2db$，给定 $i$ 以外全部变量时其均值为零。非相邻异点 $i,j$ 因而有 $\mathbb E L_i L_j=0$。这里 $L_i$ 是逐点作用的结果，一般不等于 $u_i(A'_i-A_i)$。

## 线性窗口上的旋转误差

给非负窗口 $f$，写 $z_f=\sum f_i z_i$，$M_f=\sum f_i z_i^2\bar z'_i$，并用 $M'_f$ 表示交换副本。记 $g_f=f^{\mathsf T}Gf$。则
$$
 \mathbb E|M_f|^2\le \sum_{ij} f_i f_j G_{ij}^3,
 \qquad
 \mathbb E|M_f|^{2m}\le m! g_f^m.                                    \tag{4}
$$
第一式用独立性和[双副本匹配](../../sector/matching.md)的 $\mathbb E z_i^2\bar z_j^2\le G_{ij}^2$。第二式展开后把第一份副本的矩取模并以一控制，第二份用[复 Wick 上界](../../loop/overlap.md)。因此在 $g_f$ 有界且右边三次核和趋零时，$M_f$ 的各有限阶范数都趋零。

例如取 $n$ 点立方体 $Q$，$b_Q=\|G_{QQ}\|_{\rm HS}$，假设
$$
 \frac{\sum_{i,j\in Q} G_{ij}^3}{n b_Q}\longrightarrow0.               \tag{5}
$$
若 $b_Q/n\to0$ 则 (5) 已由 $G_{ij}^3\le G_{ij}^2$ 推出。取非负实窗 $f$ 支持在 $Q$，$g_f=1$ 且 $\|f\|_\infty\le C/\sqrt{n b_Q}$。将每边尽量等分成固定个数 $s$ 的区间，所得各块 $B$ 取 $f_B=1_B/\sqrt{|B| b_Q}$。对固定 $s$，$f$ 和全部 $f_B$ 都满足 (4) 的上述消失条件，其中 $g_{f_B}\le1$ 用 Cauchy–Schwarz。

## 高通重叠的必要条件

对实对称矩阵 $K$ 记
$$
 E_K=z^* K z,\quad U_K=E_K-E'_K,\quad
 C_K=\Re(z^* K z'),\quad U=U_{f f^{\mathsf T}} .
$$
在窗外补零，置
$$
 H=I_Q/b_Q,\quad P=\sum_B f_B f_B^{\mathsf T},\quad D=H-P.
$$
$P$ 即分块平均投影除以 $b_Q$。由 (1)、(4)、(5)，固定 $s$ 时
$$
 VU=2 C_{f f^{\mathsf T}}+o_{L^2}(1),\qquad
 VC_H=0,\qquad VC_P=-U_P/2+o_{L^2}(1).
$$
利用 $\mathbb E C_K C_T=\operatorname{tr}(K G T G)/2$ 和 (2) 得
$$
\begin{aligned}
 \mathbb E[L C_D U]
 &=-\operatorname{Cov}(E_P,|z_f|^2)-f^{\mathsf T} G D G f+o(1)\\
 &=- f^{\mathsf T}G H G f+
 2\sum_{i,j,a,b} P_{ij} f_a f_b\,J(ia;jb)+o(1),                    \tag{6}
\end{aligned}
$$
其中 $J(ia;jb)=\tfrac12(G_{ij}G_{ab}+G_{ib}G_{aj}-\mathbb E z_i z_a\bar z_j\bar z_b)$。此处字母 $J$ 带分号的四点读数与边耦合不同。误差只用到有限多个线性窗口的四阶控制，$\|C_D\|_2^2=\operatorname{tr}(DGDG)/2\le1/2$。

若对每个固定分割上述四点亏损和趋零，例如归一化窗口联合四阶矩有高斯极限，则右侧主项在绝对值上至少为 $1/C^2$。因为 $1=f^{\mathsf T}G f\le\|f\|_2\|(Gf)_Q\|_2$ 且 $\|f\|_2^2\le C^2/b_Q$。若同时
$$
 \lim_{s\to\infty}\limsup \operatorname{tr}(D G D G)=0,                 \tag{7}
$$
则 $\|C_D\|_2$ 在该迭代极限趋零，而 $|\mathbb E[L C_D U]|$ 保持正下界。式 (7) 可从[高通方差页](../../dimer-hit/highpass.md)的核紧性得到。

这里的 $L$ 没有统一范数界。式 (3) 对全图求和会有体积损失。要排除高斯窗口还须证明 (6) 左侧在该迭代极限消失，或给出其他不相容的限制。直接对 (2) 两次积分分部会重新产生 (6) 中的四点量。

## 带源端点的热响应

以下只用一份自旋，取连通的正耦合图。假设 $G_{ij}>0$，定义线性泛函
$$
 \mathbb E^{ij}F=\frac{\mathbb E[E_{ij}F]}{G_{ij}},\qquad
 \operatorname{Cov}^{ij}(F,T)=\mathbb E^{ij}(FT)-\mathbb E^{ij}F\,\mathbb E^{ij}T.
$$
这是带源的写法，$E_{ij}$ 可取负值。给定实对称矩阵 $W$，对角为零，令
$$
 T=\sum_{a<b}W_{ab} E_{ab},\qquad
 R_{ij}=\operatorname{Cov}(E_{ij},T)/G_{ij}.
$$
在 $\theta_i$ 对 $\sin(\theta_i-\theta_j)$ 积分分部，得到
$$
 \mathbb E^{ij} A_i=\sum_k J_{ik}G_{kj}/G_{ij}-1+1_{i=j}.             \tag{8}
$$
当 $i=j$ 时直接核对。对路径 $J+t W$ 在零处求导，得
$$
\begin{aligned}
 G_{ij}^2 \operatorname{Cov}^{ij}(A_i,T)
 &=\sum_k J_{ik}G_{ij}G_{kj}(R_{kj}-R_{ij})\\
 &\quad+\sum_k W_{ik}G_{ij}\,\mathbb E[
 \sin(\theta_i-\theta_j)\sin(\theta_i-\theta_k)] .                 \tag{9}
\end{aligned}
$$
这里用到了 $G_{kj}-\mathbb E[E_{ij}E_{ik}]$ 等于两个正弦的乘积均值。对固定 $j$，第一行是边权 $J_{ik}G_{ij}G_{kj}$ 的离散散度，对所有 $i$ 求和恰为零。第二行在 $W\ge0$ 逐项成立时非负。可将 $\theta_i$ 固定为零，再给定全部余弦，此时各正弦的符号是零外场铁磁 Ising，符号二点非负由高温展开可见。

## 源项变号的均匀耦合例

即使 $i$ 不属于 $T$ 的支撑，式 (9) 左边也可能严格为负。下面四个端点互异，图可嵌在三维最近邻格点，所有实际边的耦合均为同一 $\beta>0$。取一个四环，在顶点 $i$ 接一条 $k+1$ 边的尾链，$k\ge3$。以 $a$ 为环上 $i$ 的一个邻点，$j$ 为尾链上距 $i$ 为 $k$ 的点，$b$ 为链末端。取 $T=E_{ab}$。

记 $r=I_1(\beta)/I_0(\beta)$、$s=I_2(\beta)/I_0(\beta)$，$g$ 为四环自身的 $G_{ia}$。用 $\partial$ 表示仅将入射 $i$ 的所有实际耦合乘 $e^t$ 后在零处求导。给定 $z_i$，环与尾链独立，链上角增量独立。逐个积分得到
$$
 \mathbb E^{ij} E_{ab}= r g\,\frac{1+s^k}{2r^k}.
$$
其中分母是源关联，括号来自 $\cos^2(\theta_i-\theta_j)$。前面的 $r$ 由最后一条边给出，不参与 $\partial$，而 $k$ 条链边中只有一条参与。故
$$
 \frac{\operatorname{Cov}^{ij}(A_i,E_{ab})}{\mathbb E^{ij}E_{ab}}
 =\partial\log g-\frac{\beta r'}r+
 \frac{s^k}{1+s^k}\frac{\beta s'}s .                               \tag{10}
$$

为算环项，记 $r_n=I_{|n|}(\beta)/I_0(\beta)$。在顶点积分平衡环上的 Fourier 指标，得
$$
 g=\frac{\sum_{n\in\mathbb Z} r_{n-1}r_n^3}{\sum_{n\in\mathbb Z} r_n^4}.
$$
求 $\partial$ 时分子每项的 $r_{n-1}$ 和三个 $r_n$ 之一参与，分母每项有两个 $r_n$ 参与。令 $d=\beta r'/r$、$d_2=\beta s'/s$。由 Bessel 幂级数，$r_n=O(\beta^{|n|})$，$s=r^2/2+O(r^4)$，$d=1+O(r^2)$，$d_2=2+O(r^2)$。分子前几项为 $r+r^3+sr^3+O(r^7)$，前三项对数导数依次是 $d,d,d+d_2$。分母为 $1+2r^4+O(r^8)$。这些收敛级数在上述缩放导数下余项阶数不变。因此
$$
 \partial\log g-d
 =d_2 s r^2-4 d r^4+O(r^6)
 =-3r^4+O(r^6).
$$
在 $k\ge3$ 时，(10) 最后一项只有 $O(r^6)$，故充分小的正 $\beta$ 下左侧严格为负。反之，把四环改为从 $i$ 到 $a$ 的一条边，此时 $g=r$，(10) 仅余严格正的最后一项。两个例子也适用于以 $|z_a+z_b|^2$ 作为扰动。比较排除了对任意同质有限图直接使用带源协方差固定符号的最大值原理，未涉及整格点临界值的特殊几何。
