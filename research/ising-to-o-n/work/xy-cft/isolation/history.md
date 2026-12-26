# 只在实际前向历史上测逐环方差比

**条件推导，待复核。** [报告前选边界](filter.md)给出一条进入端赋值与预测混合的检验。若允许每一层在实际已经产生的前史上测试，则可以只要求当前传入的一个函数具有方差收缩。少数层可以完全失效。这里没有对以前所读的数值取上确界，也不会把测试乘任意前史事件后再要求同样的收缩。

## 单个传入函数

取[逐环通道](filter.md#直接保留测试的二阶范数)。$\mathscr Y_i=\sigma(U,Y_1,\ldots,Y_i)$，传入函数 $F$ 为 $H,U$ 的任意给定实二阶读数。定义
$$
       f_i=\mathbb E[F\mid\mathscr Y_i,X_i]
                             -\mathbb E[F\mid\mathscr Y_i],
                 \qquad v_i=\mathbb E[f_i^2\mid\mathscr Y_i] .
$$
进入状态是 $X_0$，起始历史只有 $U$。对 $i\ge1$ 记
$$
       a_i=\mathbb E[f_{i-1}^2\mid\mathscr Y_i],\qquad
           \rho_i=\begin{cases}v_i/a_i,&a_i>0,\\0,&a_i=0.\end{cases}
$$
因 Markov 性，
$$
      f_i=\mathbb E[f_{i-1}\mid\mathscr Y_i,X_i]
                         -\mathbb E[f_{i-1}\mid\mathscr Y_i],
          \qquad 0\le\rho_i\le1.                                   \tag{1}
$$
若 $a_i=0$，(1) 也说明 $v_i=0$。相对于同一历史，$\rho_i$ 不超过 $X_{i-1}$ 和 $X_i$ 条件最大相关的平方。它只使用给定的 $F$，分母中还保留了本段报告对 $f_{i-1}$ 的直接预测部分。

任给 $\lambda>0$，
$$
 \boxed{\qquad
    \|\mathbb E[F\mid\mathscr Y_n,V,Z]-
                   \mathbb E[F\mid\mathscr Y_n,V]\|_2^2
       \le e^{-\lambda}\|F\|_2^2+
              \mathbb E\!\left[|F|^2
                \mathbf1_{\{\prod_{i=1}^n\rho_i> e^{-\lambda}\}}\right].
      \qquad}                                                       \tag{2}
$$
这里 $V$ 是末端原有资料，$Z$ 是新增资料，两者只经 $X_n$ 与过去相联。证明如下。置 $L_i=\prod_{j\le i}\rho_j$。在 $L_i=0$ 时当前和后续的 $v$ 几乎处处为零，规定商 $v_i/L_i=0$。由条件期望塔式，
$$
          \mathbb E[v_i/L_i\mid\mathscr Y_{i-1}]
             \le L_{i-1}^{-1}\mathbb E[a_i\mid\mathscr Y_{i-1}]
             = v_{i-1}/L_{i-1}
$$
在 $L_{i-1}>0$ 上成立。当 $L_n\le e^{-\lambda}$，对商积分即得右边第一项。余下部分直接用 $v_n\le\mathbb E[F^2\mid\mathscr Y_n]$。最后按正交投影，末端新增资料的增益至多 $\mathbb E v_n$。这也解释了允许在 $V$ 中加入与新增资料邻近的任意旧报告。

## 允许失效

例如有 $\theta<1$，$\rho_i\le\theta$ 除了一组可由 $\mathscr Y_i$ 检出的失效事件 $E_i$。若 $d\ge\|F\|_2$ 且
$$
           \mathbb E[|F|^2\mathbf1_{\cap_{i\in T} E_i}]
                                      \le d^2 \eta^{|T|}             \tag{3}
$$
对任意确定的层集合 $T$ 成立，取 $\lambda=n\log(1/\theta)/2$，由二项展开及 (2) 得
$$
      \|\mathbb E[F\mid\mathscr Y_n,V,Z]-
                 \mathbb E[F\mid\mathscr Y_n,V]\|_2^2
                \le d^2\big(\theta^{n/2}+(2\sqrt\eta)^n\big).
                                                                    \tag{4}
$$
只要求失效过多的事件满足相同的总上界也足够。这里 $\theta$ 不必小于空间图的分支数倒数。若能在平坦报告表中把一段有 $m$ 个自然长度的分隔分成至少 $c m^\delta$ 次这样的有效转移，$\delta>0$，则 (4) 给[低精度均方增量](../exit/coarse.md#参数和单场输入)所需的伸缩指数。尚须控制整道分隔面增大时的单步条件，不能把一个固定自然盒的估计用于任意大的面而忽略这一点。

有两种无需直接检验乘积的用法。

* 若各步对 $c_i=\mathbb E[\rho_i^\alpha\mid\mathscr Y_{i-1}]$ 有严格的小于一的上界，单凭这个量不一定给 (3)，因为 $F^2$ 能影响尚未观测的层。一项充分条件是沿按 $F^2$ 倾斜的真实路径，几乎处处有
$$
      \mathbb E[|F|^2\rho_i^\alpha\mid\mathscr Y_{i-1}]
            \le a\,\mathbb E[|F|^2\mid\mathscr Y_{i-1}],
                                  \qquad \alpha>0,\quad a<1 .
$$
  这时 (2) 的第二项至多 $e^{\alpha\lambda}a^n\|F\|_2^2$，取 $\lambda=n\log(1/a)/(1+\alpha)$。也可只对固定正比例的步骤有此界。其余步骤直接用 $\rho_i\le1$。
* 若失效事件只看分隔上的固定倍自然盒，且与高精度 $F$ 有足够间隙，则[远端加权乘积](divide.md#有远端权重的局部事件)给出 (3)，只须未加权的失效概率足够小以及各层选取的盒有界重叠。对于读一整道面的事件，可以改为给定该层两侧较远真记录后的概率小量，并在隔层取出不交的扩大壳。按原格 Markov 性，给定这些壳的共同真外部及 $F$ 的私有噪声后，壳内独立。选取固定比例的壳即可给 (3)。

## 一次条件总变差与传入函数的尾

给定 $\mathscr Y_i$，令 $\delta_i$ 为 $X_{i-1},X_i$ 联合律和两边缘乘积的总变差。再令
$$
      b_i(x)=
        \|\mathcal L(X_i\mid X_{i-1}=x,\mathscr Y_i)
                          -\mathcal L(X_i\mid\mathscr Y_i)\|_{\rm TV}.
$$
则在 $a_i>0$ 时，
$$
  \boxed{\quad
   \rho_i\le\frac4{a_i}\mathbb E[f_{i-1}^2 b_i(X_{i-1})\mid\mathscr Y_i]
       \le 4T\,\delta_i+
                   \frac4{a_i}\mathbb E[f_{i-1}^2
                      \mathbf1_{\{f_{i-1}^2>T a_i\}}\mid\mathscr Y_i].
      \quad}                                                       \tag{5}
$$
第一步对给定历史的两端联合律减乘积律使用[带权 Cauchy](filter.md#直接保留测试的二阶范数)，取输入 $f_{i-1}$ 和输出 $f_i$。第二步因 $0\le b_i\le1$ 且其条件均值等于 $\delta_i$。所以若 $\delta_i\le1/(16T)$ 且右端条件尾的未乘四倍的比例至多 $1/16$，可取 $\theta=1/2$。这只需考察传入函数在当前条件下的**相对**二阶尾。若有条件四阶，取 Cauchy 还可直接用
$$
          \rho_i\le4\sqrt{\delta_i}\,
                     \frac{\mathbb E[f_{i-1}^4\mid\mathscr Y_i]^{1/2}}
                          {a_i}.
$$
在高精度余差是稀有测试时，这个相对矩不由普通的固定矩界推出。式 (5) 把其所需的补充条件与普通匹配条件总变差分开，也保留第一式中二者可以负相关的可能。
