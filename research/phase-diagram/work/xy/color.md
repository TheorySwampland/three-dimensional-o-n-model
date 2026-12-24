# 两组不相交的箭头与次幂矩

研究推导，待复核。有限连通零场铁磁 XY 图，边强 $J_e\ge j_*>0$。写 $F_t$ 为强度 $tJ$ 下的未归一化 Fourier 系数，$G(d)=F_1(d)/F_1(0)$。在散度为整数表 $d$ 的一份有向 Taylor 流 $n$ 上，逐箭头独立以概率 $t$ 保留，记保留表 $A$、保留散度 $B=\partial A$。对总荷为零的整数表 $h$ 写
$$
                    W_h(A)=\frac{F_t(B-h)}{F_t(B)} .
$$
它只读保留散度，而分子分母都用保留部分的强度。

## 结论

给整数 $k\ge2$，$0<t<1/k$。设 $h$ 是至多 $l$ 个偶极的和，端点任意。存在只依赖 $k,t,l,j_*$ 的 $\epsilon\in(0,1)$，使
$$
  \boxed{\qquad
       \mathbb E_d W_h=\frac{G(d-h)}{G(d)},\qquad
       \mathbb E_d W_h^\epsilon
                         \le\left[\frac{G(d-kh)}{G(d)}\right]^{\epsilon/k}.
  \qquad}                                                           \tag{1}
