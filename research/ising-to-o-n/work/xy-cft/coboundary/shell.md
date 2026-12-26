# 普通磁源中半径乘积接近一的部分

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$ 的[体窗单位](../normalization.md)。以下给出非负的实格点读数，不必先证明格点磁迹的表面收敛。对所有体积归一聚点成立，允许二点有接触质量。

## 保留一次薄层

取单位球面 $e_1$ 附近的反演不变开片
$$
 D=\{e^u\omega:\ |u|<1/20,\quad\omega\in\mathbb S^2,\quad
                                    |\omega-e_1|<1/20\}.
$$
取紧支于 $D$ 的连续双分量实窗 $F$，记 $F^I(x)=F(Ix)$，$Ix=x/|x|^2$。令 $a\downarrow0$，取 $\eta=\sqrt a$，更一般地 $\eta\to0$，$a/\eta\to0$ 即可。定义
$$
 \begin{split}
 \mathcal B_a(F)={}&
   \sum_{n\ge1}\frac{1}{2\eta\,n!}
          \left(\frac{a^3}{b(a)}\right)^n
     \sum_{l_1,\ldots,l_n\in\mathbb Z^3}
       \mathbf 1\left\{\left|\sum_{i=1}^n\log|a l_i|\right|<\eta\right\}
       \left\langle\prod_{i=1}^n (F(a l_i)\cdot s_{l_i})\right\rangle .
                                                                    \tag{1}
 \end{split}
$$
只取落入支撑的位点，允许重复。它是相同磁源的指数级数按腿表保留一层，再除以层宽。若 $F$ 分量非负，每项均非负，见[分量正性](../../os/cluster.md#分量不等式)。奇数项消失。若需要有限阶读数，可在任意趋于无穷的次数处截断。

沿体窗单位场律收敛到 $P$ 的任一格距列，(1) 收敛到只依赖 $P$ 的 $\mathcal B_P(F)$。关于同一紧支撑上的复连续 $F$，这些函数整解析，在每个一致范数球上有共同上界，级数尾在小格距一致趋零。若 $P$ 无接触，极限就是
$$
 \mathcal B_P(F)=\sum_{n\ge1}\frac1{n!}
   \int \delta\left(\sum_i\log|x_i|\right)
       \left\langle\prod_i (F(x_i)\cdot\Phi(x_i))\right\rangle_P
                 \,d^{3n}X .                                       \tag{2}
$$
若有接触，(2) 的分离紧片版本仍成立。$\delta$ 表沿等值面的余面积公式，即面元除以约束梯度的长度。下面直接构造含接触时的完整极限。

## 共同移动全部位点

取非负光滑紧支 $\chi$，支在 $(-1/20,1/20)$，积分为一，置 $c_a=a\sum_j\chi(aj)$。对每个分量表 $\mathbf c=(c_i)_{i=1}^n$，写
$$
 g_X(t)=\sum_i\log|x_i+t e_1|,\qquad
 H_X(t)=\chi(t)\prod_i F^{c_i}(x_i+t e_1).
$$
在 $H_X$ 有可能非零的区域，
$$
             g'_X(t)=\sum_i\frac{x_i\cdot e_1+t}{|x_i+t e_1|^2}
                                   \ge c n .
$$
可把 $X$ 限在一个固定的 $B(e_1,1/4)^n$ 内，在这里整个 $\chi$ 区间都有此界。靠近该球的边界 $H_X$ 恒零。

用原格平移不变性，在每项中把所有位点共同平移 $j e_1$，再按 $a\chi(aj)/c_a$ 平均。则 (1) 是逐阶、逐分量以原格归一磁矩测度积分
$$
           W_{a,\mathbf c}(X)
           =\frac{a}{2\eta c_a}\sum_{j\in\mathbb Z}
                    H_X(aj)\mathbf 1\{|g_X(aj)|<\eta\}              \tag{3}
$$
再乘 $1/n!$ 的和。所选时间区间长度至多 $C\eta/n$，所以
$$
              |W_{a,\mathbf c}(X)|
                    \le C\|F\|_\infty^n (1/n+a/\eta).               \tag{4}
$$
对于固定 $n$，(3) 一致收敛于紧支连续核
$$
          W_{\mathbf c}(X)=
      \frac{H_X(t_X)}{g'_X(t_X)},\qquad g_X(t_X)=0,                   \tag{5}
$$
没有根时按零计。确实先把和换成积分，误差由 $H_X$ 在步长 $a$ 上的共同连续模及区间的两端格胞 $O_n(a/\eta)$ 控制。再作 $s=g_X(t)$ 换元即得 (5)，$\chi$ 在端部恒零保证根进出时的连续性。对光滑 $F$ 总误差为 $O_{n,F}(\eta+a/\eta)$。

由[磁矩测度的一致紧集质量界](../../os/field.md#一致矩和强对偶选择)及分量正性，可在每个固定阶使用 (5) 的连续核取极限。具体地，在固定球上的偶数阶总质量，对每张分量表至多 $(n-1)!!\,C^n$，由[配对上盖](../../os/cluster.md#分量不等式)和体窗单位得到。即使对 $2^n$ 张表求和，除以 $n!$ 后也在任意一致范数球上可和。由 (4) 得到所述整解析与尾界。将 (5) 对 $P$ 的磁矩测度积分并逐阶求和就是 $\mathcal B_P$，这一定义没有把分布直接限制到超曲面上。

在分离紧片上，磁矩有连续密度。将 (5) 写成 $\int H_X(t)\delta(g_X(t))dt$，在每个 $t$ 把 $X$ 整体平移回去，密度不变，$\int\chi=1$，于是得到 (2) 的相应项。若无接触，全部对角没有磁矩质量。可以先在积分中要求所有点彼此相距超过 $\epsilon$，这是共同平移不变的限制，再令 $\epsilon\downarrow0$。先用正窗及正磁矩测度的单调收敛，复窗受各分量绝对值控制。这给出完整的 (2)。

## 一份源的反演比较

若对两份聚点 $P,Q$，有
$$
                   \mathcal B_P(F)=\mathcal B_Q(F^I)                 \tag{6}
$$
对某个反演不变且交单位球面的小开片中的全部非负连续紧支双窗成立，则所有分离磁矩均有
$$
                  S_n^P(X)= S_n^Q(X)=S_n^P(\mathcal J X),           \tag{7}
$$
其中 $\mathcal J$ 是[各腿半径几何平均的反演](radius.md)。确实在 (6) 取源的各次系数并极化，允许各腿有任意互离小支撑和各自的实分量。对这些项使用 (2) 即可。在右侧反演全部变量，$\delta$ 的自变量变号，体积 Jacobian 为 $\prod|x_i|^{-6}$，在等值面恰为一。由分离点连续性及局部测试得
$$
                       S_n^P(X)=S_n^Q(IX)
                        \quad\text{当}\quad\prod |x_i|=1 .
$$
这里只需在上述开片中取点。由[固定半径的动极点](unit.md)得到 (7)。

反之，若无接触且 (7) 成立，(2) 及同一换元即得 (6)。对于已有[非高斯严格复返场](../../non-gaussianity/recurrence/strict.md)的一条子列，取 $P=Q$，(6) 和该场全阶共形等价。由[一枚动根](radius.md#一枚动根给全部尺度)即可，不必假设先有伸缩律。
