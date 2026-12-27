# 逆 M 矩阵上有向桥权足够小的两键比较

**研究推导，待复核。** 沿用[主子矩阵的积和式](../../../ising-to-o-n/work/continuity/permanent.md#等价定理)和[圈插入](../../../ising-to-o-n/work/longitudinal-zero/permanent.md#圈的插入)。先给一个可用在固定 $\alpha$ 和任意多标记上的充分条件，再在最坏情形把原来的 $\alpha\ge (3+\sqrt5)m/2$ 改为 $\alpha\ge 9m/4$。这里 $m$ 是公共指标数。没有由此得到固定 $\alpha=3/2$ 的全图结论。

## 以一端作目标

$A$ 是实对称正定逆 M 矩阵。设 $A_{ii}=1$，先取所有元素严格正，去掉对角归一只需对角合同。$K$ 是标记集，$c$ 在 $K$ 外。允许另有若干未标记点。取 $\alpha>0$，令
$$
  p(S)=\sum_{\pi\in\mathfrak S(S)}
            \alpha^{\#\mathrm{cyc}(\pi)}
                     \prod_{i\in S}A_{i,\pi(i)},\qquad
       w_{ik}=\frac{A_{ik}A_{kc}}{A_{ic}},\qquad
       x=\max_{i\ne c}\frac1\alpha\sum_{k\in K\setminus\{i\}} w_{ik}.
$$
$c$ 是全页同一目标。删去单点的 Schur 补给 $A_{ij}\ge A_{ik}A_{kj}$，故 $0<w_{ik}\le1$。$w_{ik}$ 正是从 $i$ 到 $c$ 的 Green 桥到访 $k$ 的概率，可由按首次到访切开相应 Green 级数得到，证明只用其代数式。

若 $x<1$ 且 $\eta=x/(1-x)^2\le1$，任意 $b\notin K\cup\{c\}$ 有
$$
 \boxed{\quad
     p(K+b+c)p(K)-p(K+b)p(K+c)
               \ \ge\ (1-\eta)\,\alpha A_{bc}^2 p(K)^2 .
       \quad}                                                       \tag{1}
$$
还可在计算 $x$ 时只取 $i\in K+b$。例如 $A$ 的各非对角元为同一个 $r\in(0,1)$，则 $x=m r/\alpha$，任意固定 $\alpha$ 可取 $r$ 为 $1/m$ 的充分小固定倍。下文在同一个条件下还给全体未标记端点的混合导数。只需在 $K$ 内及待测端点的小子矩阵计算，未标记的中间点可全部消元。

## 一条开路的回代

记 $D=A^{-1}$，将 $D_{cc}$ 减去 $t$ 后于 $t=0$ 取导，写作点号。归一 $A_{ii}=1$ 只在取值时用，求导时 $\dot A_{ij}=A_{ic}A_{cj}$。对 $S\subset K$ 及 $i,j\notin S$ 定义
$$
 R^S_{ij}=
   \sum_{P:i\to j}
        \frac{p(S\setminus I(P))}{p(S)}
                         \prod_{a\to b\in P} A_{ab}.
$$
这里 $I(P)$ 是任意一列互异的 $S$ 中点构成的内部点集，顺序也在求和中，含直接一步。允许 $i=j$。按经过 $i$ 的置换圈分解，
$$
            g_i(S):=\frac{p(S+i)}{p(S)}=\alpha R^S_{ii}.
$$
在 $S$ 上先按置换权取平均。加 $i$ 时，可成单圈或插在 $k\to l$ 中间，故
$$
            g_i(S)\ge \alpha+\sum_{k\in S} A_{ik}^2 .
                                                                    \tag{2}
$$
确实每个插入乘数 $A_{ki}A_{il}/A_{kl}\ge A_{ik}^2$。同一插入式也给
$$
   \dot{\log p(S)}=g_c(S)-\alpha A_{cc},\qquad
   \dot{\log R^S_{ii}}=g_c(S+i)-g_c(S)\qquad(i\ne c).
                                                                    \tag{3}
$$
接下来只需对所有 $i\in K+b$ 和 $S\subset K\setminus\{i\}$ 控制第三式的左端。对第一步分解，令 $T=S\setminus\{k\}$，给出
$$
 R^S_{ij}=A_{ij}+\sum_{k\in S}\frac{A_{ik}}{g_k(T)}R^T_{kj},
 \qquad
 \dot R^S_{ij}=A_{ic}R^S_{cj}
       +\sum_{k\in S}\frac{A_{ik}}{g_k(T)}
          \left(\dot R^T_{kj}-R^T_{kj}\dot{\log R^T_{kk}}\right).
                                                                    \tag{4}
$$

## 回到两个未标记的端点

用 $|S|$ 归纳，同时证
$$
   \boxed{\quad
   (1-\eta) A_{ic} R^S_{cj}\le \dot R^S_{ij}
                    \le (1-x)^{-2} A_{ic} A_{cj}
       \quad}                                                       \tag{5}
$$
其中 $i,j$ 在 $K+b$ 内且不属 $S$，允许相等。空集显然。先由 (4) 的首式及 (2)，
$$
       1\le R^S_{ic}/A_{ic}\le(1-x)^{-1}.
$$
在 (4) 末式用较小集的下界舍去负项，再用上界，得到
$\dot R^S_{ij}\le A_{ic}A_{cj}[(1-x)^{-1}+x(1-x)^{-2}]$。对下界舍去括号内 $\dot R^T_{kj}$，并用对角的较小集上界及 (2)，
$$
   \dot{\log R^T_{kk}}\le (1-x)^{-2} A_{kc}^2.
$$
不用比较 $R^T_{cj}$ 与 $R^S_{cj}$ 的大小。由 $A_{ik}A_{kc}\le A_{ic}$，
$$
  \sum_{k\in S}\frac{A_{ik}}{g_k(T)}
                         R^T_{kj} A_{kc}^2
    \le A_{ic}\sum_{k\in S}\frac{A_{ck}}{g_k(T)}R^T_{kj}
    = A_{ic}(R^S_{cj}-A_{cj})\le x A_{ic}R^S_{cj}.
$$
由此证得 (5)。用 (3) 乘以 $p(K)^2\alpha R^K_{bb}$ 得 (1)。当 $2\alpha$ 为正整数时，在 $2\alpha$ 根实高斯列上乘 $\prod_{k\in S}|X_k|^2$ 后，$2\alpha R^S_{ij}$ 是 $X_i\cdot X_j$ 的均值。这可按[求导解释](../../../ising-to-o-n/work/continuity/trace.md#只需完全标记矩阵)对非对角减精度求导，同样在每个置换的一条边插入两个端点。故 (5) 还控制 $\operatorname{Cov}(X_i\cdot X_j,|X_c|^2)$。

## 无几何限制时的改进

以下改用 $x=m/\alpha<1$ 以及
$$
     \eta=x\max\left\{\frac{1+(1-x)^{-2}}2,\
                                  \frac{(1-x)^{-2}}{1+x}\right\}.
$$
当 $\eta\le1$ 时 (1) 仍成立。特别 $x\le4/9$ 时，两个分支均严格小于一。这部分允许任意对称正定逆 M 矩阵，通过扰动精度的非对角项后取极限可去掉严格正的要求。

用原有[交点界 (7)–(9)](../../../ising-to-o-n/work/longitudinal-zero/permanent.md#只需比较有交点的两圈)，按公共标记数归纳。$m=0$ 直接成立。记 $P$ 为 $K+b+c$ 置换中 $b,c$ 同圈的总权，$B_C$ 为 $K+b$ 上 $b$ 圈等于 $C$ 的总权。用 $S(D)$ 表示 $D$ 在 $K$ 内的点。则
$$
   \frac{p(K+b+c)p(K)-p(K+b)p(K+c)}{p(K)}
        \ge P-\sum_C B_C\sum_{k\in S(C)} M_k ,
 \qquad
 M_k=\sum_{D\ni c,k}\alpha\prod_{ij\in D}A_{ij}
                                   \frac{p(K\setminus S(D))}{p(K)} .
$$
$D$ 在 $K+c$ 上取有向圈。令
$$
       \lambda_k=\sum_{l\in K-k}w_{kl},\qquad
       \omega_k=\sum_{l\in K-k}A_{kl}^2 .
$$
在 $D$ 上从 $k$ 到 $c$ 的两条弧都按 $k\to c$ 方向读。每条弧边权积除以 $A_{kc}$ 后，等于逐步的 $w$ 之积，不含最后一步。去掉 $k$ 的代价用 (2)，每个其它点用 $1/\alpha$，两条弧的内点不交要求可以放开。各自的非平凡长度和从第一步的 $\lambda_k/\alpha$ 开始，随后每步至多 $x$。因此
$$
   M_k\le A_{kc}^2 V_k,\qquad
   V_k=\frac{(1+\lambda_k/(\alpha-m))^2}{1+\omega_k/\alpha}.
$$
把 $c$ 放到 $k$ 后面时乘数至少为 $A_{kc}^2$。现在在得到的同圈置换中将紧邻 $c$ 之前的 $k$ 改成单圈。固定 $k$ 时原置换可恢复，旧权至多是新权的 $1/\alpha$，故
$$
           \sum_C B_C\sum_{k\in S(C)} M_k
                           \le P\,\frac1\alpha\sum_{k\in K}V_k .
$$

置 $\delta_k=\lambda_k/m,\ \rho_k=\omega_k/m$。因 $w_{kl}w_{lk}=A_{kl}^2$ 且两者不超过一，
$$
    0\le \rho_k\le\delta_k\le1,\qquad
      \bar\delta\le(1+\bar\rho)/2 .
$$
横线表示对 $k$ 平均。$(1+\delta x/(1-x))^2/(1+\rho x)$ 关于 $(\delta,\rho)$ 凸，将三角形内的点按 $(0,0),(1,0),(1,1)$ 的重心坐标分解，有
$$
 \begin{aligned}
   \bar V
    &\le1-\bar\delta+
           (\bar\delta-\bar\rho)(1-x)^{-2}
                +\bar\rho (1-x)^{-2}/(1+x)\\
    &\le(1-\bar\rho)\frac{1+(1-x)^{-2}}2
                +\bar\rho\frac{(1-x)^{-2}}{1+x}.
 \end{aligned}
$$
这就给出所需 $x\bar V\le\eta$。最后只留 $b,c$ 成二圈得 $P\ge\alpha A_{bc}^2p(K)$，完成归纳。
