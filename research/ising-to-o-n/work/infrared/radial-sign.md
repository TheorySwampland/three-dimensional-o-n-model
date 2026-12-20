# 有符号径向上界与两键正关联

取[回归核](regression.md)的有限维标记高斯场及其记号 $A,D,S,K,F,d,U,H$。其中 $d\ge0$，$U=Ad$，$H=Kd$，$F=\partial_tK|_{0}$ 对应 $D\mapsto D-tdd^\top$。取 $\alpha=N/2\ge1$。下文可先取严格正的 $d$，最后送到零坐标。记
$$
              T=HH^\top-F .
$$
对任意实列 $w$，简写 $X_w=\sum_i w_iX_i$。则
$$
 w^\top T w=\frac1{2N}\left[\frac{2}{N}
              (\mathbb E_S X_d\cdot X_w)^2
                   -\operatorname{Cov}_S(|X_d|^2,|X_w|^2)\right].
$$
对 $w\ge0$，这是[径向锐上界](../dimer-hit/cubic/minor.md)的问题。下面允许 $w$ 变号，从而能同时得到下界。

## 只需两点的正交差

固定一张图和 $d>0$。假设对每条正强度边 $ij$ 成立
$$
      \operatorname{Cov}_S\!\left(
             |X_d|^2,\left|\frac{X_i}{H_i}-\frac{X_j}{H_j}\right|^2
                                      \right)\le0.                    \tag{1}
$$
则对每个 $i$ 都有
$$
       F_{ii}\ge H_i^2\min_j\frac{d_j}{(D H)_j}>0 .                    \tag{2}
