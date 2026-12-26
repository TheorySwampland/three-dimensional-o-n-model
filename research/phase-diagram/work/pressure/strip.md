# 等增压场带中的有符号温度积分

**研究推导，待复核。** 取[真实最近邻响应](budget.md)的三维模型及记号，任意固定有限 $N\ge2$，逆温在正紧区间内。以下 $p(\beta,h)$ 是体压强，$p(\beta)=p(\beta,0)$。取小参数 $u>0$，在每个逆温度上令 $b_\beta(u)>0$ 满足
$$
                       P_\beta(b_\beta(u))=u .
$$
有唯一解，且 $u\downarrow0$ 时 $b_\beta(u)$ 一致趋零。事实上正场下 $M_\beta(h)>0$，并由有限图的横向行和保留对角项及单点更新在 $0<h\le1$ 给出 $M_\beta(h)\ge c h$。

## 固定距离检验

设 $J=[a,c]$，$a<c$。给每个温度上一族读数 $D_\beta(h)$，写
$$
       B_t(D;J)=\int_a^c d\beta
                \int_{t\le P_\beta(h)\le2t} h D_\beta(h)\,dh .
$$
取 $d(\beta,h)=D_\beta(e_1,h)$ 为最近邻点积在加场前后的差。又令 $R=\lceil L t^{-1/3}\rceil$，$L$ 充分大且固定，取
$$
             Y_{\beta,t}(h)=\min_{R\le |x|_2\le2R}D_\beta(x,h) .
$$
与[长短键判据](../response/criterion.md)相比，整个场带和温度区间使用同一批距离。若 $a=\beta_*<c<\beta_c$，则
$$
    \boxed{\qquad
       B_t(Y;J)\asymp |J|t^2,\qquad
       \frac{B_t(d;J)}{B_t(Y;J)}
             \le C |J|^{-1}t^{3/8}
             \le C_L |J|^{-1}R^{-9/8}.
              \qquad}                                             \tag{1}
$$
这是有符号上界，完全不要求最近邻响应的负部估计，也不要求 $(\beta_*,c)$ 内的周期磁化率处处发散。若能在假设的某一段上让 $R^{9/8}B_t(d;J)/B_t(Y;J)$ 沿一列小场无上界，即可排除阈值差。若两端均属于 $\mathcal D_N$，且整段 $m_*=0$，则 (1) 左端的分子还可加绝对值。分母换成指定的任一条所列长键仍然成立。

对有序重入有另一种必要条件。若 $m_*(a)>0$ 而 $m_*(c)=0$，则
$$
                 B_t(d;J)\le -c_J t^{1+2/(1+\alpha)} .             \tag{2}
