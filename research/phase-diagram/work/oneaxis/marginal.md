# 奇数分量的对称试验与一轴边缘熵

**研究推导，待复核。** 三维最近邻零场单位球面模型，奇数 $N=2m+1\ge5$，$m_*(\beta)=0$。在[单轴偏移](spare.md)中可以把参考轴改为随机均匀选择，不必预先指定分组。这样可在同一个试验律上读取任意一对轴组成的平面，并把未配对轴的作用写成边缘相对熵。下面没有假设所需的边缘熵下界已成立。

## 同时准备所有坐标平面

沿用[单色分解](color.md)的绝对值表 $X=(X_1,\ldots,X_N)$、零偏移律 $\mu$、单轴增压 $b_v$、[集中到单轴](spare.md#末轴的精确倾斜)的 $c_t$，以及平方半径 $w_{ij}=X_i^2+X_j^2$。$n$ 为体积，$T$ 为时间周期。采用[费用到幂次](../centerstep/rate.md)中的 $A,B$，取 $0<E<(A+B)/2$。令 $K=2^k$，$u=Kt$，$v=pu$，$p>1$ 固定，$0<t\le u$，$2v\le1$。

任取 $\epsilon>0$。存在一份对全部轴置换不变的试验律 $\chi$，在充分小的 $t$、充分大的周期上满足
$$
 \begin{aligned}
     D(\chi\Vert\mu)&\le Cn t^E,\\
     n^{-1}\mathbb E_\chi a_v(w_{ij})
           &\ge p K^2 g_n(t)-\epsilon g_n(2v)-Ct^E
                        \qquad(i\ne j).
 \end{aligned}                                                     \tag{1}
$$
这里 $a_v$ 为给定平方半径的圆周角增压。取
$$
                  d\bar\lambda_t
             =\frac1N\sum_{h=1}^N e^{c_t(X_h)-ng_n(t)}\,d\mu .
$$
先固定混合指标 $h$。若 $h\in\{i,j\}$，由[末轴的精确倾斜 (1)](spare.md)可知 $w_{ij}$ 本身已有利。若 $h\notin\{i,j\}$，则另取 $l\notin\{i,j,h\}$。同式表明 $w_{ij}$ 的分布和偏移在 $(h,l)$ 的情形相同，故可按这一张表粘合[角增压转移](../centerstep/transfer.md)的计划。按该办法粘合所有 $\binom N2$ 张表，取各例外位置的并，在这些位置重新独立选球面点，限制各轴平方均至少 $1/(2N)$。按[共同表的重采证明](../centerstep/center.md#共同参考表)，混合之前每份试验律相对熵至多 $Cnt^E$。由于只合并固定张数，[转移的改进幂次](../centerstep/rate.md#放大与转移)和[角配分的交换](../center/exchange.md#角配分的交换)给出 (1)，转移所用的 $\epsilon$ 可预先缩小。最后对整份试验律作轴置换平均，熵凸性保留上界。由此得对称的 $\chi$。

## 删去一根轴后的准确余项

定义
$$
      nG_n(v)=\log\mu\exp\Big(\sum_{i=1}^N b_v(X_i)\Big),\qquad
      d\nu=e^{\sum_i b_v(X_i)-nG_n(v)}d\mu .
$$
由[全色压强比较](color.md#逐色定向)，$|G_n(v)-g_n(v)|\le C/T$。对 $\rho$ 为绝对值表上的概率，$\rho_1$ 表示其在第一轴的边缘。置
$$
  D_{\rm all}=D(\chi\Vert\nu),\quad D_1=D(\chi_1\Vert\nu_1),\quad
  r=n^{-1}\mathbb E_\chi b_v(X_1),\quad
  H(X_1)=\log\mu\left(e^{\sum_{i=2}^N b_v(X_i)}\mid X_1\right).
$$
则有
$$
   \boxed{\quad
       mp K^2 g_n(t)
         \le (1-1/N)g_n(v)
             -\frac1n\left(D_1-\frac{D_{\rm all}}N\right)
             +m\epsilon g_n(2v)+C(t^E+1/T).
        \quad}                                                      \tag{2}
$$

事实上由对称性及边缘密度公式，
$$
 \begin{aligned}
   D_{\rm all}&=D(\chi\Vert\mu)+nG_n(v)-Nnr,\\
   D_1&=D(\chi_1\Vert\mu_1)+nG_n(v)-nr-\mathbb E_\chi H(X_1).
 \end{aligned}
$$
给定 $X_1$，其余 $2m$ 根轴可分成 $m$ 个圆周块。再给定这些块的平方半径，单色倾斜在每块上正好积分为圆周倾斜。故用熵变分，
$$
  \mathbb E_\chi H(X_1)
     \ge \sum_{j=1}^m\mathbb E_\chi a_v(w_{2j,2j+1})
           -D(\chi\Vert\mu)+D(\chi_1\Vert\mu_1).
$$
代入后两份一轴基准熵准确抵消，用 (1) 即得 (2)。

若对上面的试验律能得
$$
         D_1\ge \frac cN D_{\rm all}
                            -n\epsilon g_n(2v)-C n(t^E+1/T),
                  \qquad 0\le c\le1,                               \tag{3}
$$
因 $0\le D_{\rm all}\le nG_n(v)+Cnt^E$，则 (2) 中 $g_n(v)$ 的主系数可取 $1-c/N$。按[固定中心的几何迭代](../centerstep/center.md#迭代与固定中心)，若 (3) 对任意接近一的固定 $p>1$、任意小的固定 $\epsilon>0$ 和 $t^\theta\le 2v<2t^\theta$ 成立，其中 $0<\theta<E/2$，则允许任意严格小于
$$
               \frac{\log(m/(1-c/N))}{\log(1/\theta)}
$$
的对数衰减幂。即使 $c=1$ 也须 $\theta>2/N$ 才由此得到固定中心。若直接得 $D_1-D_{\rm all}/N\ge n d g_n(v)-n\epsilon g_n(2v)-C n(t^E+1/T)$，则主系数可取 $1-1/N-d$。在 $N=9,\ \theta=0.2155$ 时，所需的是 $d>8/9-4\theta$。

## 单点对称性不足

(3) 的非平凡情形仍缺证明。下例说明只用球面对称性、轴置换对称性和单轴倾斜单调性，并不能得这种熵保留比例。取 $N\ge3$ 的单个球面点，$X_i$ 为各坐标的绝对值，$\chi=\mu$ 为其原律。把 $b_v$ 换成
$$
               b(x)=M\mathbf1_{\{x^2>1/2\}} .
$$
设 $p_0=\Pr(\max_i X_i^2>1/2)\in(0,1)$。至多一轴跨过门槛，故 $D_{\rm all}/M\to1-p_0$。另一方面，给定几乎每个 $X_1$ 后，仍有正概率至少一轴跨过门槛。若 $X_1^2>1/2$ 已经如此，而 $X_1^2<1/2$ 时可由第二轴跨过。故
$$
    M^{-1}\log\mu\left(e^{\sum_i b(X_i)}\mid X_1\right)\to1
$$
几乎处处，且左边在 $[0,1]$。由支配收敛，$D_1/M\to0$。这里没有绕圈结构，实际倾斜仍须另行处理。
