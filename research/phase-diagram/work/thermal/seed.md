# 稀疏随机点集的禁配概率与真实变温

在[擦圈主子式](../inequality/erase.md#主子式的变换)中，用 $W(D)$ 表示有限点集 $D$ 无禁配的概率。以下取零场，$N\ge3$，$\alpha=N/2$，使用[一个子格的度数表](side.md)的记号。研究推导，待复核。

## 结果

在体积 $V$ 的偶环面，给定全部偶点度数 $\mathcal D$，按原配对和[独立集的插入构造](../inequality/polygon.md#同时实现全部点集)取禁配图。更准确地说，先给定度数表再取圈组和置换，插入时不限制新点的度数。令 $W_{\mathcal D}(D)$ 为相应的条件无禁配概率，$\overline W_k$ 为它在 $k$ 点子集上的平均。则沿 $\beta_L\to\beta>0$，对每个固定 $k\ge1$，
$$
    \boxed{\qquad
         \overline W_k\longrightarrow
              (1-a)^{k-1}\big(1+(k-1)a\big)
                  \quad\text{于所有有限阶范数},
      \qquad a=\nu(X_0^2-Y_0^2).
           \qquad}                                                   \tag{1}
$$
对 $k\le N$ 不取条件时也可从[小点集 Gram 行列式](../inequality/polygon.md#小点集的行列式)计算。这里允许 $k$ 任意大。公式恰与每个点独立以概率 $a$ 入选、样本中入选数至多一相同。这不表示整张禁配图为一个随机完全子图，也不声称任意指定点集有此值。

取每点独立概率 $z/V$ 选点，$z\ge0$ 固定，则给定度数的无禁配概率趋于
$$
                             (1+a z)e^{-a z}.
                                                                    \tag{2}
$$
因此即使观察点数分布取 Poisson，无配对概率与一严格分离仍恰对应磁化为正。

## 有限图的全部主子式

按原零场配对抽图。点 $i$ 处给 $n_i$ 次配对访问和一份余量独立于其它点地分一个单位，分布为
$$
       (T_{i,1},\ldots,T_{i,n_i},T_{i,0})
                         \sim\operatorname{Dirichlet}(1,\ldots,1,\alpha).
$$
无访问时 $T_{i,0}=1$。令 $T_{\gamma i}$ 为闭环 $\gamma$ 在 $i$ 得到的各份之和。对任一组复数 $z_i$ 有
$$
 \boxed{\begin{aligned}
   \sum_D W_{\mathcal D}(D)\prod_{i\in D}z_i
    =\mathbb E\left[
      \prod_i (1+z_i T_{i,0})\,
      \prod_\gamma
         \left(1+\frac{1-e^{-\alpha\sum_i z_i T_{\gamma i}}}{\alpha}\right)
                                \ \middle|\ \mathcal D \right].
 \end{aligned}}                                                       \tag{3}
$$
空集项为一。该式也适用于任意有限零场铁磁图，条件可换成各条格边的全部副本数。右侧每份图上的整函数可以含 $z_i$ 的高次项，平均后这些项恰好全部相消。

证明先略去条件。用[主子式变换 (3)](../inequality/erase.md#主子式的变换)的 $r_i,M,R,F,U$。先令各 $z_i\ge0$，写 $Z=\operatorname{diag}(z_i)$，这里 $Z$ 不表示配分本身。将左侧 $W$ 换成 $W_r$，并在各 $z_i$ 处另乘 $r_i$，再乘 $U(r)$ 作 Laplace 变换，得
$$
      F\det(I+\alpha R Z)
       =\det(M)^{-\alpha-1}\det(M+\alpha Z).
                                                                    \tag{4}
$$
把 $M=\operatorname{diag}(t_i)-B$ 中的 $B$ 视为变元，$B_{ij}=J_{ij}/2$，对称、无对角。按对数行列式的迹级数，(4) 等于
$$
 \prod_i t_i^{-\alpha}(1+\alpha z_i/t_i)
    \exp\left\{\sum_{l\ge1}\frac1l\left[
      (\alpha+1)\operatorname{Tr}((t^{-1}B)^l)-
          \operatorname{Tr}(((t+\alpha Z)^{-1}B)^l)
                  \right]\right\},
                                                                    \tag{5}
$$
其中 $t$ 在矩阵处表示点对角阵。

在 $z=0$，指数中每条长度 $l$ 的有向闭步行带一根和因子 $\alpha/l$。指数展开后恰是普通配对图在将每次点访问换成 $t_i^{-1}$ 后的和。说明重数。把每条物理键的副本暂时编号，普通配对图上各闭环给一个定向，圈权 $N$ 变为 $\alpha$，再给有向闭环任取根并除以其长度。按副本删除编号时的各边阶乘与按步行的各边分配编号数相消，即使某条闭步行有重复周期，带编号后仍能逐个计数。若多条步行相同，指数中的阶乘处理它们的次序。单点 Laplace 变换把球面配对分母里的 $(\alpha)_{n_i}$ 抵消，$2^{-n_i}$ 已计入 $B$。

在每次点访问写 $t_i^{-1}=\int_0^\infty e^{-t_i u}\,du$，第二个迹的相应访问还乘 $e^{-\alpha z_i u}$。故 (5) 中每一闭环相对于 $z=0$ 的乘子就是 (3) 对该闭环的因子，此时用实际分得的时长 $u$。开头点因子 $t_i^{-\alpha}$ 给余量 $u_0$ 的密度 $u_0^{\alpha-1}/\Gamma(\alpha)$，乘 $1+\alpha z_i/t_i$ 后恰给额外的 $1+z_i u_0$。反变换将每个点的时长和固定为 $r_i$，除以 $r_i$ 正是所列 Dirichlet 分配。置 $r_i=1$ 即得 (3) 的普通平均。两边按每条物理键的重数逐项相等，故可给定全部重数再归一，也可再收缩到 $\mathcal D$。连续的严格正 $r$ 上能逐项反变换，因为每个固定重数只出现有限个分配积分。取复 $z$ 用整函数唯一性。对有界 $\max|z_i|$，整函数的绝对值由 $\exp(C\sum_i|z_i|)$ 控制，这里用了每点的所有份额和为一。

## 大圈和小圈

在 (3) 取 $z_i=z/V$，记 $t_\gamma=V^{-1}\sum_i T_{\gamma i}$，$t_0=V^{-1}\sum_i T_{i,0}$。有
$$
            t_0+\sum_\gamma t_\gamma=1,
      \qquad
            \mathbb E\sum_\gamma|t_\gamma-p_\gamma|^2\le 1/V .
$$
后一式由给定配对图后各点独立、条件均值为 $n_i(\gamma)/(\alpha+n_i)$、同点方差和至多一。故按原长度排序，(1) 所引的[宏观分拆](side.md#结论)也适用于 $t_{(j)}$，极限为 $aP_j$。并且
$$
           \lim_{J\to\infty}\limsup_V
                  \mathbb E\sum_{j>J} t_{(j)}^2=0 ,
$$
由 $p_{(j)}\le K/(\alpha jV)$ 及 $K/V$ 的二阶矩界即可。

对固定复紧集，$1+\alpha^{-1}(1-e^{-\alpha z t})=e^{z t}+O(t^2)$，$0\le t\le1$。在 (3) 中将所有 $j>J$ 的因子换成指数，再把余量乘积换成 $e^{zt_0}$，误差的平均绝对值至多
$$
                         C_z\left(V^{-1}+\mathbb E\sum_{j>J} t_{(j)}^2\right).
$$
用前 $J$ 个大小的条件收敛及 $\sum P_j=1$，随后令 $J\to\infty$，可知 (3) 的条件均值在 $L^1$ 中趋于
$$
     e^{(1-a)z}\,G(a z),\qquad
     G(u)=\mathbb E\prod_j
                   \left(1+\frac{1-e^{-\alpha u P_j}}\alpha\right).
                                                                    \tag{6}
$$

## 一次项以外全消去

按份额偏置顺序写 $P$，首项 $x$ 的密度为 $\alpha(1-x)^{\alpha-1}$，余项除以 $1-x$ 后独立且服从原分拆。故
$$
 G(u)=\int_0^1 \alpha(1-x)^{\alpha-1}
       \left(1+\frac{1-e^{-\alpha u x}}\alpha\right)
                               G((1-x)u)\,dx.
$$
$G(0)=1$，各阶 Taylor 系数逐次唯一，因为第 $j\ge1$ 阶未知量的系数为 $\alpha/(\alpha+j)<1$。直接代入 $G(u)=1+u$ 成立。确实令 $y=1-x$，含指数的待减项恰为
$$
        \int_0^1 y^{\alpha-1} e^{-\alpha u(1-y)}(1+uy)\,dy
          =\frac1\alpha\,[y^\alpha e^{-\alpha u(1-y)}]_0^1
          =\frac1\alpha .
$$
其余项为 $(\alpha+1)/\alpha+u$。因此 (6) 等于 $e^{(1-a)z}(1+a z)$。由上述紧集界在围道上取系数，再用 $\binom Vk/V^k\to1/k!$，得 (1)。将 $z_i$ 取为 $z/(V-z)$ 并乘回 $(1-z/V)^V$ 得 (2)。

## 真实变温所见的损失

令 $W_k(\beta,L)=\mathbb E\overline W_k$。在未取极限的图上，给定 $\mathcal D$ 后 $\overline W_k$ 不再含逆温度，因为全图的温度因子恰为 $\beta^K$。于是
$$
              \partial_{\log\beta}\log W_k(\beta,L)
              =\frac{\operatorname{Cov}(K,\overline W_k)}{W_k(\beta,L)} .
$$
(1) 对收敛温度列成立，且极限连续，所以在各正紧逆温区间 $J$，
$$
       \int_J |\partial_{\log\beta}\log W_k(\beta,L)|^2
                            \frac{d\beta}{V\beta}\longrightarrow0 .
$$
这里用 $a<1$ 及 $\int_J\operatorname{Var}K\,d\beta/\beta\le C_J V$，后者由 $\partial_{\log\beta}\mathbb E K=\operatorname{Var}K$ 及边强导数界。若出现从有序 $\beta_0$ 到零磁化 $\beta_1>\beta_0$ 的重入，则
$$
      \lim_{k\to\infty}\lim_{L\to\infty}\frac1k
          \int_{\beta_0}^{\beta_1}\partial_{\log\beta}\log W_k(\beta,L)
                                          \frac{d\beta}{\beta}
                        =-\log(1-a(\beta_0))>0 .
$$
这里取的是 $V$ 极限后再增大 $k$，并未取得每个额外随机点的温度响应符号。逐自避路权的温度单调也不宜预设，见[稠密路径](dense.md)。