$$
其中 $N=3$ 可取 $\alpha=1/23$，$N\ge4$ 可取任意 $0<\alpha<3/65$，见[分量数的输入](budget.md#先用对数尺度排除重入)。$N=2$ 已由 Ginibre 排除这一情形。若 $a\in\mathcal D_N$ 而 $S(c)<\infty$，则更有 $B_t(d;J)\sim -t^2/(2S(c))$。

## 沿一条等增压线

隐函数求导给
$$
        \partial_\beta b_\beta(u)
           =\frac{-3d(\beta,b_\beta(u))}{M_\beta(b_\beta(u))}.
$$
场积分改用 $u=P_\beta(h)$，得精确等式
$$
       \boxed{\qquad B_t(d;J)
          =\frac16\int_t^{2t}\big[b_a(u)^2-b_c(u)^2\big]\,du .
                 \qquad}                                          \tag{3}
$$
在 $a\in\mathcal D_N$，由[场幂次下界](../disorder/average.md)有 $b_a(u)\le C u^{11/16}$，故右侧至多 $C t^{19/8}$。若 $m_*(a)>0$ 则 $b_a(u)\le u/m_*(a)$，而 $m_*(c)=0$ 给 $b_c(u)\ge c_0 u^{1/(1+\alpha)}$，得 (2)。当 $S(c)<\infty$，$b_c(u)^2\sim 2u/S(c)$，即得末项。

在 $m_*(\beta)=0$ 的场带上，
$$
        \tfrac12 M_\beta(h)^2\le Y_{\beta,t}(h)\le C M_\beta(h)^2 .
$$
下界用[正场尺度外的长键](../response/criterion.md#长键的符号)。上界也逐条成立。正场点积减去 $M^2$ 至多为 $N$ 倍横向单轴二点 $K(x)$，由[纵向协方差支配](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。按[轴向平均 (7)](../disorder/slice.md#各窗口的总和)有 $K(x)\le C(M/h)/R^3$，因行和为 $M/h$。该文在三、四分量上使用，所引这一步只要最大坐标作转移方向，用镜面 Cauchy 先压到轴上，再用[轴值与盒平均](../../../ising-to-o-n/work/periodic-threshold/chord.md)的论证。正场横轴均值仍为零，对全部 $N\ge2$ 均成立。利用 $R^{-3}\le t/L^3\le h M/L^3$ 即得上界。最后
$$
          \int_{t\le P_\beta(h)\le2t} h M_\beta(h)^2\,dh
               =\int_t^{2t} b_\beta(u) M_\beta(b_\beta(u))\,du
               \asymp t^2 ,
$$
因为 $u\le b_\beta(u) M_\beta(b_\beta(u))\le2u$。结合 (3) 即得 (1)。

## 正则化的一次倒数

令
$$
        A_t(\beta)=\frac1{3t^2}\int_t^{2t} b_\beta(u)^2\,du .
$$
则 $A_t$ 随 $t\downarrow0$ 不增，且
$$
 \boxed{\begin{aligned}
          0\le A_t-S^{-1}&\le C t^{3/8},\\
               A_t'(\beta)&=-\frac{2}{t^2}
                        \int_{t\le P_\beta(h)\le2t}h d(\beta,h)\,dh .
 \end{aligned}}                                                    \tag{4}
$$
事实上 $P_\beta(h)/h^2$ 不增，故 $b_\beta(u)^2/(2u)$ 随 $u$ 不减，而 $A_t$ 是后者在相应带上的正权平均。下面给出误差的统一性。

写 $f=1/S$，无穷时取零，$x=b_\beta(u)^2/(2u)$。由[有限场行和微分式](../disorder/duration.md#从磁化率下降到平均步数)并在场上积分，
$$
           f\le x\le\big(f^{11/5}+C(ux)^{3/5}\big)^{5/11}.
$$
确实 $P_\beta(h)\ge h^2 S_h/2$，$S_h=M_\beta(h)/h$，且 $S_h^{-11/5}\le f^{11/5}+C h^{6/5}$。单独看 $x\ge2 f$ 时先得 $x\le C u^{3/8}$。若 $x<2f$，则 $x-f\le C u^{3/5} f^{-3/5}$。故
$$
             0\le x-f\le C\min(u^{3/8},u^{3/5} f^{-3/5}),           \tag{5}
$$
其中 $f=0$ 只用第一项。对第二种情形的第一项也可直接将 $x-f\le f$ 与显示的上界取小。乘 $2u$ 后积分得 (4)，导数由 (3)。

## 等增压线的导数平方

令 $\mu=p''$ 是零场温度曲率测度。固定 $u$，记 $b=b_\beta(u)$、$M=M_\beta(b)$。在温度方向有分布不等式
$$
           b''\le \frac{\mu}{M}\le\frac{b}{u}\,\mu,\qquad
      (\log b)''+|(\log b)'|^2\le \frac{\mu}{u}.                     \tag{6}
$$
确实用压强在 $(\beta,b)$ 的支撑面，分别在两个邻近温度、同一增压的场处读取，相加即得
$$
        M\,[b_{\beta+r}(u)+b_{\beta-r}(u)-2b_\beta(u)]
                  \le Q(\beta,r),                                 \tag{7}
$$
其中 $Q$ 见[一次跨越](fold.md#一次跨越)。除以 $M r^2$，对非负紧支光滑函数积分，再用 $Q/r^2$ 是 $\mu$ 与三角平均核的卷积，得到 (6) 第一式。$b$ 严格正且 $C^1$，第一式使其二阶导数在紧区间内为测度，分部可得第二式。

因此对 $J$ 的任意固定小扩张 $J'$ 有
$$
       \int_J\big(|\partial_\beta\log b_\beta(t)|^2+
                        |\partial_\beta\log A_t(\beta)|^2\big)\,d\beta
             \le C_{J,J'}+C\,\mu(J')/t .                           \tag{8}
$$
在 (6) 中用 $\varphi^2$ 测试，$\varphi$ 支于 $J'$，在 $J$ 上等于一，分部后用 $2|\varphi\varphi'(\log b)'|\le\varphi^2 |(\log b)'|^2/2+2|\varphi'|^2$。第二项用 $b_\beta(2t)\le2 b_\beta(t)$，将对数导数的平方放大到固定倍的带内均值，再用第一项。

(3) 在有正有负时仍精确读取两端之差。(8) 没有给出该差的方向，也还未把短键的带内积分从下方与长键比较。
