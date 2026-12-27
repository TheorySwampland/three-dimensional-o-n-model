# 一般热核图的大次数首项及相邻增量

研究推导，待复核。固定 $d\ge3$ 和任意一张有限连通球面热核图，记号见[整数流和](current.md)。所有边时间正且有限，常数可依赖这些时间。把每条边的时间当作电阻，令 $I$ 为从 $x$ 到 $y$ 的单位电流。参考方向任取，记
$$
     E_*=\{e:I_e\ne0\},\quad V_*=\text{这些边的端点集},\qquad
     M=|E_*|-|V_*|+1,\quad
     R=\sum t_e I_e^2,\quad L=\sum t_e|I_e|.
$$
非零电流沿电位严格单向，所以它是若干简单路单位流的凸组合，非零支撑连通，$M$ 为此支撑的回路数。$R$ 为有效电阻，$L$ 为按此流分路后的平均路长。

## 结论

有仅依赖图的常数 $C>0$ 和整数圈格商空间上的正连续函数 $\Theta$，使
$$
  \boxed{\quad
       h_n=C n^{aM} e^{-n^2 R-2a n L}
                        [\Theta(n(I-P))+O(1/n)],\qquad
                a=(d-2)/2, \quad n\longrightarrow\infty .
                \quad}                                             \tag{1}
$$
$P$ 为任一条从 $x$ 到 $y$ 的单位路流。特别
$$
                 \lim_{n\to\infty}\frac{-\log h_n}{\lambda_n}=R.
$$
若 $L=R$，则电流支撑是一条路，$h_n=e^{-\lambda_n R}$。若 $L>R$，有 $\delta>0$ 使一切充分大 $n$ 都满足
$$
   \boxed{\quad
     \log(h_{n+1}/h_n)-
        \frac{\lambda_{n+1}-\lambda_n}{\lambda_n}\log h_n
                         \ \ge\ (d-3)(L-R)+\delta .\quad}           \tag{2}
$$
所以 $h_n^{1/\lambda_n}$ 最终严格递增。这里不要求全部相邻斜率依次数单调，后者即使在两路并联也可失败。三分量时需要用到下文的严格余量。

$L=R$ 意味着每条非零电流都恰为一单位，故只用一条简单路。路外的边都等势，不能在路上接触两个不同顶点。积掉其余自旋只得常数，故为精确指数。

## 圈格上的函数

置 $\mathcal C=\ker\partial$，$\Lambda=\mathcal C\cap\mathbb Z^E$。由一棵生成树的基本圈，$\mathcal C/\Lambda$ 紧。用 $|p|_t^2=\sum_e t_ep_e^2$，对 $p\in\mathcal C$ 写
$$
 \begin{aligned}
     J(p)&=\sum_{e\in E_*}t_e\operatorname{sgn}(I_e)p_e+
                          \sum_{e\notin E_*}t_e|p_e|,\\
     \mathcal E(n I+p)&= n^2R+2a n L+|p|_t^2+2a J(p).
 \end{aligned}                                                       \tag{3}
$$
第二行用于非零电流边未反向时，在其它情况下右端为下界。二次交项为零，由 $I$ 是电位梯度除以边电阻，$p$ 无散度。

只需在 $\mathcal C/\Lambda$ 的闭子群 $H$ 上指定 $\Theta$，$H$ 是各个 $n(I-P)$ 的闭包。为了让非零支撑外的流有整数值，也可直接取所有在 $E_*^c$ 上坐标为整数的类为 $H$，以下取这后一约定。
对 $\theta\in H$ 及 $p\in\Lambda-\theta$，只在 $E_*^c$ 上取 $m_e=|p_e|$，在 $v\notin V_*$ 取 $m_v=\tfrac12\sum_{e\ni v}m_e$。定义
$$
 \begin{aligned}
   A(p)&=\frac{\prod_{e\notin E_*} B_{m_e}}
                    {\prod_{v\notin V_*} B_{m_v}}\int
         \prod_{e=ij\notin E_*} L_{m_e,t_e}(w_i,w_j)
                        \prod_{v\notin V_*}d\nu_{m_v}(w_v),
                  \qquad w_v=0\quad(v\in V_*),\\
   \Theta(\theta)&=\sum_{p\in\Lambda-\theta}
                   A(p)\exp[-|p|_t^2-2aJ(p)] .
 \end{aligned}
