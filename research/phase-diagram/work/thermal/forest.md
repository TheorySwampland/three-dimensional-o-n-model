# 有向树与每个终点的固定记录正响应

采用[余圈表示](laguerre.md)，包括任意正场、$N\ge3$，各点 $r_i$ 是三根内轴的投影长度，$\tau_i=r_i t_i$。下面把有向树数展开后得到**每个真实终点**的单调条件期望。在三维齐次情形，所有记录上的显式正导数加权后还有一个与磁化同阶的下界。研究推导，待复核。

## 分出树记录

在记录 $\omega=(z,C,S,t)$ 下，按出边权 $a^*_{ij}$、场出边权 $b_i^*$，在 $S$ 上取一个指向场点 $g$ 的随机有向树。树的概率正比于各边权的乘积。在普通边 $i\to j$ 上再按 $\Delta_{ij}$ 和 $l_e^*$ 两项的比例给出处。记带这些标记的树为 $\mathcal T$。以下固定的记录为
$$
                 \mathcal F=(z,C,S,\mathcal T)
$$
即增加了树，但**不保留 $t$**。对 $i\in S$ 记 $r(i)$ 为从 $i$ 沿树到 $g$ 前的最后一个普通点。$i\notin S$ 时一切包含 $\tau_i$ 的项按零解释。

设 $\widehat m_i=\mathbb E[\tau_i\mid\mathcal F]$，$\mathcal D_e$ 表示在剩余条件积分内单独对 $\log(\beta J_e)$ 微分，场固定。对每个正边强的普通边 $e$，
$$
   \boxed{\begin{aligned}
       M_i&=\mathbb E\widehat m_i,\qquad
       h_j K_{ij}=\mathbb E[\widehat m_i\mathbf1_{r(i)=j}],\\
       \mathcal D_e\widehat m_i&\ge0,\qquad
       \mathcal D_e(\widehat m_i\mathbf1_{r(i)=j})\ge0.
   \end{aligned}}                                                     \tag{1}
$$
此处没有对根的概率单独求导，根位置由树确定。取周期立方格与齐次场 $0<h\le1$，$\beta$ 在给定正紧区间，则有只依赖该区间及 $N$ 的常数 $c>0$，对每个直接接触 $i$ 的普通边 $e$，
$$
     \boxed{\qquad
             \mathbb E\mathcal D_e\widehat m_i\ge c M_i .
           \qquad}                                                    \tag{2}
$$

## 树的根与相互作用