$$
这里没有给 $d$ 的腿数加限制。第一项的均值和第二项上界所用的移荷次数不同。比如 $d=0$，$k=2$，$h=x-y$，只用 Jensen 上界为 $G(h)^\epsilon$，而 (1) 用 $G(2h)^{\epsilon/2}$。在三维闭温带，全格极限中 $G(2h)=o(G(h)^2)$ 见[零融合](../../../ising-to-o-n/work/xy-threshold/zero.md#定理)。

普通源 $d=x-z$，$h=x-y$，令 $k=2$。第一项的均值是 $G(y-z)/G(x-z)$，而
$$
       \mathbb E_d W_h^\epsilon\le
        \left[\frac{G(x-y)G(y-z)}{G(x-z)}\right]^{\epsilon/2}.         \tag{2}
$$
这里用[同号两腿上界](../../../ising-to-o-n/work/infrared/charged.md#条件下界)。在给定**未保留**的其余箭头时，$B$ 也能由 $d$ 算出。其余箭头在源 $d-h$ 和 $d$ 下的概率密度比正是 $W_h/\mathbb E_d W_h$。故任意固定比 $1/2$ 多的箭头比例都给出一个区分远距源点的有限图估计，两种记录的亲和度至多为
$$
       \left[\frac{G(x-y)G(x-z)}{G(y-z)}\right]^{\epsilon/(4(1-\epsilon))}.
                                                                        \tag{3}
$$
将 $\epsilon$ 减到小于 $1/2$ 后，在 $\epsilon$ 次和一次之间用 Hölder 即得此式。

## 一枚箭头的有限比较

将每支箭头独立染成 $1,\ldots,k$ 中的一色或留白，各色概率 $t$，留白概率 $1-kt$。记颜色表为 $A_1,\ldots,A_k$。固定 $n$，各箭头都带标号。若 $f$ 是一份颜色表的正函数，只改动一枚箭头是否属于这一色时函数比在 $[1/C,C]$ 内，则
$$
              \mathbb E\prod_{i=1}^k f(A_i)
                    \ge(\mathbb E f(A_1)^\epsilon)^{k/\epsilon}     \tag{4}
$$
对某个只依赖 $k,t,C$ 的 $\epsilon>0$ 成立。允许各色用不同的函数，右边相应地为各自的 $\epsilon$ 次均值开 $1/\epsilon$ 次幂的积。

先考虑一枚箭头。把各函数在该色没有箭头时的值归一化成一，出现时的值为 $e^{a_i}$，$|a_i|\le\log C$。所需即
$$
       \log(1-kt+t\sum_i e^{a_i})
            \ \ge\ \frac1\epsilon\sum_i\log(1-t+t e^{\epsilon a_i}).
$$
左边减 $t\sum_i a_i$ 至少为 $c\sum_i a_i^2$。事实上左边的 Hessian 是一组取 $0,e_1,\ldots,e_k$ 中一值的随机列的协方差，$e_i$ 为标准基。各取值概率在给定紧盒上一致离零，仅用零和各个 $e_i$ 之间的配对就有正定下界。右边减同一线性项至多 $\epsilon\sum_i a_i^2/8$，因为 Bernoulli 方差至多 $1/4$。取 $\epsilon$ 足够小即得一枚的结论。逐次积分时把相应函数换成该坐标上 $\epsilon$ 次均值开 $1/\epsilon$ 次幂，其余坐标的函数比仍在原区间内，故可迭代得到 (4)。

对 $f=W_h$，该比值条件由[任意背景下的一条边 (1)](coin.md#结论)给出，那里 $s\ge1/2$ 只为统一常数，此处取 $s=t$，实际强度下界为 $t j_*$ 即可。具体地 $B$ 增加 $\xi$ 时，函数比为 $r_{-\xi}^t(B-h)/r_{-\xi}^t(B)$。因此 (4) 适用。

## 移动多个荷

现在对整张 $n$ 积分，再用 Jensen 得
$$
       \mathbb E_d\prod_{i=1}^k W_h(A_i)
                   \ge (\mathbb E_d W_h(A_1)^\epsilon)^{k/\epsilon}.
$$
左侧恰为 $G(d-kh)/G(d)$。确实固定 $k$ 组保留散度 $b_i$ 后，它们的联合权为
$$
       F_{1-kt}\left(d-\sum b_i\right)
                       \prod_i F_t(b_i) / F_1(d).
$$
各个分子把 $b_i$ 换成 $b_i-h$，改求和变量即得。只移一组给出 (1) 首式。这也说明不能在 (4) 的证明中直接取 $kt=1$，即使每组散度和满图源的关系仍然精确，一枚箭头上的 Hessian 已有零方向。

## 全格单源上的保留表

取三维最近邻模型，$\beta_\chi\le\beta\le\beta_c$，用[普通单源流](../../../ising-to-o-n/work/embedding/association/alpha-prefix.md#有向流的记号) $\mathcal Q_x$。对每一色保留表 $A$，取有限连通边集 $D$ 增至全格，在 $D$ 内用强度 $t\beta$ 的未归一化系数作
$$
          W_{h,D}=\frac{F_t^D(\partial A|_D-h)}
                             {F_t^D(\partial A|_D)} .
$$
这里 $\partial A|_D$ 表示先把箭头表限制到 $D$ 再取散度。$D$ 含有实现 $h$ 的固定有向箭头表 $a$。则 $W_{h,D}$ 几乎处处并在全部固定有限次矩下收敛到 $W_{h,\infty}$，与穷竭无关。确实它是
$$
             \prod_{e\ {\rm 有向}}(A_e)_{\underline {a_e}}
                                            (2/(t\beta))^{a_e}
$$
给定 $B$ 及 $D$ 外这一色的箭头后的条件期望。这个有限窗核可以先给定其它颜色的全部箭头，余下的约束仅为本色内部散度。原表在固定有限窗有所有矩，故逆鞅收敛即给结论。

给定每色的 $B$ 和各色在 $D$ 外的全部箭头，内部各色相互独立，各用自己的有限窗核。因此 $k$ 色 $W_{h,D}$ 的积的均值恰为上述 $k$ 份下降阶乘积的均值，等于 $a_{x-kh}$。这里 $a_P$ 是总荷一的单源系数，先对各色独立标号还原整流的下降阶乘，再用所引单源换荷式 (2)。对任意固定的 $D$，$W_{h,D}$ 仍满足一枚箭头的函数比界，故 (4) 仍可先在给定整流后使用。送 $D$ 至全格，得到
$$
        \mathbb E_{\mathcal Q_x} W_{h,\infty}=a_{x-h},\qquad
        \mathbb E_{\mathcal Q_x} W_{h,\infty}^{\epsilon}
                                \le a_{x-kh}^{\epsilon/k}.           \tag{5}
$$
无源时同法将两个系数换成普通零场矩。这里 $W_{h,\infty}$ 允许读本色散度和本色箭头在无限远保留的信息，不能从有限图的 (3) 直接判定全格只读另一色的亲和度上界。

特别当 $k=2,\ t<1/2,\ h=x-y$，第一项均值恒为一，次幂矩却至多为 $a_{2y-x}^{\epsilon/2}$，随 $|x-y|\to\infty$ 趋于零。在任意固定二进半径上，$W_{h,\infty}>a_{2y-x}^{1/4}$ 的概率至多为 $a_{2y-x}^{\epsilon/4}$。由[严格幂及近腿界](endpoint.md#二荷的增长)，任取一列满足 $|x-y_n|\ge 2^n$ 的点，几乎处处 $W_{x-y_n,\infty}\to0$。结论包括一切指定的闭温带温度。
