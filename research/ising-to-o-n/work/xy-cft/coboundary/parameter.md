# 一个实参数上的非负磁源

**条件定理，研究推导待复核。** 用[普通磁源的薄层](shell.md)中固定的 $D,\mathcal B_a$。在 $D$ 内再取一个较小的反演不变开片 $D_0$，闭包在 $D$ 内且交单位球面。固定以下一条磁源曲线，所有格距和磁阶共用。

* $f_j$ 是支在 $D_0$ 内、一致范数至多一的非负双分量连续窗，取其线性包在 $C_0(D_0;\mathbb R^2)$ 中稠密。向 $D$ 内作零延拓。
* 取 $\lambda_j\in[j,j+1)$ 在有理数域上线性无关，逐个避开已选数的可数有理线性包即可。令 $w_j=e^{-\lambda_j^2}$。

置
$$
        F_t=\sum_{j\ge1} w_j
          \big(e^{-\lambda_j(t^2+t)} f_j+
                   e^{-\lambda_j(t^2-t)} f_j^I\big),
       \qquad f_j^I=f_j\circ I,\qquad I x=x/|x|^2.                 \tag{1}
$$
实数时 $F_t$ 分量非负，$F_{-t}=F_t^I$。复参数时该曲线在一致范数下整解析。所有窗可以共同乘任意固定正常数。以下只在 $[-1,1]$ 上均匀抽一个 $t$。

## 两个独立格距

下列一项原格检验，与[非高斯共形全极限及任意正标量归一化的非零弱极限分类](../transfer.md)等价，
$$
  \boxed{\qquad
      \lim_{\delta\downarrow0}\ \liminf_{a,b\downarrow0}
         \Pr_t\{\mathcal B_a(F_t)+\delta\ge\mathcal B_b(F_{-t})\}
                                   >\tfrac12 .
        \qquad}                                                     \tag{2}
$$
这里 $b$ 表第二个格距，体窗单位对每个格距仍分别选取。若对同一条[非高斯严格复返子列](../../non-gaussianity/recurrence/strict.md)只令 $a=b$ 沿该列下降，则相应检验等价于该场全阶共形。两版均不用指定维数，不依赖 $B>0$。原格概率下界尚未取得。

取任意两份体窗聚点 $P,Q$。选到达它们的格距列。由[共同平移给出的收敛](shell.md#共同移动全部位点)和闭半线的有界逆 Fatou，(2) 给出
$$
             \Pr_t\{\mathcal B_P(F_t)\ge\mathcal B_Q(F_{-t})\}
                                   >\tfrac12 .
$$
先对每个固定 $\delta>0$ 操作，再令 $\delta\downarrow0$。互换格距，取 $-t$，即得另一方向也超过一半。所以等号有正测度。由整解析性，
$$
                      \mathcal B_P(F_t)=\mathcal B_Q(F_{-t})
                                  \quad(t\in\mathbb R).             \tag{3}
$$
同列的版本取 $P=Q$ 即可。概率超过一半也可换成两份读数之差趋零的 $t$ 集具有正测度，此时不必讨论符号。

## 分开每个多重次数

记 $\mathcal E(F)=\mathcal B_P(F)-\mathcal B_Q(F^I)$。把 (1) 代入 $\mathcal E$ 的绝对收敛级数，得
$$
      \mathcal E(F_t)=\sum_{\alpha,\beta} c_{\alpha,\beta}
                              e^{-A_{\alpha,\beta}t^2-B_{\alpha,\beta}t},
       \qquad
       \begin{cases}
         A_{\alpha,\beta}=\sum_j(\alpha_j+\beta_j)\lambda_j,\\
         B_{\alpha,\beta}=\sum_j(\alpha_j-\beta_j)\lambda_j .
       \end{cases}                                                  \tag{4}
$$
$\alpha,\beta$ 为有限支非负整数表。$c_{\alpha,\beta}$ 正是把各个 $w_j f_j,w_j f_j^I$ 的振幅独立看待时的多元 Taylor 系数。由于各份磁矩非负且 $F_0$ 有界，$\sum |c_{\alpha,\beta}|$ 不超过 $\mathcal B_P(F_0)+\mathcal B_Q(F_0)$。有理无关性保证没有两个不同标签有相同的 $(A,B)$，且 $|B|\le A$，每个有界 $A$ 区间只有有限个标签。

若有非零系数，先在其中取最小 $A_0$，再取最小 $B_0$。在 (4) 乘 $e^{A_0 t^2+B_0t}$ 令 $t\to+\infty$。同 $A_0$ 的其余项消失。所有更大的 $A$ 至少为某个 $A_1>A_0$，$t\ge1$ 时乘后的指数至多
$$
                   -(A_1-A_0)t^2+(A_1+B_0)t .
$$
故极限为指定的非零系数，与 (3) 矛盾。于是 $\mathcal E$ 在上述各窗的每个有限线性组合上恒零，再由连续性得到 $D_0$ 内所有窗的等式。

## 回到磁场

由[一次薄层的反演比较](shell.md#一份源的反演比较)，$P,Q$ 分离磁矩全部相同且满足半径对合。全列版本中，取已知的无接触非高斯聚点作 $Q$。由于体窗方差已归一，共同的分离二点留下的接触质量为零。配对上盖遂排除高阶对角质量。矩确定性和[归一化分类](../normalization.md#只需要哪一种唯一性)给出全格距非高斯极限及它的伸缩律。代入半径对合即得所有阶的反演律。若只沿一条严格复返子列，改用[两团与一枚动根](radius.md)取得各阶的伸缩和反演。

反向由无接触时的[薄层公式](shell.md#保留一次薄层)，反演在 $\prod_i|x_i|=1$ 上的场强与体积乘数均为一，故两份读数的极限相同。对任意固定 $\delta>0$，(2) 中概率趋于一。

(1) 的级数和薄层中的磁阶均允许截断，只需两个截断级数各自趋于无穷。前者在 $[-1,1]$ 上一致收敛，后者由薄层核的共同上界控制。
