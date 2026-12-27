# 一张单列极值图若加一点也不改善，则邻边的二阶响应至多秩二

**研究推导，待复核。** 接[有限图极值的收缩](collapse.md)。本页是必要条件，明确要求多一个点时同一最佳比值仍为上界。只要这种极值图存在，便在每个星形邻域得到极强的秩约束。未假设有限点数的上确界必会稳定。

## 极值和一阶条件

取 $d\ge3$，$p=d-1$，有限图的单位自旋记为 $s_i$，$G_{ij}=s_i\cdot s_j$，行阵为 $U$。设某张 $n$ 点图和实对称测试 $A$ 达到比值 $r>2p/(d^2-2)$，且所有至多 $n$ 点的图和测试均不超过 $r$。写
$$
 S=U^{\mathsf T} A U,\quad C=\operatorname{tr} S,\quad
 \ell=\frac{p}{dr},\quad \alpha=\ell+\frac1d,\qquad
 \mathcal D=E\operatorname{tr} S^2-\alpha E C^2+\ell (EC)^2.
$$
于是 $\mathcal D\ge0$，在所取极值处为零。记
$$
       T=S-(\alpha C-\ell EC)I,\qquad
       D=\operatorname{tr} S^2-\alpha C^2+
                             2\ell(EC) C-\ell(EC)^2 .
$$
$ED=0$。对 $A$ 及每个键的一阶导数给
$$
        E[U T U^{\mathsf T}]=0,\qquad
        L_{jk}:=E[D G_{jk}]\ge0,\quad
        L_{jk}=0\quad (j=k\ \text{或}\ J_{jk}>0).
                                                                    \tag{1}
$$
这里没有要求原图的测试支于实际键，第一式对任意位置对成立。

## 结论

另假设所有至多 $n+1$ 点的铁磁图仍满足同一比值上界 $r$。固定一点 $i$，$j,k$ 只走它的正强度邻点，写
$$
             a_j=\operatorname{Cov}(C,G_{ij}),\qquad
       Q_{jk}=E[D G_{ij}G_{ik}]+2\ell\,a_j a_k .
$$
则
$$
   \boxed{\quad
       0\preceq Q\preceq L+2\ell aa^{\mathsf T},\qquad
              \operatorname{rank}(L+2\ell aa^{\mathsf T})\le2 .
               \quad}                                              \tag{2}
$$
$L$ 只取邻点的主子矩阵。更确切地，存在一个只读该星的 $0\le u\le4\ell$ 使
$$
                  L_{jk}=u\,(-a_j a_k)_+ .
                                                                    \tag{3}
$$
特别，若邻点间全有正键，或 $a$ 同号，则 $Q$ 秩至多一。

将 $Q$ 读成键强 Hessian 时需注意它是对 $\mathcal D$ 固定 $A$ 的导数。从所有星汇总，若两条共端点的正键 $e,f$ 满足
$\operatorname{Cov}(C,G_e),\operatorname{Cov}(C,G_f)$ 同为严格正或同为严格负，则整张正键 Hessian 的对应两列除以各自的这个协方差后相同。因而可沿同号的键链传递。若某正键的上述协方差为零，那一列为零。

## 用一根强键分开一个点

令 $q=s_i$，$P=I-qq^{\mathsf T}$，$h$ 为邻点上的实列，$V=\sum_j h_j s_j$。沿 $i$ 的正键加小量 $t h_j$，作用增加 $t q\cdot V$。一阶为零，二阶导数正是
$$
           Q[h]=E[D(q\cdot V)^2]+2\ell\,\operatorname{Cov}(C,q\cdot V)^2
                            \ge0 .                                \tag{4}
$$
投影 $P$ 还给出
$$
 \boxed{\quad
   \tfrac12 E[D |P V|^2]-4 E[(q^{\mathsf T} T w)(q\cdot V)]
          +\mathcal H_i(w)\ge0,
      \qquad
   \mathcal H_i(w)=E[2p|w|^2+(2-4\alpha)|P w|^2]
        \quad}                                                     \tag{5}
$$
对任意原点上的实线性组合 $w=\sum_j u_j s_j$。特别 $r>2p/(d^2-2)$ 使 $\mathcal H_i$ 正定。事实上当第二项系数非正时，总系数下界为 $2d-4\alpha>0$。

先证明 $0\le h_j\le J_{ij}$ 时的 (5)。加新单位自旋 $q'$，以强度 $K$ 接到 $q$，各条 $ij$ 键拆出 $h_j$ 给 $q'j$。保留原图的 $S$，另在测试中加
$$
             (q'-q) w^{\mathsf T}+ w(q'-q)^{\mathsf T}.
