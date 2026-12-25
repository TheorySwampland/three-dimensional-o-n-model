# 三分量两处读数的算子上界

研究推导，待复核。在[三分量的算子比较](qubit.md#加一枚读数)中沿用 $P_s=(I+s\cdot\boldsymbol\sigma)/2$、$K_b$、$a_b$、$R_b$。以下均为任意有限零场铁磁图，不要求树形。旧槽所在点为 $u,v$，新槽在 $o$。记 $G_{ij}=\langle s_i\cdot s_j\rangle$。

* 若旧槽总数至多二，则
  $$
                  R_{b+e_o}\preceq R_b\otimes I .                    \tag{1}
  $$
  允许重合点。
* 若 $b=m e_u+m e_v$，$m$ 任意，$u\ne v$，给定两端自旋后 $o$ 点的条件均值是两端向量和的标量倍数，并且 $G_{uv}\le 1/9$，则 (1) 也成立。均值条件在图有固定 $o$、交换 $u,v$ 的保强度自同构时自动满足。数值条件可以改为去掉直边后两端角核在 $-1$ 的对数导数至多 $1/2$。

比较允许用任意半正定矩阵同时读旧槽和新槽。第二条可用于有很多圈但两处读数相距很远的图；若有多处读数，此处没有同时控制它们。

## 旧槽总数至多二

无旧槽平凡。只有一枚旧槽时，整体旋转平均给
$$
            R_{e_u+e_o}
        =\frac{3I+G_{uo}\boldsymbol\sigma_u\cdot\boldsymbol\sigma_o}
                   {3+G_{uo}}\preceq I ,
$$
因为两位上的 $\boldsymbol\sigma_u\cdot\boldsymbol\sigma_o=2T_{uo}-I$，$T_{uo}$ 为换位。即使物理点重合，槽也按不同位置编号。

对两枚旧槽，记
$$
                  a=G_{uo},\qquad b'=G_{vo},\qquad c=G_{uv}.
$$
三次矩由共同反号为零。代入二次矩后，(1) 等价于
$$
     a(I-T_{uo})+b'(I-T_{vo})
                \succeq \frac{c(a+b')}{3+c}(I-T_{uv}).
$$
在三枚槽的计算基上按第二个符号的个数分块。零与三个符号时两边为零；一个或两个符号时都是三点加权图的 Laplace 矩阵。只须
$$
                  c(a+b')^2\le(3+c)ab'.
$$
由[单点固定后的逐项非负](ratio.md#零场核的下界)，有 $a\ge cb',\ b'\ge ca$，重合时直接成立。因此 $c(a^2+ab'+b'^2)\le(2+c)ab'\le3ab'$。

## 对称端点的任意等重数

写 $x=s_u\cdot s_v$，$t=\sqrt{(1+x)/2}$，$n=(s_u+s_v)/(2t)$。除去零测端点，按假设有
$$
                  \mathbb E[s_o\mid s_u,s_v]=H(t)n .
$$
先证 $H$ 非负且不减。按照[两端极点分解](ratio.md#条件均值的正极点分解)，将条件均值及其交换两端后的表达式取平均，得到 $H$ 为下列函数的非负线性组合的一致极限，
$$
                           \frac{t}{1+\lambda t^2},\qquad \lambda\ge0.
$$
确实常数向量和另一端单位向量取平均给 $t$，极点 $z/(1+r z)$ 与交换项取平均在 $n$ 上的投影是 $(1+r)t/[(1-r)^2+4r t^2]$。于是 $\lambda=4r/(1-r)^2$，并且有限近似角核包含因子 $1+\lambda t^2$。

若角核在 $-1$ 的对数导数至多 $1/2$，则由[各极点的上界](triangle.md#角核的证明)，所有 $\lambda$ 一致至多 $1+o(1)$。也可只用 $G_{uv}\le1/9$。在三分量中 $t^2$ 的先验在 $[0,1]$ 均匀，乘单因子 $1+\lambda t^2$ 后，$x=2t^2-1$ 的均值是 $\lambda/(6+3\lambda)$。补回其它角核因子与直边均只会使均值增加，故同样有 $\lambda\le1+o(1)$。当 $\lambda\le1$，$t/(1+\lambda t^2)$ 在 $[0,1]$ 不减。逼近时系数之和有界，可在 $t=1$ 处检查，故截去超过一的 $o(1)$ 量不改变极限。得到所需单调性。

### 旧槽的总角动量

旧槽限制到两个各自完全对称的空间即可，正交补上两侧均为零。以 $p,q$ 表示两端的单位二态自旋量。旧槽空间
$\mathrm{Sym}^m\mathbb C^2\otimes\mathrm{Sym}^m\mathbb C^2$
分解为每个整数总角动量 $j=0,\ldots,m$ 各一份。相应最高权向量在 $p,q$ 上的取值正比于
$$
               \det(p,q)^{m-j}p_0^j q_0^j .                        \tag{2}
$$
这是[两向量多项式的分解](../../../ising-to-o-n/work/longitudinal-zero/spinor.md#两向量多项式的分解)。交换两边在第 $j$ 块上为符号 $(-1)^{m-j}$。$K_b$ 在每一块都是标量。

记
$$
       D=\mu\left[(P_{s_u}^{\otimes m}\otimes P_{s_v}^{\otimes m})
                                \otimes(s_o\cdot\boldsymbol\sigma)\right].
$$
$D$ 关于总旋转不变，且由条件均值假设，它与旧两端交换对易。将第 $j$ 块接上一枚二态槽后，只出现 $j+1/2,j-1/2$，$j=0$ 时只出现前者。这也可直接用上述两向量分解，两个次数分别为 $2j,1$。两块不同的旧角动量若能耦合到相同新角动量，旧角动量必相邻，交换符号相反。故 $D$ 不混合任何两个旧块，在第 $j$ 块的两个新角动量上分别为标量。对新槽取偏迹给零，所以两个标量按维数 $2j+2,2j$ 加权的和为零，$j=0$ 时该块为零。

### 最大特征值

在旧第 $j$ 块及新正向最高权槽上，$D$ 与 $K_b\otimes I$ 的标量比记为 $M_j$。它是新总角动量 $j+1/2$ 处的比。若 $M_j\ge0$，另一比非正。用 $X_u=|p_0|^2,\ X_v=|q_0|^2$，由 (2) 得
$$
  M_j=
     \frac{\langle (s_o\cdot e)(1-t^2)^{m-j}X_u^j X_v^j\rangle}
          {\langle(1-t^2)^{m-j}X_u^j X_v^j\rangle}.
$$
其中 $e$ 是第一基向量所指的球面方向。给定 $t$ 后先作共同旋转。写
$$
  S_j(t)=\sum_{k=0}^{j}\binom jk^2 t^{2k},\qquad
  B_j(t)=\frac{\sum_{k=0}^{j-1}\binom jk\binom j{k+1} t^{2k+1}}{S_j(t)}.
$$
旋转均值 $\mathbb E[X_u^jX_v^j\mid t]$ 是正常数乘 $S_j(t)$，且在乘 $X_u^j X_v^j$ 后，$n\cdot e$ 的条件均值为 $B_j(t)$。第一式是[对称张量范数](../../../ising-to-o-n/work/longitudinal-zero/spinor.md#两向量多项式的分解)除以 $2j+1$。第二式只需用同一公式算 $X_u^{j+1} X_v^j$ 与 $X_u^j X_v^j$ 的积分之比，减去 $1/2$ 再乘 $2/t$。因为两边对称，$n\cdot e=(X_u+X_v-1)/t$。

$B_j(t)$ 还是圆周上以 $(1+t^2+2t\cos\theta)^j$ 为权的 $\cos\theta$ 均值，由二项式展开即知。故它非负，且随 $j$ 和 $0\le t\le1$ 分别不减，后者用 $2t/(1+t^2)$ 不减。于是 $M_j$ 等于 $H(t) B_j(t)$ 在按 $(1-t^2)^{m-j} S_j(t)$ 增权后的均值，特别 $M_j\ge0$。又
$$
                (1-t^2)^{m-j} S_j(t)/S_m(t)
$$
随 $t$ 不增，因为 $\binom jk/\binom mk$ 随 $k$ 不增。故先将 $B_j$ 换成 $B_m$，再用 $H B_m$ 的单调性，得 $M_j\le M_m$。最后 $K_{b+e_o}=(K_b\otimes I+D)/2$，且 $a_{b+e_o}/a_b=(1+M_m)/2$，这就证明了 (1)。
