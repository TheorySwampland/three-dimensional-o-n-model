# 伸缩展开的每个系数都有真场全矩代表

**条件定理，研究推导待复核。** 三维最近邻临界自由 XY，$\beta_\chi$。假设[非零全格距磁极限 W](../normalization.md)及[标准柱曲率界 H](../../os/vector/twist.md)。由[真场伸缩展开](../separated/spectrum.md#直接插值行列式)，两端分离配对有离散有限秩展开。这里加强每个系数及余项的范数。另有[单盒 (P)](../entropy/grid.md#同一立方体的镜像二次式)时，每个系数都可以读在分隔球面的芽上。不需共形性或伸缩转移的自伴性。

## 条件期望的展开

取 $b=256$，$B_r$ 为开欧氏球，$\mathcal M$ 表真磁事件域。记
$$
 \mathcal I=\mathcal M(B_1),\quad
 \mathcal E=\mathcal M(\overline B_b^c),\quad
 K_n F=E[D_{b^{-n}}F\mid\mathcal E],\qquad
 K_n^*G=E[D_{b^n}G\mid\mathcal I] .
$$
$D_s$ 将 $\Phi$ 换成 $s^\Delta\Phi(s\,\cdot)$。两条件期望在真磁概率上计算，$F,G$ 分别属于 $\mathcal I,\mathcal E$。取复变量时按双线性配对记对偶。沿用所引定理的非零根 $\lambda$ 和次数 $j$，令 $d_\lambda=-\log_b|\lambda|$。有

* 每个固定的 $C_{\lambda,j}$ 都可写为有限和
$$
          C_{\lambda,j}(F,G)
                    = \sum_{a=1}^m E[u_a F]\,E[v_a G],
      \qquad
          u_a\in\bigcap_{p<\infty}L^p(\mathcal I),\quad
          v_a\in\bigcap_{p<\infty}L^p(\mathcal E).                 \tag{1}
$$
  后文用相同字母表示相应有限秩算子。特别，系数延拓到任意 $1<p_1,p_2<\infty$ 的两端配对上。
* 给定 $D>0$ 和 $1<p<r<\infty$，有
$$
 \boxed{\quad
  \left\|K_n F-\sum_{d_\lambda\le D}\sum_j
                     \lambda^n n^j C_{\lambda,j}F\right\|_p
                    \le C_{D,p,r} b^{-Dn}\|F\|_r .
       \quad}                                                       \tag{2}
$$
  对偶算子从外向内也有同一结论。取 $r>p$ 是实质限制，未证明 $p=r=2$ 时余项也在算子范数中下降。

### 先提取一根

在原定理中先把两端范数都取四次。固定 $\lambda,j$ 及 $F\in L^\infty(\mathcal I)$。给定 $A>0$，在模至少 $b^{-B}$ 的所有根上作[有限移位 Hermite 插值](../separated/response.md#常数项对应一个分离插入)，$B$ 充分大。具体地，取系数 $c_k(n)$，$0\le k\le k_B$，使每一个保留的 $\mu,\ell$ 满足
$$
        \sum_k c_k(n)\mu^k(n+k)^\ell
                   =\mathbf1_{\{\mu=\lambda,\ \ell=j\}} .
$$
将 $(n+k)^\ell$ 展成 $k$ 的幂，是对每个根的可逆三角变换，逆变换系数也是 $n$ 的多项式。其余为固定的合流 Vandermonde 矩阵。故可以取 $c_k(n)$ 为多项式。

令
$$
             H_n=\lambda^{-n}\sum_k c_k(n) K_{n+k}F .
$$
原展开给出
$$
  \|H_n-C_{\lambda,j}F\|_{4/3}\le C_A b^{-An}\|F\|_4,\qquad
  \|H_n\|_\infty\le C_A b^{(d_\lambda+1)n}\|F\|_\infty .             \tag{3}
$$
确实第一式是对全部外测四阶单位球取上确界，取 $B>A+d_\lambda$ 吸收多项式。第二式只用条件期望收缩，指数与 $A$ 无关。对 $H_{n+1}-H_n$ 在这两个范数间插值。任给 $4/3<p<\infty$，第一项的权重为 $4/(3p)>0$，故取 $A$ 充分大可使差在 $L^p$ 中几何可和，极限就是 (3) 中同一个系数。对 $K_n^*$ 也一样。

由有限秩，在有界内外测试中选出两列基测试 $F_i,G_k$，使矩阵 $[C_{\lambda,j}(F_i,G_k)]$ 可逆且大小为其秩。这只要先在四阶空间取表，再用有界函数稠密性。分别将 $C_{\lambda,j}(F_i,G)$、$C_{\lambda,j}(F,G_k)$ 与该逆阵相乘即得 (1)。

### 再将余项送入高矩

先处理 $r\ge4$，估计的目标范数可向上改为 $p>4/3$。以远大于 $D$ 的 $B$ 截断展开，余项 $R_{B,n}F$ 在 $L^{4/3}$ 中为 $O(b^{-Bn}\|F\|_r)$。由 (1) 及条件期望收缩，它在 $L^r$ 中为 $O_B(\|F\|_r)$。这里非零根均满足 $|\lambda|\le1$，单位圆根只有零次项，由 $K_n$ 的有界性和指数多项式唯一性立即得到。两界插值便给任意 $p<r$，只须 $B$ 取得足够大。将 $D<d_\lambda\le B$ 的有限多项移入余项仍有 (2)。

若 $1<p<r<4$，取 $1<u<p$，截断同一份 $B$。由 (1) 及收缩，余项从 $L^u$ 到 $L^u$ 一致有界。上一段对 $L^4$ 到 $L^{4-\epsilon}$ 可取得任意给定的衰减幂。更精确地，先在上一段把目标截断取为 $B_0$，得到从 $L^4$ 到 $L^{4-\epsilon}$ 的余项 $R_{B_0,n}$ 为 $O_{\epsilon,B_0}(b^{-B_0 n})$，再对这一份余项使用 $L^u$ 的平凡界。选 $0<\theta<1$ 使 $1/r=(1-\theta)/u+\theta/4$，取 $\epsilon>0$ 足够小使 $(1-\theta)/u+\theta/(4-\epsilon)<1/p$。对输入输出同时插值，$B_0\theta>D$ 即够。这里的算子插值也可对简单函数 $f,g$ 作三线定理，分别以 $f/|f|,g/|g|$ 乘以其模的仿射复幂，使插值点两模的指数均为一，再用稠密性。最后移回 $D$ 截断，得 (2)。

## 球面芽上的代表

以下再假设 (P)。对每个开球 $B_R$，令 $\mathcal G_R$ 是任意薄的双侧开球壳磁记录之交。[开缓冲分隔及零厚度结论](../entropy/domain.md#球面与立方体)给
$$
   \mathcal G_R=\mathcal M(B_R)\cap\mathcal M(\overline B_R^c),
   \qquad
   E[U\mid\mathcal M(\overline B_R^c)]=E[U\mid\mathcal G_R]
                        \quad(U\in L^1(\mathcal M(B_R))).
$$
交换内外也对。故 $K_nF$ 属于 $\mathcal G_b$，$K_n^*G$ 属于 $\mathcal G_1$。由 (3) 和有界逼近，(1) 的 $v_a,u_a$ 可以分别读在 $\mathcal G_b,\mathcal G_1$ 上。

给定 $F\in\bigcap_{p<\infty} L^p(\mathcal I)$，从外半径 $b$ 改到 $R=b^{1-m}$，$m\ge0$ 整数。相应的第 $\lambda,j$ 个外部条件期望系数是
$$
   V_{\lambda,j}^{R}
      =\lambda^{-m}\sum_{\ell\ge j}\binom{\ell}{j}(-m)^{\ell-j}
                        D_{b^{-m}}(C_{\lambda,\ell}F).
$$
这是将 $n$ 换为 $n-m$ 后的展开。于是 $V_{\lambda,j}^R$ 读在 $\mathcal G_R$ 上，且
$$
       \|V_{\lambda,j}^{R}\|_p
          \le C_{F,p,\lambda} R^{-d_\lambda}
                            (1+|\log R|)^{j_\lambda-j},             \tag{4}
$$
$j_\lambda$ 为该根的最高次数。条件到更大球外等于该球的同一系数，由条件期望的塔式与展开唯一性得到。对一般 $R$ 也可先在同阶的较小 $b$ 进半径取系数再投影，仍有 (4)。半径大于 $b$ 时也可按 $n-m$ 的同一公式取负整数 $m$。对中心作平移就得到任意位置的代表。

例如，取单枚积分一的磁窗，奇部首项的根为 $b^{-\Delta}$，系数为[点磁腿](../separated/spectrum.md#直接插值行列式)。由 (4) 可在每一球面芽上取成本 $C_p R^{-\Delta}$ 的点磁腿代表。一般根的多个点插入在互离小球上也能同时使用 (4)。具体地，先将各内端分别条件到自己的球面芽，由开壳分隔，和所有外部磁读数配对时可同时这样做。每一槽按 (2) 在任意固定阶范数中展开，于是只要球彼此留正距，各槽系数可独立提取和相乘。这个结论不涉及点碰撞的接触项。

还可允许所用 $F$ 有[全矩快降的局部展开](../separated/spectrum.md#对有尾部的局部变量使用展开)。在 (3) 中原始近似先截到内球的一小固定部分，截掉的尾在每个原始范数中可取任意幂小，归一后也如此。把无穷阶平凡界换成任意大的有限阶界，仍可在任一指定有限阶取得可和的差。或者逐层用 (4)，将第 $l$ 层先改到单位球，有关范数只多付 $b^{l d_\lambda}$ 及固定幂的 $1+l$，由快降求和。这里没有将球面芽识别为线性磁迹。
