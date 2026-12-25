# 一对指定的平面增量窗

**条件推导，待复核。** 三维最近邻自由 XY 固定在 $\beta_\chi$。把[全部平面增量窗的一侧预测下界](prediction.md)降为对每个整数 $N$ **指定一对**实窗，读取普通有号协方差。即使只在一个无界的 $N$ 子集上有同一下界，也能推出全格距二点正规变化。若下界允许次对数损失，仍可选出非高斯复返场的纯幂二点。下面的下界尚未在临界模型证明。

## 一个协方差

沿用[真实平面磁化增量](determinant.md#格点上的量) $D_j$，其协方差序列 $h_n$，谱 $h(\omega)$。写
$$
 \begin{aligned}
 b_n&=-n\int_{-\pi}^{\pi}\cos(n\omega)\log h(\omega)
                                         \frac{d\omega}{2\pi},
                       && n\ge1,\\
 U(z)&=h_{\rm geom}^{-1/2}\exp\left(\sum_{n\ge1} b_n z^n/n\right)
                      =\sum_{n\ge0} u_n z^n,\qquad
 h_{\rm geom}=\exp\int_{-\pi}^{\pi}\log h(\omega)\frac{d\omega}{2\pi}.
 \end{aligned}
$$
$b_n$ 即[正表示](determinant.md#对数系数的正表示)中的 $nd_n\in[0,1]$。对 $b_1,\ldots,b_N$ 按权 $1/n$ 作非增保序回归。即在 $p_1\ge p_2\ge\cdots\ge p_N$ 中最小化
$$
            W_N=\sum_{n=1}^N (b_n-p_n)^2/n,\qquad r_n=b_n-p_n .
$$
这是有限维闭凸集上的正交投影，结果唯一，且 $0\le p_n\le1$，由截断得到。$p_n,r_n$ 都依赖 $N$。固定 $\delta=1/128$，取
$$
  g_0=1,\qquad
  g_n=\begin{cases}
           -\delta r_n/n & 1\le n\le N,\\
           -1/N          & N<n\le 2N,\\
            0            & n>2N .
       \end{cases}
$$
置 $k=U*g$，即 $k_n=\sum_{j\le n}u_{n-j}g_j$，只取到 $M=N^3$。定义
$$
       Q_N=\left\langle\sum_{j=0}^M k_jD_j,\
                        \sum_{j=0}^M(j+1/2)k_jD_j\right\rangle.
$$
尖括号是协方差。在确定权重时也可以只读有限个平面磁化差，见[有限截断](finite.md)。

**结论**有
$$
                   \boxed{\quad Q_N\le C-c W_N.\quad}                \tag{1}
$$
于是有两项充分条件。

* 若 $\limsup_{N\to\infty} Q_N>-\infty$，则全格距二点按[正规变化 (2)](prediction.md#输入)收敛，$1<p<2$。
* 若 $\limsup_{N\to\infty}Q_N/\log N\ge0$，则存在一份[非高斯双向复返场](../../non-gaussianity/recurrence/strict.md)，二点为 $C'|x|^{p-3}$，$1<p<2$。更确切地，在取得该上极限的前缀上，几乎每个按对数均匀取根所得的实际极限二点都是纯幂，允许指数随样本改变。

两项都没有假设不同格距的高阶磁矩相同。

## 用非增保序回归给有号项定向

取 $p_n$ 的任一最长常值块 $I=[a,b]$，常值为 $p_I$。在该块上同增同减均可作小扰动，而任何真前缀允许一起向上作小扰动。因此
$$
    \sum_{n=a}^b\frac{r_n}n=0,\qquad
      R_j:=\sum_{n=1}^j\frac{r_n}n\le0\quad (1\le j\le N).
$$
边界处亦成立，因为只要求非增，事前没有盒约束。令 $R_0=0$，故 $R_{a-1}=R_b=0$，$\sum g_n=0$。还有
$$
 \begin{aligned}
 \sum_{n=1}^N b_n r_n/n&=W_N,\\
 \sum_{n=1}^N b_n(r_n/n)R_{n-1}
   &=-\tfrac12\sum_I p_I\sum_{n\in I}(r_n/n)^2
           +\sum_{n=1}^N (r_n^2/n)R_{n-1}\le0 .                      \tag{2}
 \end{aligned}
$$
这是取非增方向的原因。

先用完整 $k$，按[和为零的有限差分](prediction.md#足够多的有限差分)，协方差极限等于
$$
            Q_\infty(k)=\sum_{n\ge0}(n+1/2)g_n^2
                              +\sum_{0\le m<n} b_{n-m}g_mg_n .
$$
第二项把 $b_{n-m}$ 换成 $b_n$，误差绝对值至多 $6\sum_{n\ge0}(n+1)g_n^2$。事实上 $b(t)=t\int_0^\infty e^{-tu}\eta(u)du$ 满足 $|t b'(t)|\le2$，故 $|b_{n-m}-b_n|\le4m/n$，$m>n/2$ 时只用 $0\le b\le1$。除以 $\sqrt{(n+1)(m+1)}$ 后至多 $4\sqrt m/n^{3/2}$，行和及列和至多四与八，应用 $2|xy|\le x^2+y^2$ 即得。

替换后的和等于 $\sum_{n=1}^{2N} b_n g_n\sum_{m<n}g_m$。末 $N$ 项均非正，前 $N$ 项按 (2) 至多 $-\delta W_N$。由
$$
            \sum(n+1)g_n^2\le4+2\delta^2 W_N ,
$$
得到 $Q_\infty(k)\le28-\delta W_N/2$。这里仅用一对确定窗。分开看 $\sum b_n r_n/n$ 的有号增益和 $\sum b_n(r_n/n)R_{n-1}$ 的自作用是关键，任取常数去均值时后者不必非正。

## 删去过长的时间尾

由[频率和盒和比较](../../large-charge/exponent.md#轴向谱的单步降幅)及 $X_R\ge cR$，有 $h(\omega)\ge c |1-e^{i\omega}|$。取对数 Poisson 积分得 $U(r)\le C(1-r)^{-1/2}$，$0<r<1$。用[逆因子的矩表示](prediction.md#先白化平面增量)，$u_n$ 非负不增，故
$$
       u_n\le C (n+1)^{-1/2},\qquad
       0\le u_n-u_{n+1}\le C(n+1)^{-3/2} .
$$
第二项用差递减，在 $n/2$ 到 $n$ 求和即可。由 $\sum g_j=0$ 和 $\sum j|g_j|\le C N$，在 $n\ge4N$ 有 $|k_n|\le C N n^{-3/2}$。因此删去的时间尾在绝对和及权 $(n+1)$ 的平方和范数下均至多 $C N/\sqrt M$。按[卷积误差估计](prediction.md#足够多的有限差分)，白化后同样成立。原 $g$ 的这两种范数至多 $C(1+\log N)$，故协方差的误差至多 $C N(1+\log N)/\sqrt M=o(1)$，证得 (1)。

## 全格距与对数取根

$W_N$ 不减，因为保序序列截短仍保序。若一列 $Q_N$ 下有界，则全部 $W_N$ 有界。将最优 $p_n$ 沿一列逐坐标取极限，有不增的 $p_n^*\in[0,1]$ 满足
$$
                     \sum_{n\ge1}(b_n-p_n^*)^2/n<\infty .
$$
因 $p_n^*$ 有极限，而 $b(t)$ 的对数导数有界，$b_n$ 也趋于同一极限。再用[余弦差换元](variance.md#线性窗内的标度)即可得到全列结论。

若沿一列 $W_N=o(\log N)$，令 $T=\log N$，在 $[0,T]$ 上置 $P_N(s)=p_{\lfloor e^s\rfloor}$。则
$$
       \int_0^T |b(e^s)-P_N(s)|^2ds\le C(1+W_N)=o(T).
$$
这是因为 $|\partial_s b(e^s)|\le2$，逐单位整数区间换积分只多有界误差。$P_N$ 在 $[0,T]$ 外向两端常值延拓。由不增性，对任一实数 $v$ 有
$$
        \int_\mathbb R|P_N(s+v)-P_N(s)|^2ds\le |v|.
$$
故对每个 $L<\infty$，$[0,T]$ 上的 $b(e^s)$ 与它在任意 $|v|\le L$ 下的平移之差的均方趋零。这只给局部常值，不要求整段共用一常数。

在 $1\le j\le\lfloor T/\log2\rfloor$ 上等权取根，按[频带坐标的取极限](variance.md#次对数上界)把 $s\mapsto b(2^j e^s)$ 加入表。每个固定 $v$ 下，上述平移差在 $s\in[0,\log2]$ 上的平方积分在极限表中几乎处处为零。由整数移位不变性、有理 $v$ 的可数交及连续性，此坐标在整个实轴为常数。再用[余弦差换元](variance.md#线性窗内的标度)，得相应样本的二点纯幂。[每个前缀的非高斯频率](../../non-gaussianity/recurrence/window.md)给出一份具有严格指数的非高斯双向复返样本。

本页得到 (1) 的方向是一个上界。要实际推出 (2) 的格点正规变化，尚须防止这些指定的有号协方差走向负无穷。
