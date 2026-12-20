# 高斯出口的投影与两个任意重数的方向

设 $\zeta$ 是 $r$ 维标准圆复高斯，内积在首项共轭。给定 $n\ge1$ 个非零复线性式
$$
       \ell_i=\sum_s V_{is}\zeta_s,\qquad
       p=\prod_i \ell_i,\qquad p_i=\prod_{j\ne i}\ell_j.
$$
记 $Z=\|p\|^2$，$C=VV^*$，
$$
  L_{ij}=\langle p_i,p_j\rangle/Z
       =\frac{\operatorname{per} C_{\widehat j,\widehat i}}{\operatorname{per} C},
   \qquad D=\operatorname{diag}(L_{ii}),\qquad
   B=D^{-1/2} L D^{-1/2},\quad M=D^{1/2} C D^{1/2}.
$$
这里 $C_{\widehat j,\widehat i}$ 删第 $j$ 行和第 $i$ 列。等号由 Wick 公式给出。$D$ 严格正，$B,M$ 允许奇异。以下为研究推导。

## 投影式

记 $\gamma=1+1/n$。考虑
$$
 \boxed{\quad
   \min_{h\in\mathbb C^r}\left\|
       \sum_i a_i p_i - p\sum_s h_s\bar\zeta_s
       \right\|^2
           \le \gamma^{-1} \sum_i |a_i|^2\|p_i\|^2
       \qquad(a\in\mathbb C^n).
 \quad}                                                                \tag{1}
$$
有如下三个充分条件，满足其一即可。

* $M\preceq\gamma I$。
* $\operatorname{tr}(((\gamma I-M)B)^2)\le1$。
* 所有 $\ell_i$ 分属至多两个复方向，即每个 $\ell_i$ 都是两个固定线性式之一的非零倍数。允许这两个式子有任意的夹角和重数。

还可以将指标分为若干组，使不同组的线性式互相正交。若各组各自满足上述条件之一，取 $n$ 为全图指标总数，仍有 (1)。

等价地，(1) 可以写成不含最小化的形式。对任意 $n-1$ 次齐次全纯多项式 $q$，
$$
 \gamma\sum_i\frac{|\langle q,p_i\rangle|^2}{\|p_i\|^2}
        \le \|q\|^2+\sum_s\frac{|\langle q,\partial_s p\rangle|^2}{Z}.
                                                                         \tag{2}
$$
事实上，令 $U$ 是列向量为 $p_i/\|p_i\|$ 的算子。于是 $U^*U=B$，且 $UD^{1/2}V$ 的各列为 $\partial_s p/\sqrt Z$。高斯分部积分给出
$$
 \frac{\langle p_i,p\bar\zeta_s\rangle}{Z}=(LV)_{is},\qquad
 \frac{\langle p\bar\zeta_s,p\bar\zeta_t\rangle}{Z}
                  =I_{st}+(V^* L V)_{st}.
$$
因此 (1) 左端除以 $Z$ 的二次型矩阵是
$$
 R=L-LV(I+V^*LV)^{-1}V^*L
   =D^{1/2} U^*(I+UMU^*)^{-1} U D^{1/2}.
$$
在 $L$ 可逆时，$R=(L^{-1}+C)^{-1}$。用算子及其伴随有相同范数，即知 (1) 等价于
$\gamma UU^*\preceq I+UMU^*$，也就是 (2)。

## 迹为一的判据

再作极分解，可知 (2) 等价于
$$
         Q=B^{1/2}(\gamma I-M)B^{1/2}\preceq I.
$$
这个变换不需要 $B$ 可逆，因为 $Q$ 在 $B$ 的核上为零。按永久式的一列展开，
$\operatorname{diag}(CL)=\mathbf 1$，从而
$$
        \operatorname{tr} Q=\gamma n-\operatorname{tr}(CL)=1.
$$
所以 $M\preceq\gamma I$ 时，$Q$ 半正定且迹为一，必有 $Q\preceq I$。即使 $Q$ 不是半正定，$\operatorname{tr}(Q^2)\le1$ 也够。此为前两个条件。

若指标分组后 $C$ 为块对角，$L$ 也为块对角，每块等于单独在该组计算所得的 $L$。故各块的 $R$ 也是如此。组内大小 $n'$ 给出的 $\gamma'=1+1/n'$ 至少是全局的 $\gamma$，分组结论成立。

## 两个方向

改变每个线性式的非零复倍数只使 $M$ 作对角酉相似。若所有线性式同向，单位化后 $D=I/n$，$M$ 为秩一投影。下设两个方向的重数分别为 $a,b\ge1$，$n=a+b$。将线性式单位化并选相位使交叠为 $\sqrt t\in[0,1]$。在永久式中，对从第一组到第二组的边数 $k$ 分组，同一置换中反向边数也为 $k$，容易计数得
$$
       Z=a!b! P_{a,b}(t),\qquad
       P_{a,b}(t)=\sum_{k=0}^{\min(a,b)} \binom ak\binom bk t^k .
$$
令 $K$ 按此和式的各项归一取值，$m=\mathbb E K$。删第一组内的一行同号列，归一权变为
$$
       D_{ii}=\frac{P_{a-1,b}}{aP_{a,b}}
              =\frac1a\left(1-\frac ma\right),
$$
第二组同理。故 $M$ 在组内和为零的方向上为零，在两组各自常数的单位基下为
$$
       \begin{pmatrix}
          u&\sqrt{tuv}\\ \sqrt{tuv}&v
       \end{pmatrix},
       \qquad u=1-m/a,\qquad v=1-m/b.
$$
为证此矩阵至多 $\gamma I$，只须比较行列式。写 $p_k=\mathbb P(K=k)$。递推
$(k+1)^2p_{k+1}=t(a-k)(b-k)p_k$
给出 $\mathbb E K^2=t\mathbb E[(a-K)(b-K)]$。同时 $\operatorname{Var}K\le m$，因为
$g(k)=t(a-k)(b-k)/(k+1)$ 在取值区间不增，且
$\mathbb E g(K)=m$，$\mathbb E K g(K)=\mathbb E K(K-1)$。于是
$$
 \begin{aligned}
  ab\big((\gamma-u)(\gamma-v)-tuv\big)
    &=(m+a/n)(m+b/n)-t(a-m)(b-m)\\
    &=m+ab/n^2-(1-t)\operatorname{Var}K\ge0 .
 \end{aligned}
$$
由第一条件得证。特别，所有取向同向时 (1) 的因子 $n/(n+1)$ 已不可再小，取各 $\ell_i=\zeta_1$、$a_i=1$ 即为等号。

## 范围

这里的出口是复高斯坐标。最后一项的两个方向条件是对乘积中所有线性式而言，允许它们依赖任意多个坐标。一般的任意方向问题没有由迹为一单独解决。例如 $n=4$，$C=I+\mathbf 1\mathbf 1^{\mathsf T}/8$，则 $D=(P_3/P_4)I$，其中 $P_k=\sum_{j=0}^k \binom{k}{j} j!/8^j$，因而 $M$ 的最大特征值为 $3P_3/(2P_4)>5/4$。这只说明第一条件并不自动满足。