给定 $\omega$，根位置的概率是 $b_j^* G^*_{ij}$。确实对应的树数为 $b_j^*\operatorname{adj}(L^*)_{ij}$。先单列从 $i$ 到 $j$ 的简单路径，乘其有向边权，再乘删去整条路径后余下的主子式，最后乘 $b_j^*$。这是一次余子式的逐路径展开，也正是把其它点的森林导向路径或 $g$ 的计数。$i=j$ 时用零长度路径。代入[实际核 (2)](laguerre.md#结论)就得到 (1) 第一行。

按树边和标记展开[式 (4)](laguerre.md#给定记录之后的测度)中的行列式。给定 $\mathcal F$ 后，$S$ 上的 $t$ 密度正比于
$$
     \prod_{i\in S} t_i^{\sum_j\Delta_{ij}-1}
           (1-t_i)^{s_i+1}e^{b_i^*}
     \prod_{i\to g\in\mathcal T} b_i^*
     \prod_{e}\Psi_e(\lambda_e),
       \qquad
     \Psi_e(x)=
           \begin{cases}
             x F_e'(x),& e\text{ 被树用且读 }l_e^*,\\
             F_e(x),&\text{其余}.
           \end{cases}                                              \tag{3}
$$
选定 $\Delta$ 的边权是常数。支撑在参数增大时不变。每条 $\Psi_e(x)$ 都是 $e^x$ 乘非负系数多项式，因为 $F_e$ 有[显式表达 (1)](laguerre.md#点时间与余圈)。在给定 $\mathcal F$ 和 $\beta$ 的条件积分中不存在零端不可积的问题，每个普通点的出树边至少给一个 $t_i$ 因子或要求 $\sum_j\Delta_{ij}\ge1$。

设 $L_e(x)=x\Psi'_e(x)/\Psi_e(x)$。非负级数的次数方差非负，故 $L_e(x)-x$ 非降。于是 (3) 对数超模，$t$ 满足 FKG，且
$$
       \mathcal D_e\widehat m_i
             =\operatorname{Cov}_{\mathcal F}
                    (\tau_i,L_e(\lambda_e))
             \ge \operatorname{Cov}_{\mathcal F}(\tau_i,\lambda_e)\ge0.
                                                                      \tag{4}
$$
这证明 (1)。同样可以在固定记录后增加任一场强，因为 (3) 中真正影响 $t$ 的场因子只有 $e^{b_i^*}$，树中指向 $g$ 的 $b_i^*$ 还给出不读场强的 $t_i$。这一步不改变 (1) 中的左侧定义 $h_jK_{ij}$。

## 接触边的下界

令 $e=ij$，对不在 $S$ 中的端点用零。给定 $\mathcal F$ 后再给出 $t_{-i}$，(4) 中最后的协方差至少为
$$
           2\beta\,r_i^2 r_j\,
                     \mathbb E[t_j\operatorname{Var}(t_i\mid
                                \mathcal F,t_{-i})\mid\mathcal F].
$$
因为两项条件均值随其余坐标不减。把条件方差再压低到给出全部原始重数之后。这里可以联合取树、原始重数和 $t$。具体地，在求和前就把 $\det L$ 展开成有向树，每条树边同样在有向剩余量和对称重数之间选出处。随后分别对各边求重数一阶矩，即得上述同一联合律。给定原始重数与这棵树，点时间仍独立且为原来的 Beta 分布。故
$$
      \mathbb E\mathcal D_e\widehat m_i
      \ \ge\ 2\beta\,\mathbb E\left[
          r_i^2 r_j\frac{d_j}{n_j+2}
                   \frac{d_i(s_i+2)}{(n_i+2)^2(n_i+3)}
                        \right].                                     \tag{5}
$$

由[开迹箭数](route.md#真场角与端点)，
$$
       \mathbb E[a_{ij}+a_{ji}]
            =2\beta\,\mathbb E[T_i r_j+T_j r_i]\ge c_1 M_i.
$$
为说明最后一步，先把 $r_j$ 换成 $|T_j|$。这给下界，因为给定 $T$ 轴的绝对值及其余坐标后 $T_i$ 条件均值非负。再固定除 $j$ 以外的绝对值和各点除 $T$ 轴外的方向，设 $x=|T_j|$。按全部 $T$ 符号求和，未归一的 $T_i$ 插入对于 $x$ 是非负系数的幂级数，逐个展开非负耦合与非负场即可。另有不含符号的点积因子，对所有 $x$ 上下界之比至多 $e^{12\beta}$。故在此插入下 $x$ 的平均至少为球面先验的平均乘 $e^{-12\beta}$，积分得到所需下界。

$a_{ij}+a_{ji}>0$ 时两端都在 $S$。由[开迹上的度数指数矩](palm.md#带度数权的单、双轨迹)，可先取固定 $D$ 使 $n_i+n_j>D$ 的部分在上面的箭数期望中不超过 $c_1M_i/2$。所以 $d_i,d_j>0$ 且 $n_i+n_j\le D$ 的概率至少为 $c_2 M_i$。在该事件上 (5) 中的两个分数之积一致离零，给定图后 $r_i^2r_j$ 的条件期望也一致离零，仍用该文的单点半径界。得到 (2)。

## 标量逆温度真的改变时

在同一齐次有限图上固定 $h>0$。令 $S_{\mathcal F}$ 为记录边缘密度关于 $\log\beta$ 的对数导数，可用 (3) 的未归一版本连同该式省略的常数取条件期望。等价地它是原始分数
$$
        \sum_e k_e+\beta\sum_{e=ij}(z_i\cdot z_j-r_i r_j)
$$
给定 $\mathcal F$ 的条件期望再中心化。于是
$$
          \partial_{\log\beta}M_i
             =\mathbb E\sum_e\mathcal D_e\widehat m_i+
                       \operatorname{Cov}(\widehat m_i,S_{\mathcal F}).
$$
条件的首项非负且至少为 $c M_i$，其余分数仍会同时改变活动点集、树和闭圈。本文未给出最后一项的下界。
