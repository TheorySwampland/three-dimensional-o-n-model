# 参考锥壳的线性方差和统一对数半径

**研究推导，待复核。** 采用[归一试验壳](../frame/ring.md#小剂量锥壳的首铃概率和迹的费用)的连续势核 $U=\alpha G$，$3/2<\rho<\sigma<2$，合格的二进半径 $r_1<\cdots<r_n$，$\int U w_i=1$，$v=\sum_i w_i$。可取合格壳的任意子列，方向也可在各壳上预定，内外边界保留共同的固定间隙。对 Lipschitz 函数 $H$ 写参考开链级数
$$
     R_H(z)=H(0)+
       \sum_{k\ge1} z^k\int
                 H(x_k)\prod_{i=1}^k v(x_i) U(x_{i-1}-x_i)
                    \,d\mathbf x,\qquad x_0=0 .
$$
这是[弱桥](bell.md#参考开链的两侧)中的位移读法，已将次序反过来。下文的迹计算只针对参考过程。

## 结论

记 $\mu_i(dx)=U(x)w_i(x)\,dx$，$\mu=\sum_i\mu_i$，令
$$
   V_n=\iint
     \left\{U(x-y)\left(\frac1{U(x)}+\frac1{U(y)}\right)-1\right\}
                                                 d\mu(x)d\mu(y) .
$$
存在与 $n$ 无关的 $c>0,C<\infty$，使 $|z|\le c$ 上有
$$
 \boxed{\begin{aligned}
      \log R_1(z)&=n z+\frac12 V_n z^2+O(n|z|^3),\\
      R_H(z)/R_1(z)&=H(0)+O(|z|\|H\|_{\rm Lip}),\\
                          0&\le V_n\le C n .
 \end{aligned}}                                                     \tag{1}
$$
对数从原点零值出发。若全部壳上的任意两根方向夹角至多 $\pi/3$，另有 $V_n\gtrsim n$。连续过程允许常数死亡。

在一列越来越多的合格壳上，不要求 $V_n/n$ 事先收敛。对复紧集中的 $z$ 和一致 Lipschitz 有界的 $H$，由此有
$$
       e^{-z\sqrt n} R_H(z/\sqrt n)
              = H(0)e^{z^2 V_n/(2n)}+O(n^{-1/2}).                 \tag{2}
$$

## 扣去一个常数方向

在各个壳上用概率测度 $\mu_i$，取直和 $L^2(\mu)$。置
$$
      T(y,x)=\frac{U(y-x)}{U(x)},\qquad S=T-\mathbf1\mu ,
$$
其中 $\mathbf1\mu$ 为核恒一的秩一算子。$T$ 从当前壳 $j$ 向外壳 $i>j$ 有一份接近常数的费用，$S$ 将该常数扣掉，改在内壳保留常数。这两个算子用相反的权。

给每个壳乘 $d_{+,i}=2^{-i/2}$ 或 $d_{-,i}=2^{(i-n)/2}$，记该对角乘子为 $D_\pm$。有
$$
  \left\|(D_+^{-1}T D_+)_{ji}\right\|_{\mathfrak S_3}
   +\left\|(D_-^{-1}S D_-)_{ji}\right\|_{\mathfrak S_3}
                                  \lesssim 2^{-|i-j|/2}.            \tag{3}
$$
对从第 $j$ 壳到第 $i$ 壳的行积分范数也成立，行积分取核的模。事实上 $i>j$ 时
$|T(y,x)-1|\lesssim 2^{j-i}$，$i<j$ 时 $|T(y,x)|\lesssim 2^{i-j}$，都是[壳间比较 (4)](../frame/ring.md#以首铃所在的壳计数)中先固定 $x,y$ 的核界。故两份加权核在不同壳间的二阶 Schatten 范数已经足够。同壳用 $x=r_i u$，概率密度有界，$T$ 的核至多为 $C|u-u'|^{-\sigma}$。分距积分给每个二进小距 $a$ 的算子范数上界 $C a^{3-\sigma}$，二阶 Schatten 范数平方上界 $C a^{3-2\sigma}$，三次和开根仍可对 $a$ 求和。$S$ 只多一份秩一常数。

于是 $T,S$ 的谱半径一致有界，由 (3) 在块上求行和及列和即可。对 $k\ge3$ 有
$$
          |\operatorname{tr}T^k|+|\operatorname{tr}S^k|
                                       \le C^k n .                  \tag{4}
$$
事实上在各自的权下沿壳号的循环求迹，前三项用 Schatten 三次范数，其余用算子范数，费用由 $C^k$ 乘壳号距离的指数衰减支付，留首壳 $n$ 种取法即可。

## 秩一预解式

在统一小盘中有
$$
    R_1(z)=1+z\mu (I-zT)^{-1}\mathbf1,\qquad
     R_1(z)^{-1}=1-z\mu (I-zS)^{-1}\mathbf1 .
$$
后一式只用两份预解式相减，尤其 $R_1$ 无零点。对数求导，
$$
    \frac{R'_1(z)}{R_1(z)}
        =\operatorname{tr}\big[(I-zT)^{-1}
                      (\mathbf1\mu)(I-zS)^{-1}\big].
$$
读 $z^{k-1}$ 项恰是 $\operatorname{tr}(T^k-S^k)$。$k=1,2$ 时只对差求迹，因望远镜展开中的各项都有一个秩一因子。分别得到 $n$ 及 $2\mu T\mathbf1-n^2=V_n$。后者按不同壳及同壳分别用上文的核界，在异壳上被积函数绝对值至多 $C2^{-|i-j|}$，故 $V_n=O(n)$。其非负性也直接来自从零出发、势核为 $U$ 的参考过程，$R_1$ 是占时指数矩，二阶对数导数是方差。若全部方向夹角至多 $\pi/3$，则 $|x-y|\le\max(|x|,|y|)$，被积函数至少为 $\min(U(x),U(y))/\max(U(x),U(y))$，在同壳有统一正底。合计得下界。三次起用 (4) 得 (1) 首行。

最后
$$
        R_H(z)/R_1(z)
             =H(0)+z\mu(I-zS)^{-1}(H-H(0)).
$$
在第 $i$ 壳上 $|H-H(0)|\lesssim r_i\|H\|_{\rm Lip}
\lesssim 2^{i-n}\|H\|_{\rm Lip}$。故 $D_-^{-1}(H-H(0))$ 的上确界至多 $C\|H\|_{\rm Lip}$，而 $\mu D_-$ 的质量有界。由 (3) 的绝对行和版得 (1) 次行。以上估计都与壳号间是否还有未选用的半径无关。
