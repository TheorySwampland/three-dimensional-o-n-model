# 含噪边读数与任意外图的异常点估计

考虑三维零场单位球面铁磁模型，$N\ge 3$，$0<\beta<\infty$。写 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$\pi_\beta$ 是[唯一同时平移不变和内部正交不变的 Gibbs 态](../continuity/sphere.md)。$d$ 是任一局部弱拓扑相容的有界度量，$\eta_x$ 表示将根移至 $x$ 后的律。

**结论。** 设 $\eta$ 是[零场可逼近态](../os/vector/fixed.md)，或是一张有限零场铁磁图的 Gibbs 律，后者在 $Q_{8R+1}$ 内保持原格和原耦合，盒外任意延拓。对每个 $\epsilon>0$，
$$
 \#\{x\in Q_R:d(\eta_x,\pi_\beta)\ge\epsilon\}
   \le C_{\epsilon,\beta,N,d}\,R\log^2(2R).                           \tag{1}
$$
方盒可任意平移。特别地，若可逼近态在两个线性无关平移下不变，就等于 $\pi_\beta$。否则一个异常点的平移轨道在大方盒内就有至少 $cR^2$ 个同样异常的点。

[普通自由立方体](lateral.md#真正自由立方体中的异常点总数)可直接用转移算子。这里给出把这种局部估计传过任意零场外图的方法。它还给出内区某个联合观测的对数密度比界。$N=3$ 时下文的 $\log^2(2R)$ 均可去掉。小分量数另见[深内点](positive.md#回到零场)。

## 一个精确的观测通道

固定 $N-3$ 维子空间 $E$，记录各点的投影 $p_i=P_E s_i$。另选内区中若干条不同的最近邻旧边，附上实标记 $r_e\ge0$。给定自旋后各标记独立。对边 $e=ij$ 令 $u_e=1+s_i\cdot s_j$，任选 $0<a_e\le\beta$。取标准 $N$ 维高斯向量的长度律 $\rho$ 为参考概率，条件密度为
$$
 B_a(u,r)=e^{-au}\Phi_N(\sqrt{2au}\,r),\qquad
 \Phi_N(t)=\int_{S^{N-1}}e^{t\sigma_1}\,d\omega(\sigma).
                                                                    \tag{2}
$$
其积分为一，因为高斯矩母函数给 $\int\Phi_N(\sqrt{2au}\,r)\,d\rho(r)=e^{au}$。这一分解与[两段路径补偿](../embedding/defect.md#两段路径的补偿)有关，此处用固定时间的高斯半径。给定 $r$，乘以 (2) 恰好把旧边强度减至 $\beta-a$，再加一条两段路径，其两条边强度均为 $\sqrt a\,r$，积分掉中点并乘常数 $e^{-a}$。

令 $\eta,\nu$ 是满足开头条件的两张图或两个态，可混用。在 $Q_{2R}$ 内同时记录任意多个上述投影和边标记。若 $\widehat\eta,\widehat\nu$ 是它们的联合律，则
$$
 \left|\log\frac{d\widehat\eta}{d\widehat\nu}\right|
 \le C_{N,\beta} R\log^2(2R).                                        \tag{3}
$$
事实上固定全部 $r_e$，再在投影点乘积地加入 $\exp(-m|p_i-v_i|^2)$，应用[内外改动交比](center.md#任意内图变更的自由能比较)式 (7)–(8)。此处新增单点对数权是 $E$ 上的凹函数。两测度下联合期望比均有相应上下界，且常数与 $m,v,r$ 无关。乘适当高斯归一化常数，积分任意非负连续紧支测试 $F(v,r)$，再令 $m\to\infty$，就得 (3)。$N=3$ 时投影为空，故可直接用无对数的交比。

## 两层的反对称测试

取水平矩形 $S$，两层变量 $x,y$，对 $S\times\{0,1\}$ 的全部内边作 (2)，竖边取 $a=\beta$，水平边取 $a=\beta/8$。令 $H(p,r)$ 是投影多项式乘以标记的连续紧支函数的有限实线性组合，交换两层后变号。写
$$
 D(x,y)=\mathbb E[H(p,r)\mid x,y],\qquad
 C_S(x,y)=\exp\!\left(\beta\sum_{i\in S}x_i\cdot y_i\right).
$$
则存在有界实反对称算子 $L$，使得逐点乘积核 $C_S D$ 有分解
$$
 C_S(x,y)D(x,y)=\langle \Psi(x),L\Psi(y)\rangle,\qquad
 \Psi(x)_\alpha=\frac{\beta^{|\alpha|/2}x^\alpha}{\sqrt{\alpha!}} .     \tag{4}
$$
这里多指标走遍 $N|S|$ 个实坐标，$\langle\Psi(x),\Psi(y)\rangle=C_S(x,y)$。

验证 (4)。把 (2) 中 $\Phi_N$ 写成辅助方向积分。竖边指数 $-\beta x_i\cdot y_i$ 恰好消去 $C_S$。余下每层各有一个多项式乘以
$$
  \exp\left(-a\sum_{ij\subset S,\ i\sim j}x_i\cdot x_j+b\cdot x\right).
$$
求和每边一次，$b$ 在标记的支撑上一致有界。该函数是 $\langle v,\Psi(x)\rangle$，且 $\|v\|$ 一致有界。的确，把坐标复化为 $z\in\mathbb C^{N|S|}$，按乘积概率密度 $(\beta/\pi)^{N|S|} e^{-\beta |z|^2}$ 积分其模方，得到归一化幂展开的系数平方和。此等式也可逐坐标先作角向 Parseval，再作径向积分。因水平度至多四，二次指数取模平方后至多 $e^{4a|z|^2}$，$4a<\beta$。于是各方向和标记的积分是范数有界的秩一算子积分。最后取反对称部即可。

对这个固定 $D$ 的平移 $D_j$，有
$$
 \boxed{\displaystyle
   \sum_{j\in Q_R}|\eta(D_j)|^2\le C_{D,\beta,N}R\log^2(2R).}        \tag{5}
$$
只需 $R$ 充分大，此时测试均在 $Q_{2R}$ 内。将平移分成固定多个子格，使每组的两层窗两两不交。对一组，令 $t_j$ 一致充分小，任取符号，使 $1+t_j H_j\ge 1/2$。由 (3) 和标记的条件独立性，用普通自由盒 $\gamma=\gamma^0_{8R+1}$ 比较，
$$
 \log\eta\!\left(\prod_j(1+t_jD_j)\right)
 \le C R\log^2(2R)+
     \log\gamma\!\left(\prod_j(1+t_j D_j)\right).
$$
由 (4)，每块的转移核改动在特征空间上是插入 $I+t_j L$，范数至多 $\exp(t_j^2\|L\|^2/2)$。把各块的特征映射取张量积，两端乘层内半权，原映射的范数平方正是完整转移的范数。故[自由盒的转移比较](lateral.md#真正自由立方体中的异常点总数)逐字给第二项上界 $C_D\sum_j t_j^2+C R\log^2(2R)$。左侧用 Jensen 及 $\log(1+tD)\ge tD-C_Dt^2$，取 $t_j=\delta\eta(D_j)$ 且 $\delta>0$ 固定充分小，得到 (5)。

## 从边标记恢复近邻内积

在固定两层窗上若全部上述反对称测试期望为零，则投影、标记联合律对换层不变。紧支测试和投影多项式足以区分概率律。由 (2)，对任意投影多项式 $f$，
$$
 \mathbb E\left[f(p)\prod_e e^{-a_e u_e}
                  \Phi_N(\sqrt{2a_e u_e}\,r_e)\right]
$$
与换层后的表达式对所有 $r_e\ge0$ 相同，因二者连续且 $\rho$ 有满支撑。按每个 $r_e$ 的偶次幂展开，所有阶的相应系数都是严格正常数乘以 $\mathbb E[f(p)e^{-\sum_e a_e u_e}\prod_e u_e^{k_e}]$。紧集上多项式稠密，再消去严格正的共同因子，得到投影和**真实近邻内积**的联合律也对换层不变。

## 余下三坐标的刚性

下证一条有限维事实。设 $V=\{0,1\}\times\{0,1,2\}\times\{0,1,2,3\}$。把 $24$ 个三维向量作行排成矩阵 $X$。除去一个真代数集后，向量各自的平方长度及所有格近邻的内积，确定整个 $XX^\top$。这里是全局确定，即有同样数据的另一组向量无须另加一般位置条件。下证采用[应力矩阵方法](https://arxiv.org/abs/0710.0926)，给出本窗的独立有限验证。

记 $F(X)$ 为上述 $24+46=70$ 项数据。它们之间有一个非零多项式关系 $P(F(X))=0$。事实上前三行线性独立时，全部内积都是前三行的六个内积和其余各行与前三行的 $21\times3$ 个内积的有理函数，共 $69$ 个参数。取次数最低的非零关系，则 $w=\nabla P(F(X))$ 对一般 $X$ 非零，否则某个非零偏导数就是次数更低的关系。记 $A(X)$ 为 $F$ 的转置 Jacobi 矩阵，$A(X)w=0$。将 $w$ 在非对角边对称填入 $24\times24$ 矩阵 $M$，对角填 $2w_{ii}$，其余填零，则
$$
 A(X)w=0\quad\Longleftrightarrow\quad MX=0.
$$

对一般 $X$，$A$ 秩为 $69$，其任意非零零向量给出的 $M$ 秩为 $21$。上界分别来自上面的关系和 $MX=0$。下界由如下模 $1009$ 的小证书给出。顶点按字典序从零编号，数据按 $i\le j$ 的字典序，$A$ 的行按 $3i+l$ 排列。取 $X_{il}=2^{(3i+l+1)^3}$，$0\le l\le2$。在 $A$ 中删去行 $68,70,71$ 和最后一列，所得行列式模 $1009$ 为 $4$。以最后一个分量为一解零向量，$M$ 左上 $21$ 阶行列式为 $405$。由 Cramer 公式，分母非零时该小行列式是 $X$ 的有理函数，模素数非零即保证其分子不恒为零。以下为可复算的完整证书。

```python
from itertools import product

p = 1009
V = list(product(range(2), range(3), range(4)))
E = [(i, j) for i in range(24) for j in range(i, 24)
     if sum(abs(u-v) for u, v in zip(V[i], V[j])) <= 1]
X = [[pow(2, (3*i+l+1)**3, p) for l in range(3)] for i in range(24)]
A = [[(k == i)*X[j][l] + (k == j)*X[i][l] for i, j in E]
     for k in range(24) for l in range(3)]

def reduce_square(B):
    d = 1
    for j in range(len(B)):
        i = next(i for i in range(j, len(B)) if B[i][j] % p)
        B[i], B[j] = B[j], B[i]
        d = d * (1 if i == j else -1) * B[j][j] % p
        t = pow(B[j][j], -1, p)
        B[j] = [t*x % p for x in B[j]]
        for i in range(len(B)):
            if i != j:
                t = B[i][j]
                B[i] = [(x-t*y) % p for x, y in zip(B[i], B[j])]
    return d

B = [r[:] for j, r in enumerate(A) if j not in (68, 70, 71)]
assert reduce_square(B) == 4
w = [-r[-1] % p for r in B] + [1]
assert all(sum(x*y for x, y in zip(r, w)) % p == 0 for r in A)
M = [[0]*24 for _ in V]
for (i, j), t in zip(E, w):
    M[i][j] += t
    M[j][i] += t
assert reduce_square([r[:21] for r in M[:21]]) == 405
```

若 $F(Y)=F(X)$，则 $\nabla P(F(Y))$ 与上述 $w$ 一样。对 $Y$ 处的恒等式求导给 $MY=0$。因此 $Y=XB$，$B$ 为某个三阶方阵。对角读数给每一行 $x_i(BB^\top-I)x_i^\top=0$。一般位置的前六行外积张成对称三阶矩阵空间，这可用三个坐标向量及其两两之和验证。所以 $BB^\top=I$，得证。

## 完成局部重建

给定 $p_i$ 及近邻内积，就知道余下三坐标的平方长度和近邻内积。$N>3$ 时它们的有限维律相对于 Lebesgue 测度绝对连续，因为单点球面律的三坐标边缘如此，有限块 Gibbs 条件律有界。$N=3$ 时可先独立给每个三维向量乘一个正的连续随机半径，令其在 $[1,2]$ 上均匀。此时加权后的所需输入读数仍全部已知，且新矩阵有绝对连续律。刚性结论后再除去各自半径即可。

在更大的两层矩形窗内逐个移动 $2\times3\times4$ 窗，相邻矩形的公共部分含三个一般位置的三维向量，故确定的共同正交变换彼此相同。于是投影、旧边内积确定两层全部自旋，至多差一个作用于 $E^\perp$ 的共同正交变换。可测性也可由紧性直接看出，每个缺失内积在数据纤维上的最大值上半连续，且在上述满测度情形恰是该内积。内部正交不变的态下，将任意连续读数按这个共同正交群平均即可恢复期望。故上面的换层对称性是完整两层联合律的对称性。

若一个内部正交不变 Gibbs 态消去所有方向、位置及两层窗的这些反对称测试，由[坐标消层](../continuity/plane.md#把一般半空间测试移到邻层)可知它关于全部半整面反射不变，故有二步平移不变性。[有限指标周期消失](../continuity/glue.md#两份按尾事件对齐的自旋)推出全平移不变，故等于 $\pi_\beta$。最后在距 $\pi_\beta$ 至少 $\epsilon$ 的内部正交不变 Gibbs 态的紧集上取有限个见证测试，阈值统一为某个正数。对任意充分大的有限外图内区根同样可用阈值减半的这组测试，否则取局部弱极限矛盾。如[自由盒异常点数](lateral.md#真正自由立方体中的异常点总数)，对该有限组使用 (5) 便得 (1)。固定平移量只需在选择测试片时多留固定宽度，所有标记仍在 $Q_{2R}$ 内。

(3) 比较的是保留投影并加入独立噪声后的读数。可逆识别联合律不表示消去噪声后还保持同一个密度比。(1) 也尚未排除预先指定的单个异常根。
