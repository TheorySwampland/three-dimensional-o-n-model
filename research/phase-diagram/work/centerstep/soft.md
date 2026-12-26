# 大伸长的方向约束和真实场的曲率压力

**研究推导，待复核。** 沿用[全图的终点输运](dissipation.md)，$U=DT$，$y=T(x)$，$\delta=x-y$。记
$$
       D=U+U^{-1}-2I,\quad
       X=S+\mathbb E|\delta|^2,\qquad
       Y=S+\mathbb E\sum_e|\delta_e|^4 .
$$
至多 $O(S)$ 条边开关。$V_0,V_1$ 是两份负对数读数密度，$M_0=\nabla^2 V_0(x),M_1=\nabla^2 V_1(y)$。$B_a$ 仍把边读数送到单点场，$B_{a,i}$ 表示点 $i$ 的块行。两图的共同实坐标总数记为 $m$。本文 $C,c>0$ 可依赖固定的 $N,\beta$。

对 $H\ge2$ 取随机正矩阵 $P=U\mathbf1_{\{U>H\}}$。本页证明
$$
       \boxed{\quad
           \mathbb E\operatorname{Tr}(P M_0)
                  \le C\left(X/H^2+\sqrt{XY}\right).
       \quad}                                                       \tag{1}
$$
另一方面，对任一确定正半定矩阵 $Q$，只要求
$\max_i\operatorname{Tr}(B_{0,i}Q B_{0,i}^{\mathsf T})\le1$，则
$$
       \boxed{\qquad
         \mathbb E\exp\{c\operatorname{Tr}Q
                     -c'\operatorname{Tr}(Q M_0)\}\le1 .
          \qquad}                                                   \tag{2}
$$
这里 $c,c'$ 均严格正，不需要 $Q$ 的算子范数有界。故若 $Y=o(X)$，非常大的特征值仍贡献与 $X$ 同阶的迹，则它们在读数空间必须随样本变化以找到低曲率方向。末节给出一个只读空间振荡的必要条件。

## 取正谱投影

[导数耗散 (4)](dissipation.md#正的三阶导数项)可取任意光滑有界非降函数 $f$ 作 $u k'(u)=f(u)$，这里取在零附近为零的非负 $f$。完全同样的计算给
$$
 \mathbb E\operatorname{Tr}(U f(U) M_1)
  +\mathbb E\sum_{i,j,k}
     \frac{f^{[1]}(\lambda_i,\lambda_j)}{\lambda_j\lambda_k}
                                    |\psi_{ijk}|^2
       =\mathbb E\operatorname{Tr}(U^{-1}f(U) M_0).                \tag{3}
$$
$\lambda_i$ 是该点 $U$ 的特征值，三阶导数用相应特征基。无穷远截断仍按该文 (6)，因 $k$ 至多对数增长。取有界非降逼近 $f\uparrow\mathbf1_{u>H}$，非负项按 Fatou 保留异侧指标，得
$$
\begin{split}
  \mathbb E\operatorname{Tr}(P M_1)
   &+\mathbb E\sum_{\lambda_i>H\ge\lambda_j,\,k}
      \frac{\lambda_i+\lambda_j}
       {\lambda_i\lambda_j\lambda_k(\lambda_i-\lambda_j)}
                                         |\psi_{ijk}|^2\\
   &\le C X/H^2.                                                   \tag{4}
\end{split}
$$
右侧因 $\operatorname{Tr}P\le4\operatorname{Tr}D$ 及 $\mathbb E\operatorname{Tr}D\le C X$。若 $H$ 不在该点的谱上，异侧和也等于对高、低谱间的谱投影导数按
$(\lambda_i/\lambda_j-\lambda_j/\lambda_i)/\lambda_k$ 加权平方求和。

在 (4) 左侧可把 $M_1$ 换成 $M_0$，代价至多 $C\sqrt{XY}$。为此用[输运扩散 (3)](dissipation.md#单点结构)，对任意固定的邻近实坐标 $a,b$，令 $h=\delta_a^2+\delta_b^2$。由 $\mathbb E\mathscr L(h^2)=0$ 得
$$
         \mathbb E\,h(D_{aa}+D_{bb})
             \le\mathbb E\,h(|\delta_a \mathscr L\delta_a|
                                +|\delta_b\mathscr L\delta_b|).
$$
求和时可取任一固定半径内的所有对。右侧总和至多为 $C Y$，因为不靠近开关的坐标上 $\mathscr L\delta_a$ 由固定邻域的位移绝对值之和控制，靠近开关处直接用一致有界性。将 $\delta_a$ 单独平方作同样测试，得 $\mathbb E D_{aa}\le C$。由 (2) 所用场的局部结构，$M_1-M_0$ 的非零项只在同边及相邻边之间，且绝对值至多是附近位移绝对值之和乘常数，开关附近可另加常数。用 $|P_{ab}|\le (P_{aa}+P_{bb})/2$ 和 $P\preceq4D$，按 $D_{aa}$ 加权作 Cauchy 就得所称代价，故有 (1)。

## 确定位移的亲和度

以下只用一份图，略去下标 $0$。记 $p=e^{-V}$。对任意确定读数位移 $v$ 有
$$
        \int\sqrt{p(x)\,p(x+v)}\,dx\le e^{-c|v|^2}.                \tag{5}
$$
这不是[点场平移](shift.md#任意确定的有界位移)的重新记号。这里移动包括独立高斯项在内的整个读数密度，故可以直接在有限图上做，$v$ 不需大小限制。

令 $Z(t)=\int e^{-(1-t)V(x)-t V(x+v)}dx$，$0\le t\le1$。其对数的二阶导数为相应倾斜下 $V(x+v)-V(x)$ 的方差。对边 $e$，令 $b_e$ 是 $|v_f|$ 在 $e$ 和所有接触 $e$ 的边上的和。固定充分大的 $K$，只保留 $b_e\le K|v_e|$ 的边，至少保留总平方和的一半。因为 $\sum b_e^2\le C\sum |v_e|^2$。对保留边按邻接关系染固定种颜色，可再取一个匹配 $\mathcal I$，使 $\sum_{\mathcal I}|v_e|^2\ge c_0|v|^2$。

给定不在匹配中的读数后，余下各边条件独立。对 $e\in\mathcal I$，边读数 $x_e$ 的条件密度是均值 $-t v_e$ 的标准协方差高斯乘以某个对数 Lipschitz 常数至多 $2\sqrt\beta$ 的正函数再归一。因为只有两个单点配分依赖这条边。被测势差中依赖 $x_e$ 的部分为
$$
                 v_e\cdot x_e+\text{常数}+R_e(x_e),\qquad
                 |R_e|\le C b_e\le C K|v_e|.
$$
这由单点对数配分为一阶 Lipschitz 得到。以 $-t v_e$ 为中心，沿 $v_e$ 的单位方向正负各走固定的大距离，取两个单位球，球上被测值的间隔至少为 $|v_e|$。两球条件概率均有一致正下界，只依赖这个固定距离和对数 Lipschitz 常数。故本边给条件方差至少 $c_1 |v_e|^2$。匹配求和得 $(\log Z)''\ge c_2|v|^2$。两个端点均为一，遂得 (5)。

## 固定协方差的试探

取 $Q=\sum_j q_j e_j e_j^{\mathsf T}$ 的谱分解，以独立等概率符号 $\varepsilon_j$ 令
$$
                   v=\sqrt\eta\sum_j\varepsilon_j\sqrt{q_j}\,e_j .
$$
于是 $|v|^2=\eta\operatorname{Tr}Q$ **精确成立**。各点还满足
$$
      \mathbb E_\varepsilon|B_i v|^4
                \le 3\eta^2\left[\operatorname{Tr}
                                    (B_i Q B_i^{\mathsf T})\right]^2.
$$
单点对数配分的四阶导数一致有界，故逐点到三阶展开、先平均符号，得
$$
 \left|\mathbb E_\varepsilon[V(x+v)-V(x)]
             -\tfrac\eta2\operatorname{Tr}(Q\nabla^2 V(x))\right|
 \le C\eta^2\sum_i\left[\operatorname{Tr}(B_i Q B_i^{\mathsf T})\right]^2
 \le C_3\eta^2\operatorname{Tr}Q .
$$
用 (5) 后对符号应用 Jensen，取充分小且固定的 $\eta>0$ 即得 (2)。若 $Q$ 随样本改变，但仍满足同样的局部上界，令
$$
  \mathcal A(Q)=\left(\operatorname{Tr}Q,\ (B_i Q B_i^{\mathsf T})_i\right).
$$
按熵变分立得
$$
           c\mathbb E\operatorname{Tr}Q
             \le c'\mathbb E\operatorname{Tr}(Q M_0)
                                 +I(\mathcal A(Q);x).              \tag{6}
$$
这只收费局部矩阵记录，因为 $\operatorname{Tr}(Q M_0)$ 对 $Q$ 的依赖完全由该记录决定。连续记录的互信息可能无穷，实际可先取有损近似再用上式。

## 伸长方向必须在空间振荡

取整个保留外接段的长方柱，所有边按无删除的强度 $\beta$ 构造 $B_*$，令 $\Lambda=12\beta$。每边默认无周期，图在任意方向的长度均至少 $r$。对整数 $r$ 大于固定常数，有
$$
 \boxed{\quad
   \mathbb E\operatorname{Tr}P
    \le C\left(X/H^2+\sqrt{XY}+m e^{-c r^3}
                    +r^2\mathbb E\operatorname{Tr}
                           [(\Lambda I-B_*^{\mathsf T}B_*)P]\right).
   \quad}                                                          \tag{7}
$$
最后矩阵非负。交换两图同样可限制反向的高谱。若 $X\gtrsim L^2\log L$，取 $r$ 为充分大常数乘 $\log^{1/3}L$ 取整，则当 $Y=o(X)$ 时，超过趋于无穷阈值的谱每留下固定比例的质量，最后的空间代价至少是 $cX/\log^{2/3}L$。

为证 (7)，把 $V_0$ 中的 $B_0$ 换为 $B_*$，记所得 Hessian 为 $\widehat M$。只有开关附近有差，故 $\mathbb E|\operatorname{Tr} P(\widehat M-M_0)|\le C S$，这里用 $\mathbb E D_{aa}\le C$。置
$$
      A_i(x)=\nabla^2\log\Phi_N((B_*x)_i),\qquad
                  Q_i=B_{*,i}P B_{*,i}^{\mathsf T}.
$$
把柱分为各边长在 $[r,2r]$ 内的长方块 $D'$，先用下述块估计
$$
       \mathbb P_0\left\{
          \lambda_{\max}\left(\frac1{|D'|}\sum_{i\in D'} A_i\right)
                         > \Lambda^{-1}-c_4\right\}
                              \le C e^{-c_5|D'|}.                  \tag{8}
$$
这里一共只有两张接入面，每块与开关的固定邻域至多相交 $C r^2$ 个点。对任意固定单位向量 $u$，取边向量 $v$ 为块内两端都在的边取 $u$，其余取零。在 (2) 用 $Q=c_6 vv^{\mathsf T}$，其中 $c_6>0$ 小而固定。$\operatorname{Tr}Q=c_6(3|D'|+O(r^2))$。除外皮和接入面附近外，$(B_0 v)_i=6\sqrt\beta u$ 对块内成立，块外为零。故
$$
        \operatorname{Tr}(Q M_0)=c_6
           \left(3|D'|-36\beta\sum_{i\in D'} u^{\mathsf T}A_i u
                                                   +O(r^2)\right).
$$
用足够细的固定球面网，对每个网点用 (2) 和 Markov 即得 (8)。$c_4$ 可减半仍成立。

上式的坏块即使以该块的 $\sum\operatorname{Tr}Q_i$ 加权，总期望也至多 $C m e^{-c_7 r^3}$。事实上取该坏事件指示的 Lipschitz 上界 $f$，在将阈值降低 $c_4$ 以前即减至零。函数及其一阶弱导数都只在扩大坏事件内非零，逐坐标导数一致有界。用 $y=x-\delta$ 和 $|\delta_a|\le C$，分部得
$$
 \mathbb E[U_{aa} f]=\mathbb E f+
          \mathbb E[\delta_a(\partial_a f-f\partial_a V_0)] .
$$
读数分量的二阶矩一致有界，故由 (8) 右侧至多 $C e^{-c_7r^3}$。又 $P\preceq U$，而局部 $Q_i$ 的迹只用接触点 $i$ 的若干个对角元就可控制。求和即得。

最后在每块内把 $Q_i$ 替为块均值。以 $\|\cdot\|_1$ 表迹范数，块内误差总和按逐坐标望远镜至多为
$$
       C r\sum_{i\sim j}\|Q_i-Q_j\|_1
       \le C r\sqrt{\operatorname{Tr}P}\,
                \sqrt{\operatorname{Tr}[(\Lambda I-B_*^{\mathsf T}B_*)P]}.
$$
后一式将 $Q_i$ 写成 $W_i W_i^{\mathsf T}$，$W_i=B_{*,i}P^{1/2}$。用 Cauchy 及 $\sum_i\|W_i\|_{\rm HS}^2\le\Lambda\operatorname{Tr}P$ 即可，因为正图 Laplace 矩阵满足 $\beta\Delta\preceq\Lambda I-B_*B_*^{\mathsf T}$，从而
$\sum_{i\sim j}\|W_i-W_j\|_{\rm HS}^2\le (\Lambda/\beta)\operatorname{Tr}[(\Lambda I-B_*^{\mathsf T}B_*)P]$。在好块用 (8)，坏块用上述加权估计，得
$$
   \mathbb E\operatorname{Tr}(P\widehat M)
    \ge c_4\Lambda\,\mathbb E\operatorname{Tr}P
      - C m e^{-c_7 r^3}
      - C r\sqrt{\mathbb E\operatorname{Tr}P}\,
                \sqrt{\mathbb E\operatorname{Tr}[(\Lambda I-B_*^{\mathsf T}B_*)P]} .
$$
在此取 $c_4<\Lambda^{-1}$。以 (1) 和 Young 不等式完成 (7)。尚未证明抑制这种空间振荡所需的上界。