$$
这属于允许的实对称测试。积分掉 $q'$，原图权重乘上一个与图形无关的常数以及
$$
             1+\frac{1}{2K}(|P V|^2-p q\cdot V)+O(K^{-2}).
$$
给定原自旋后，$\delta=q'-q$ 的均值及二阶矩为
$$
            E[\delta\mid U]=K^{-1}(P V-pq/2)+O(K^{-2}),\qquad
            E[\delta\delta^{\mathsf T}\mid U]=K^{-1}P+O(K^{-2}).
$$
这些式子可在方向 $Kq+V$ 上作单球面极坐标积分。若场长为 $R$，沿场的投影 $x$ 以密度 $e^{R x}(1-x^2)^{(p-2)/2}$ 取值。变量 $R(1-x)$ 给形状 $p/2$ 的 Gamma 首项和逐阶 $R^{-1}$ 展开，横向二阶矩按 $p$ 份均分即可。权重中还应消去拆走的 $e^{q\cdot V}$；用 $|Kq+V|=K+q\cdot V+|P V|^2/(2K)+O(K^{-2})$ 即是所写因子。$V$ 一致有界。

将新图的 $\mathcal D$ 乘 $K$ 后取极限。原读数的权重改动贡献
$\tfrac12 E[D |P V|^2]$，线性项由 (1) 消去了 $p q\cdot V$。测试的一次项是 $4 E[w^{\mathsf T} T(P V-pq/2)]$，再由 (1) 即为 (5) 的中项。二次项是 $\mathcal H_i(w)$，均值改动的平方只到 $K^{-2}$ 阶。新图的非负性证明了所需范围内的 (5)。

## 为什么可以用有号 $h$

(5) 左端是 $(h,w)$ 的齐次二次式，记为 $B_i(h,w)$。在
$$
                h_j=J_{ij},\qquad w=\sum_j A_{ij}s_j
$$
有零值。为证明这点，所有原键都移给 $q'$，则删去只余强键的 $q$ 后，边缘恰是原图。要使测试也一致，还需给上面的一次改动补
$A_{ii}(q'-q)(q'-q)^{\mathsf T}$。此补项对乘 $K$ 的极限没有影响，因为其贡献为 $2A_{ii} E\operatorname{tr}(TP)=0$，由 (1) 及 $E\operatorname{tr}T=0$。与一次改动的乘积趋零，可由条件三阶绝对矩 $O(K^{-3/2})$ 估计。因此这个值确为零。

把 $h,w$ 同时乘以 $1/2$，便有一处在全部拆分区间内部的零点。在该点邻域二次式非负，故在全部实向量上非负。这里的有号方向只是二阶检验，并未在图上真的安置负耦合。

## 秩与零方向

在 (5) 取 $w=0$，结合 (4) 即得 (2) 的矩阵序。设 $B=L+2\ell aa^{\mathsf T}$，则 $B$ 半正定，$B_{jj}=2\ell a_j^2$。若 $a_j=0$ 则该行恒零。两个非零同号项满足
$B_{jk}\ge 2\ell a_j a_k=\sqrt{B_{jj}B_{kk}}$，由 Gram 表示知必须取等，同号类中对应向量正比。因而只有两个方向。异号类间的单位内积为同一常数，得 (3)。若只存在一个符号类可取 $u=0$。

$B$ 的每个零方向都是 $Q$ 的零方向，故同号类中的归一化列相同。整张正键 Hessian 同样半正定，因为所有正键可同时作两侧小扰动，所以每个主子块的零方向补零后仍是全空间的零方向，这证明沿键链的断言。甚至把 $A$ 的全部变化也纳入 Hessian 后仍有此性质。

设 $h$ 在某一同号类上且 $a\cdot h=0$。则 (4) 和 (5) 的纯 $h$ 项均为零，由 (5) 令 $w$ 乘任意实数，必有
$$
                      E[(q^{\mathsf T}T w)(q\cdot V)]=0 .
$$
在一般方向上对 $w$ 的倍数取最小，还得到
$$
         8\,E[(q^{\mathsf T}T w)(q\cdot V)]^2
                 \le \mathcal H_i(w)\,[\,B[h]-Q[h]\,].
$$
这些约束需要 (5) 中多一个点的极值假设。若 $R_{d,n+1}>R_{d,n}$，不能仅由 $n$ 点达到首值就套用 (2)。