$$
$A$ 严格正，至多多项式增长，且只读 $E_*^c$ 的坐标。高斯尾给绝对一致收敛和连续性，故 $\Theta$ 有正下界和有限上界。在 (1) 中可只用这份闭子群上的函数，若需整商空间上的正连续函数，可在圈基坐标中把 $H$ 邻域连续投到 $H$ 再与常数拼接。具体取电流支撑上一棵树后扩充为全图生成树，非树边基本圈的系数就是该非树边坐标。$H$ 恰是所有支撑外非树边坐标为零模一的子环面，因为余下基本圈均在支撑内。故甚至可直接略去这些坐标。

## 固定偏移的权

对 $v\in V_*$ 令 $a_v=(|b_v|+\sum_{e\ni v}|I_e|)/2>0$。在 (1) 中取
$$
             C=\frac{\Gamma(a+1)^{-M}}Z
                 \left(\frac{\prod_{e\in E_*}|I_e|}
                            {\prod_{v\in V_*}a_v}\right)^a .
$$
写 $f=n I+p$，此时 $p\in\Lambda-n(I-P)$。在 $|p|\le c n$、$c>0$ 充分小时，$E_*$ 上 $m_e=n|I_e|+O(|p|)$，$V_*$ 上 $m_v=n a_v+O(|p|)$，都至少为 $n$ 的正常数倍。由 $B_k=(k^a/\Gamma(a+1))(1+O(1/k))$，这些位置连同 $B_n$ 及配分分母给 $C n^{aM}(1+O((1+|p|)/n))$。由[余核界 (3)](current.md#读单边的平面角次数)，各条非零电流边的 $L$ 可用一替代，误差指数小。在 $V_*$ 上独立的 $w$ 均值为零，二阶矩 $a/(a+1+m_v)$，落在 $|w|>1/2$ 的概率指数小。余下核乘积在这些变量近零处二阶导数有统一上界，故可用零替代，误差 $O(1/n)$。所余的流因子正是 $A(p)$。把这些误差乘以 (3) 剩下的高斯尾，求和给 (1) 所述余量。$|p|>c n$ 时只用 (3) 的下界和所有前因子的多项式上界，贡献指数小。

## 在同一份圈格里多送一枚荷

把 $I$ 写成有限条顺电位简单路的凸组合，从中取随机路 $\gamma$，其平均流为 $I$。于是
$$
         E|\gamma-I|_t^2=L-R .
$$
由 $\gamma-P\in\Lambda$，对每个 $\theta\in H$，平移 $p\mapsto p+\gamma-I$ 给 $\Lambda-\theta$ 至 $\Lambda-(\theta+I-P)$ 的双射。$A$ 不变，$J$ 的变化是线性的。以 $\Theta(\theta)$ 的和归一取 $p$，独立取 $\gamma$，得到
$$
 \frac{\Theta(\theta+I-P)}{\Theta(\theta)}
     = E\exp[-2(p,\gamma-I)_t-|\gamma-I|_t^2-2a J(\gamma-I)]
                       \ \ge\ e^{-(L-R)} .                         \tag{4}
$$
$L>R$ 时不等式对每个 $\theta$ 都严格。事实上有正概率 $\gamma-I\ne0$，这时它在 $\mathcal C$ 中，故对某条整圈的加权内积非零，改变 $p$ 可使指数取不同值。归一化给每个 $p$ 的质量严格正。由紧性，右边可统一再乘 $e^{2\delta}$，$\delta>0$。

由 (1)、(4)，
$$
 \begin{aligned}
   \log(h_{n+1}/h_n)&\ge -2nR-(2a+1)L+2\delta+O(1/n),\\
   \frac{\lambda_{n+1}-\lambda_n}{\lambda_n}\log h_n
              &=-2nR+(2a-1)R-4a L+O(\log n/n).
 \end{aligned}
$$
相减得 (2)。因此对本图的[内部替换判据](replace.md#判据)，无论匹配时间如何，失败只能来自有界次数的局部极大。具体地，一旦在大 $n$ 有 $R_n(t)\ge R_{n+1}(t)$，就有
$$
      t\le\frac{\log(h_n/h_{n+1})}{\lambda_{n+1}-\lambda_n}
             =R+O(1/n),\qquad
      R_n(t)\le\exp[-\delta\lambda_n/(\lambda_{n+1}-\lambda_n)] .
$$
若此前有上升再下降，取发生转折处 $n$，则 $t$ 也至少为 $R+O(1/n)$，所以 $k_t(1)$ 有固定上界。故 (3) 的电阻主项只在与 (4) 一起使用时才足以消去大次数的转折。
