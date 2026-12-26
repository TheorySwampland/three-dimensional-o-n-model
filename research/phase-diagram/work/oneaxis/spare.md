# 以一根有利实轴作共同参考

**研究推导，待复核。** 三维最近邻零场单位球面，奇数 $N=2m+1\ge5$，$\beta>0$，$m_*(\beta)=0$。沿用[共同参考表](../centerstep/center.md#共同参考表)的零场律 $\mu$ 和 $g_n(t)$ 及 $g(t)=\lim g_n(t)$，$n$ 表示体积。取 $m$ 张正交平面，以 $Z_i$ 表示剩下的最后一个实坐标。以 $b_v(|Z|)$ 表示[单色 Ising 块](color.md#一维与二维块)上的定向圈增压。

## 末轴的精确倾斜

在同一 Ising 配对图上，令
$$
         c_t(x)=\log\mathbb E_x^{(1)}
                        \prod_\ell[2\cosh(tw_\ell)-1],\qquad
        d\lambda_*^t=e^{c_t(|Z|)-n g_n(t)}d\mu .
$$
$\mu$ 可取零场全自旋律或相应记录边缘。$\lambda_*^t$ 是概率律。更强地，末轴和任意另一根坐标轴 $j$ 配成平面 $P$。给定平面外全部自旋坐标和该平面逐点平方半径 $w$，则有
$$
          \boxed{\qquad
             \mu(e^{c_t(|Z|)}\mid P\text{ 外坐标},w)
                    =e^{a_t(w)} .
           \qquad}                                                  \tag{1}
$$
这里 $a_t(w)$ 是给定 $w$ 的普通圆周角增压。事实上在这张圆周图按[一维分色](color.md#一维与二维块)逐圈独立选择两个方向之一，指的是两根实坐标轴。在 $Z$ 色上乘 $2\cosh(tw_\ell)-1$，另一色不变，平均恰好给每圈 $\cosh(tw_\ell)$。所以 $\lambda_*^t$ 在所给定资料上的边缘与在 $P$ 上作实际化学势偏移 $t$ 后的边缘**逐个有限图相等**。

另有
$$
          0\le c_t(x)-b_t(x)\le C_\beta n/T,\qquad
          D(\lambda_*^t\Vert\mu)\le n g_n(2t)\le C n t^2             \tag{2}
$$
对时间周期 $T$ 及 $0<t\le1/2$ 成立。第一式由[绕圈数的估计](color.md#逐色定向)原样得到，每个非零绕圈多乘至多二，总副本数指数矩的同一证明适用于一个颜色。第二式用 $(2\cosh z-1)^2\le2\cosh(2z)-1$ 和条件 Jensen，得 $\mu e^{2c_t}\le\mu e^{c_{2t}}$，再对 $\lambda_*^t$ 下 $e^{c_t}$ 用 Jensen。最后的上界用圆周偏移核取绝对值。

## 未配对的正项

记
$$
    L_*(t,v)=\liminf_{W\to\infty}\liminf_{T\to\infty}
                     \frac1n\mathbb E_{\lambda_*^t} b_v(|Z|),
                \qquad n=T W^2 .
$$
两次均取偶周期。固定 $p>1$，任意 $\epsilon>0$，$u=2^k t$，其中 $k\ge0$ 取整数，$2pu\le1$。有
$$
  \boxed{\qquad
     m\,4^k g(t)+ L_*(t,u)
            \le \frac1p g(pu)
                       +m\epsilon\, g(2pu)+C_{\epsilon,p}t^{0.401}.
        \qquad}                                                    \tag{3}
$$

取 $Y\sim\lambda_*^t$。对每个平面 $j$，任选一根不在 $j$ 中且与末轴正交的坐标轴，将其与末轴配成辅助平面 $P_j$。由 (1)，$Y_j$ 有在 $P_j$ 上偏移 $t$ 时第 $j$ 张表的边缘。故可以只按 $Y_j$ 粘合[角增压转移](../centerstep/transfer.md#结论)中对 $j,P_j$ 的整份耦合。对各个 $j$ 分别进行，得到各自的有利表 $X_j$、例外集合 $B_j$ 及在 $B_j$ 上改大后的 $\widetilde Y_j$。各个辅助计划不用彼此相同的末轴，只须共享它们各自待转移的那一张表。已有
$$
 \begin{aligned}
    n\,4^k g_n(t)&\le\mathbb E a_u(X_j)
       \le\mathbb E a_u(\widetilde Y_j)
               +\epsilon n g_n(2pu)+C_{\epsilon,p} n t^{0.401},\\
       B&=\bigcup_j B_j,\qquad
           \mathbb E|B|+H(B)\le C n t^{0.4034}.
 \end{aligned}
$$

将 $Y$ 在 $B$ 上按单点球面先验独立重采，条件是每张平面以及末轴的平方半径均至少 $1/(2m+2)$。这个事件具有固定正先验概率。记所得表为 $W'$，其末轴为 $Z'$，联合律为 $\chi$。注意不能在这一步固定 $Z$，因为各辅助计划只共享 $Y_j$。由 (2) 及[共同参考表的重采熵证明](../centerstep/center.md#共同参考表)，
$$
  D(\chi\Vert\mu)\le C n t^{0.4034},\qquad
     W'_{ij}\ge \widetilde Y_{ij}/(2m+2),\qquad
     (Z'_i)^2\ge Z_i^2/(2m+2).
$$
在 $B^c$ 上各表与改大前后均相同。因此用[普通角配分的 Hölder 比较](../center/exchange.md#角配分的交换)有
$$
     a_u(\widetilde Y_j)\le p^{-1}a_{pu}(W'_j)+C_p|B|,\qquad
           b_u(|Z|)\le p^{-1} b_{pu}(|Z'|)+C_p|B| .
$$
第二项的证明完全在单色图上。给定底边次数及均匀配对，再给每圈公平取向，则对数配分用平方半径 $x_i=Z_i^2$ 的幂展开，幂次为点度的一半。对 $q=p/(p-1)$，系数按 Hölder 分到 $((Z'_i)^2,pu)$ 和 $(x_i^q((Z'_i)^2)^{1-q},0)$ 两份表。零处可取极限。后者的平方半径有固定上界，和原表只在 $B$ 上有区别。两次普通实 Ising 对数配分差都至多为 $C_p|B|$，因为变化的相互作用只触及 $B$。

对 $m$ 张表和末轴求和，用熵变分与[全色的压强比较 (1)–(2)](color.md)，得
$$
 \begin{aligned}
  \mathbb E_\chi\left[\sum_{j=1}^m a_{pu}(W'_j)+b_{pu}(|Z'|)\right]
       &\le D(\chi\Vert\mu)
               +\log\mu\exp\left(\sum_{j=1}^m a_{pu}(w_j)+b_{pu}(|Z|)\right)\\
       &\le C n t^{0.4034}+n g_n(pu)+C n/T .
 \end{aligned}
$$
送两次极限给出 (3)。

## 固定中心的充分条件

在 $N=9$ 时，下列任一条件即可推出普通自由盒固定中心结论。取 $t$ 充分小及 $t^{0.2002}\le 2pu<2t^{0.2002}$，其中 $u=2^k t$。要求条件对可任意接近一的固定 $p>1$ 成立。各式的常数 $c$ 固定不随 $p$ 变。
* $L_*(t,u)\ge c\,g(pu)$，某个 $c>0.1992$。
* $L_*(t,u)\ge c\,4^k g(t)$，某个 $c>1/0.2002-4$。

事实上置 $f(t)=2g(t)/t^2$。由 $4g(pu)\le g(2pu)$，(3) 给出
$$
       f(t)\le A f(2pu)+C_{\epsilon,p}\,t^{0.0006}.
$$
第一种条件下可取 $A=p(1-pc)/m+4p^2\epsilon$，第二种可取 $A=p/(m+c)+4p^2\epsilon$。必要时先将 $c$ 缩小到小于一。相应门槛使 $A$ 可取为严格小于 $0.2002$。故同[固定中心的几何迭代](../centerstep/center.md#迭代与固定中心)有 $f(t)=O(\log^{-\nu}(2/t))$，其中某个 $\nu>1$。两项充分条件均**尚未证明**。

若只沿一张普通平面偏移 $t$，直接把未动末轴用作测试，余下 $N-2$ 根轴在该律中可互换。用[全色配分 (2)](color.md#一维与二维块)及熵变分，所得单轴均值上极限至多为 $[g(u)+C t^2]/(N-2)$。在 $N=9$ 时此系数仅为 $1/7$。这就是在 (1) 中把微小偏移集中到一个颜色的原因。