$$
事实上 $K$ 逐项非负，$H_i>0$。由[逐点分部 (3)](regression.md#一次分部与最小值原理)，$D K\ge I$ 逐项成立。取 $i$ 使 $m=F_{ii}/H_i^2$ 最小，则 (1) 给
$$
       \frac{F_{ij}}{H_iH_j}\ge\frac12
          \left(\frac{F_{ii}}{H_i^2}+\frac{F_{jj}}{H_j^2}\right)
          \ge m
$$
于各个邻点 $j$。由 $D$ 非对角元非正及 $(D F)_{ii}=d_i H_i$，有
$d_i H_i\le m H_i (D H)_i$。这给出 (2)。只需沿正强度边检验，且自动有 $F_{ij}\ge0$ 于这些边。

因此，若 (1) 对所有标记图成立，则令 $d\to e_b$ 后得出所有平方半径的两两正关联，进而得到[球面两键正关联](../continuity/permanent.md#等价定理)。对 (1) 的检验不需非负测试方向的额外假设。更强的 $T\succeq0$ 当然足够，但尚未证得。

## 积和式的逆导数

取标记不重复，先只保留标记行，写 $A$ 为标记行的主子矩阵。取
$$
 p=\operatorname{per}_{\alpha}(A),\qquad
 M_{ij}=\partial_{A_{ij}}\log p,
$$
求导时逐有向元独立，最后取对称值。则有以下实向量 Gram 公式，$R_i=|X_i|$，
$$
 \boxed{\quad
      M_{ij}=2\mathbb E_S \frac{X_i\cdot X_j}{R_i^2 R_j^2}
                +(N-2)\delta_{ij}\mathbb E_S R_i^{-2}.
 \quad}                                                             \tag{3}
$$
因为 $2^{|S|}p=\mathbb E\prod_{i\in S}R_i^2$，沿实对称协方差变化求导等价于对被积多项式作用一半的相应混合 Laplace 算子。异点得第一项，同点得 $N\mathbb E_S R_i^{-2}$。两个分母被标记消除，均可积。特别对 $N\ge2$ 矩阵 $M$ 正定。即使 $N=2$，任取非零实列 $c$，$\sum c_iX_i/R_i^2$ 亦不几乎处处为零，因高斯有满支撑。

令 $P=M^{-1}$，在标记行上限制 $U=Ad$。此处若原图有未标记点，用的是先在全图计算再限制的 $U$。于是 $A^{-1}U\ge0$，由精度的 Schur 补即得。写
$$
   Y_A(U)=\frac{UU^\top}{\alpha}+\partial_{UU^\top}P,\qquad
   Q_A(U)=\frac{MUU^\top M}{\alpha}-\partial_{UU^\top}M .
$$
则
$$
    Y_A(U)=P Q_A(U)P,\qquad
          w^\top T w=\alpha^{-1} V^\top Q_A(U)V,                       \tag{4}
$$
其中 $V$ 是全图高斯协方差乘 $w$ 后在标记行上的限制。后式由[两次秩一微分 (2)](../dimer-hit/cubic/minor.md#抵消自由高斯项)给出，代数并未使用 $w$ 的符号。当要求 $T\succeq0$ 时，$V$ 遍及全部实空间。故下式是足够检验的符号组合，
$$
            Y_A(U)_{ij}\le0\ (i\ne j),\qquad Y_A(U) M U\ge0 .          \tag{5}
$$
确实只需取 $U$ 严格正，$M U$ 逐项严格正，由其作对角合同便成为带非负接地的图 Laplace 矩阵。这一检验仍然开放。重复标记可用[克隆极限](../dimer-hit/cubic/minor.md#固定半径极限)处理。

### 两个标记

对 $|S|=2$，$Q_A(U)\succeq0$ 对所有实 $\alpha\ge1$ 成立。作正对角合同归一至 $U=\mathbf1$，记
$$
        A=\begin{pmatrix}a&c\\c&b\end{pmatrix},\quad
              a,b\ge c\ge0,\quad L=\alpha ab+c^2.
$$
由 $M=L^{-1}\begin{pmatrix}\alpha b&c\\c&\alpha a\end{pmatrix}$ 直接微分，有
$$
   \frac{\alpha L^2}{\alpha+1}Q_A(U)=
   \begin{pmatrix}
      (\alpha b+c)^2-\alpha c^2 & c(\alpha(a+b)+c)\\
      c(\alpha(a+b)+c) & (\alpha a+c)^2-\alpha c^2
   \end{pmatrix}.
$$
按 $1/(\alpha b+c),1/(\alpha a+c)$ 做对角合同。记 $x=c/(\alpha b+c)$，$y=c/(\alpha a+c)$。新对角元为 $1-\alpha x^2,1-\alpha y^2$，非对角元 $x+y-xy$。因 $x,y\in[0,1/(\alpha+1)]$，每个对角元减非对角元至少为 $\alpha(\alpha-1)/(\alpha+1)^2$。这给出半正定性，也说明在两点趋向完全相同的极限里，要求一般 $\alpha<1$ 的全空间半正定会失败。

## 两分量的全纯公式

取 $\alpha=1$，令 $z,w$ 为独立中心圆复高斯向量，协方差均为 $A$。用全纯导数和 $L^2$ 内积，写
$$
 f(z)=\prod_i z_i,\quad f_U=D_U f,\quad f_V=D_V f,\quad
                          f_{UV}=D_U D_V f .
$$
则 $p=\|f\|^2$，$p U^\top MV=\langle f_U,f_V\rangle$，且
$\partial_{UU^\top}\partial_{VV^\top}p=\|f_{UV}\|^2$。这由在协方差中增加独立复高斯后展开得到。故
$$
       p^2 V^\top Q_A(U)V
         =\|f_U\|^2\|f_V\|^2+|\langle f_U,f_V\rangle|^2
                       -\|f\|^2\|f_{UV}\|^2 .                        \tag{6}
$$

令 $a=(z+w)/\sqrt2$，$b=(z-w)/(\mathrm i\sqrt2)$。它们仍独立同分布，且
$$
    G(a,b)=2^{-|S|}\prod_i(a_i^2+b_i^2)=f(z)f(w).
$$
于是
$$
       \boxed{\quad p^2 V^\top Q_A(U)V
          = 2\langle D_{a,U}D_{a,V}G,\ D_{b,U}D_{b,V}G\rangle .\quad} \tag{7}
$$
事实上左侧对应两组二次导数的混合内积。将
$B=f_U\otimes f_V+f_V\otimes f_U$，
$C=f_{UV}\otimes f+f\otimes f_{UV}$，
则右侧两项微分分别是 $(B+C)/2,(B-C)/2$。不同全纯次数的各项正交，所以等于 (6)。

特别对 $U\ge0$，(7) 给出 $Q_A(U)$ **逐项**非负。将 $V_i V_j$ 的每一项单独展开，两份多项式的系数都非负，匹配中使用的 $A$ 元也都非负。这一步只需协方差逐项非负。尚缺的是有符号 $V$ 的比较，即证明交换两列的内积在这些二次导数的线性包上非负。


## 三个标记的加强界

若 $A$ 阶数不超过三且 $A^{-1}U\ge0$，对所有实 $\alpha\ge1$ 有
$$
 \boxed{\qquad
 Q_A(U)-\left(1+\frac1\alpha\right)
  M\operatorname{diag}(U_i^2)M \succeq0 .
 \qquad}                                                             \tag{8}
$$
左侧矩阵也逐项非负。对角 $A$ 时为等式。此处 $p,M,Q$ 取积和式定义，无须用到整数个分量。下面是一个有限的整数多项式证明。

由正对角合同可先假定 $U=\mathbf1$，含零坐标的情况由 $U+\epsilon A\mathbf1$ 逼近。因为 $A^{-1}$ 是 $M$ 矩阵，单点 Schur 余协方差非负，故 $A_{ij} A_{ik}\le A_{ii} A_{jk}$。对 $k$ 乘 $(A^{-1}\mathbf1)_k$ 求和即给 $A_{ij}\le A_{ii}$。矩阵有零非对角元时先加微小的 $\epsilon\mathbf1\mathbf1^\top$。由秩一逆公式，精度的非对角元不增，且精度乘 $\mathbf1$ 只乘以一个正常数。至多两阶时可先直和独立坐标达到三阶，需注意在 $\mathbf1\mathbf1^\top$ 微分下旧块内元素的导数不变。因为置换跨出旧块就至少要两条跨块弧，对旧块求导后仍然如此。

将三个非对角元排序，缩放 $A$ 使最小非对角元为一。将 $A$ 全体元素加同一个形式变量 $h$，所得阵写为
$$
    \begin{pmatrix}a&x&y\\x&b&z\\y&z&c\end{pmatrix},
\quad
\begin{aligned}
 x&=1+h,& y&=1+s+h,& z&=1+s+t+h,\\
 a&=y+r,& b&=z+u,& c&=(1+s)(1+s+t)+v+h.
\end{aligned}
$$
这里 $s,t,r,u,v$ 均非负，$v$ 的符号来自 $A_{13} A_{23}\le A_{33} A_{12}$。取 $\alpha=1+k$。置 $p_0=p/\alpha$，$G=p_0 M$，$R=G\mathbf1$。则
$$
   p_0=\alpha^2 a b c+\alpha(a z^2+b y^2+c x^2)+2xyz.
$$
例如 $G_{11}=\alpha^2bc+\alpha z^2$，$G_{12}=\alpha c x+y z$。在 $h=0$，(8) 左侧乘 $\alpha p_0^2$ 得
$$
         R R^\top +\alpha(G \partial_h p_0-p_0\partial_h G)
                                  -(\alpha+1)G^2 .
$$
[整数展开](signed_minor.py)逐项验证该阵每个元素及每个主子式均为 $k,s,t,r,u,v$ 的非负系数多项式。上三角按行各元素的非零项数为 $285,156,172,270,188,235$，三个二阶主子式依次为 $6187,5575,5222$ 项，行列式为 $41472$ 项。这证明 (8)。三阶限制仍在，不能据此经不受限的重复标记得到球面两键结论。
