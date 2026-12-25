# 一对正交磁读数的逐层角流响应

**研究推导，待复核。** 三维最近邻自由 XY 的 $\beta_\chi$。以下把[保序离差](single.md)逐项化成真实自旋角流与两枚正交平面磁读数的配对。每一条割、每个正时间延迟的响应无条件非负，同一延迟下的总响应不超过一。把延迟按有号权合并后仍缺一次统一上界。这个上界将直接给出[指定协方差](single.md)的下界判据所要的二点结论。

## 平面的白化与两个正列

用复自旋 $z_{j,y}=e^{i\theta_{j,y}}$，横截面正方形 $D$ 上取
$$
        M_{j,D}=|D|^{-1/2}\sum_{y\in D}z_{j,y},\qquad
        D_{j,D}=M_{j+1,D}-M_{j,D}.
$$
增量的复协方差仍为[实平面增量](determinant.md#格点上的量)的 $h_{i-j}$。记 $A=1/U$ 为[一侧因子](prediction.md#先白化平面增量)，系数分别为 $A_n,u_n$。设
$$
 \begin{aligned}
      a_j&=-A_j/A_0,\qquad
      w_j=(u_{j-1}-u_j)/u_0 \qquad(j\ge1),\\
      v_n&=\frac1{A_0}\sum_{j=0}^n A_j\qquad(n\ge0).
 \end{aligned}
$$
$a,w$ 都是正整数上的概率，$v$ 是 $a$ 的尾概率及 $w$ 的更新序列。确实 $h(\omega)\le C|\omega|^\epsilon$ 由[严格普通磁幂](../../large-charge/magneticpower.md#结论)及[轴谱比较](../../large-charge/exponent.md#轴向谱的单步降幅)得到，因而 $A(r)\to0$ 于 $r\uparrow1$，$u_n\to0$ 见[逆因子系数界](single.md#删去过长的时间尾)。各项非负及两和为一即得。再按幂级数相乘，
$$
          \sum_{n\ge0}v_n z^n
       =\frac{A(z)}{A_0(1-z)}
       =\left(1-\sum_{j\ge1}w_j z^j\right)^{-1}.                    \tag{1}
$$

定义磁读数
$$
             \epsilon_j=-\sum_{l\ge0}u_l D_{j+l}
                  =u_0\left(M_j-\sum_{l\ge1}w_l M_{j+l}\right)
$$
时，先截短第一式，再送横截面趋于全平面，最后去截短。第二式表示各层的系数，未把无限平面的 $M_j$ 本身当作平方可积变量。因 $U$ 在单位圆上平方可积，上式按增量协方差收敛，且
$$
 \boxed{\quad
 \langle\epsilon_i,\epsilon_j\rangle=\delta_{ij},\qquad
 \langle M_r,\epsilon_j\rangle=
        \begin{cases}
         A_0 v_{j-r} & r\le j,\\
         0           & r>j .
        \end{cases}
 \quad}                                                              \tag{2}
$$
内积取第一槽复共轭。后一式只是迭代极限的配对。

给出所需的收敛细节。由 $h(1/n)\asymp X_n/n^2$ 和 $0\le d\log h/d\log x\le1$（$x=2-2\cos\omega$），
$$
      U(e^{-1/n})\asymp h(1/n)^{-1/2},\qquad
                     u_n\le C/[n\sqrt{h(1/n)}] .
$$
第一式对 $\log h$ 作 Poisson 积分，因对数差至多 $C+2|\log(n|\omega|)|$，而 Poisson 核至多 $Cn/(1+n^2\omega^2)$。第二式用系数不增。由[盒和下界](../../non-gaussianity/recurrence/window.md#比较前缀与末纪录) $X_n\ge c n^{4/3}$ 知 $\sum u_n^2<\infty$。$A$ 有界且 $AU=1$，故在[白化映射](prediction.md#先白化平面增量)中 $\epsilon_j$ 正对应 $-z^j$，这给 (2) 第一项与 $\langle D_r,\epsilon_j\rangle=-A_{j-r}$，负下标取零。

令 $T_n=\lim_D\langle M_0,-D_n\rangle$，$n\ge0$。逐个 $n$ 的平面和绝对收敛，由[一阶分离差分](../../ward/flux/chart.md#结论)和严格普通磁幂，上盖 $C(1+n+|y|_\infty)^{-2-\epsilon}$，并得 $T_n\to0$。故
$$
          T_n=\sum_{l>n}(-h_l)\le C h(1/n)\qquad(n\ge1).
$$
最后界用 $h(0)=0$、$h_l\le0$ 于 $l\ge1$ 将 $h$ 在 $[0,1/n]$ 上平均，每个 $l>n$ 的 $1-\cos(l\omega)$ 在此均值有正下界。因而 $\sum u_l T_l<\infty$，由 $h(1/l)\le C l^{-\epsilon}$ 即得。于是各 $\langle M_r,\epsilon_j\rangle$ 收敛，且当 $r\to-\infty$ 时趋零，因 $T_l$ 不增。按增量差望远镜求和，用 $\sum_{n\ge0}A_n=0$ 即得 (2) 第二项。

## 每一道割上的角流

在有限自由盒上，记
$$
            J_k=\beta_\chi\sum_y
                     \sin(\theta_{k,y}-\theta_{k-1,y})
$$
为整个横切面穿过的真角流。以下涉及 $J_k$ 的期望，先在给定有界 $D$ 及给定时间截断时送自由盒穷竭，再送 $D$ 和时间截断。只需这个**配对**的极限。对每个 $n>0$ 有
$$
 \boxed{\quad
    K(n,k):=\mathbb E[J_k\,\Im(\overline{\epsilon_0}\epsilon_n)]
         =\begin{cases}
          \displaystyle\sum_{l=k}^n w_l v_{n-l},& 1\le k\le n,\\
                       0,&\text{其余}.
         \end{cases}
 \quad}                                                              \tag{3}
$$
证明只在有限盒上施一次公共内转动。将所有时间 $\ge k$ 的角同时增加 $t$，对数权的导数为 $-J_k$。记 $X_{\ge k}$ 为线性磁读数 $X$ 只留下这些层。Haar 换元给
$$
 \mathbb E[J_k\,\Im(\bar X Y)]=
                 \Re\big(\langle X,Y_{\ge k}\rangle
                              -\langle X_{\ge k},Y\rangle\big).
$$
令 $X=\epsilon_0,Y=\epsilon_n$。$k\le0$ 时恒为零。$k>0$ 时第一项在迭代极限为零，因为 $Y_{\ge k}$ 自身或其补集只需 (2) 及有限个层。第二项可用 $X_{<k}$ 取代并取反号，因 (2) 使 $\langle X,Y\rangle=0$。故响应为
$$
           v_n-\sum_{l=1}^{\min(k-1,n)}w_l v_{n-l},
$$
由 (1) 即得 (3)。这样没有对截断外的无限层逐项施加角流。

由 (1) 和[对数系数](single.md#一个协方差)，
$$
             \sum_{k=1}^n K(n,k)
                  =\sum_{l=1}^n l w_l v_{n-l}
                  =1-b_n\ \in[0,1].                               \tag{4}
$$
第二式对 (1) 取 $z\partial_z\log$。因而角流总响应有**绝对常数一**的界。其正分解只涉及相邻层的真实几何，没有引入额外时间哈密顿量。

## 保序离差恰是一次角流响应

取[非增保序回归](single.md#一个协方差)的 $p_n,r_n=b_n-p_n$，$W_N=\sum_{n\le N}r_n^2/n$，置
$$
            Y_N=-\sum_{n=1}^N\frac{r_n}n\epsilon_n .
$$
$\|Y_N\|_2^2\le\sum n^{-2}$，且 $\sum_{n\le N} r_n/n=0$。用 (3)–(4) 以及每个常值块的零均值，
$$
 \boxed{\qquad
     \mathbb E\left[\left(\sum_{k=1}^N J_k\right)
                       \Im(\overline{\epsilon_0}Y_N)\right]
                         =W_N .
 \qquad}                                                             \tag{5}
$$
因为 $W_N$ 随 $N$ 不减，沿任意无穷多个 $N$ 的左侧有统一上界即给[全格距二点正规变化](single.md#全格距与对数取根)。若只沿一列有 $o(\log N)$ 的上界，则有非高斯双向复返的纯幂二点样本。两式都只需同一自由态。当前 (4) 逐项求和仍允许 $O(\log N)$，尚未把这一上界推到次对数。真实整层 Markov 性没有消除 (5) 的有号累积。
