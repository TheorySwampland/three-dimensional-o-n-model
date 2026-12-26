# 对数损失与大读数的位置

**条件推导，待复核。** 多时刻只要各源的后验十三阶矩开根后，除去固定对数幂有小指数矩，就能使用[联合抽源](collective.md)。此时要排除的成团相关门槛也可趋零。下面将仍需的两种概率条件分别列出。没有假设各时刻的真场独立。

## 所需的联合矩

采用[有号传播 (2)](propagate.md#跨段所需的两个矩)中任一组相隔时刻，每层取非空胞集 $U_j$。写 $P=12$，以下无下标量均逐层计算，$\mu$ 为该层后验。对任意确定的胞集 $D_j$，只用一个可事后选择的单位方向 $e_{ji}$，要求对每个固定 $L>0$ 有
$$
 E\prod_j\left[\mu_j\exp\left(
                L\sum_{i\in D_j}|e_{ji}\cdot T_{ji}|^2\right)\right]
                           \le C_L^m e^{C_L\sum_j |D_j|}.           \tag{1}
$$
这项在实际白表上的证明见[方向的联合矩](direction.md)。

沿用[多源的正超额](collective.md#多个源的共同上盖) $Z_S$，令
$$
        z_S=(\mu Z_S^{P+1})^{1/(P+1)},\qquad
        \ell(x)=\log(e+x),\quad h(x)=\log(e+\ell(x)).
$$
第一项额外条件是存在固定 $a_0>0$ 和 $A,B\ge1$，对各层任意预选非空源集 $S_j$，有
$$
       E\exp\left(a_0\sum_j
                     z_{S_j}/\ell(z_{S_j})^A\right)
          \le C^m\exp\left(C\sum_j |S_j|\ell(|S_j|)^B\right).       \tag{2}
$$
令 $\alpha_{ij}$ 如[截断方向](collective.md#设定)，取 $D=2A+6$。给定 $c>0$，定义 $N_U$ 为下列条件下最大的 $n\ge1$，没有则取零。

* 有 $i\in U$ 及 $U$ 中 $n$ 个不同的 $j$ 满足
$$
                 \sup_{K\ge1}\alpha_{ij}(K)\ge c\ell(n)^{-D} .
$$
* 这些点与根同在一个至多有 $c^{-1}n\ell(n)^{2D}$ 个点的连通集内。

则任给 $a>0$ 可取小 $c>0$，使有号主压缩满足
$$
 \begin{aligned}
  \|C_U\|&\le R_U+C_a N_U\,h(N_U),\\
  E e^{a\sum_j R_{U_j}}&\le C_a^m\prod_j |U_j|,\\
  E\prod_j(1+\|M^{[P]}|_{U_j}\|)^q
      &\le C_q^m\prod_j |U_j| \qquad(q<\infty).                    \tag{3}
 \end{aligned}
$$
第二项额外条件因而可以取 $\sum_j N_{U_j}h(N_{U_j})$ 的充分高固定阶指数矩至多 $C^m\prod_j |U_j|$。

## 逐层选定的预算

同层对任意根 $i\in U$、整数 $r\ge1$ 以及 $U$ 与其 $r$ 球的交内的非空 $S$，取
$$
      X=1+\sup\bigg[\frac{z_S}{\ell(z_S)^A}
                    -C_0|S|\{\ell(|S|)^B+\ell(r)\}\bigg]_+ .
$$
按每层的根、半径及源集求和，(2) 给 $E e^{a_0\sum_j X_j}\le C_*^m\prod_j |U_j|$，取 $C_0$ 充分大即可。此处只需对确定集合使用 (2)。由 $x/\ell(x)^A\le y$ 推 $x\le C_A(1+y)\ell(y)^A$。所以若 $r\le C X^3$ 且 $|S|\le 2\sqrt X$，则
$$
      (E_S M^{13})^{1/13}\le C X\ell(X)^A ,                      \tag{4}
$$
由[多源分歧数 (4)](collective.md#多个源的共同上盖)。单源也有此界。

## 只点出读数大的位置

固定 $D_1>A+2$，对整数 $l\ge1$ 取
$$
                 \eta_l=(1+l)^{-D_1},\qquad
                 K_l^2=K_*^2+C_1\log(2+l).
$$
照[去掉大数值](collective.md#去掉单个方向的大数值)取有号算子最大方向 $F_i$。写 $W_{i,l}$ 为根 $i$ 上的
$$
       \max_{T\text{ 连通},\ i\in T}
       \left[\sum_{v\in T} |F_v|^2
                    \mathbf1_{\{|F_v|>K_l\}}-\eta_l |T|\right]_+ .
$$
取 $L$ 任意大而固定，先定 $C_1,K_*$ 足够大。则
$$
         W_U=\max_{i\in U}\sup_{l\ge1}\mu W_{i,l},
          \qquad E e^{L\sum_j W_{U_j}}\le C_L^m\prod_j|U_j|.       \tag{5}
$$
这是在 $L$ 不随 $l$ 增长时的估计。

事实上若正部非零，保留 $T$ 中超过 $K_l$ 的点集 $J$，$k=|J|\ge1$。从根出发沿 $T$ 中一棵生成树作往返遍历，按首次到达次序列出 $J$。从根至首位置和相继位置的距离之和不超过 $2|T|$。取指数时只记录这份有序表，费
$$
         \exp\left(2L\sum_{v\in J}|F_v|^2-L K_l^2k
                        -\tfrac12 L\eta_l\sum_{p=1}^k
                              d_0(v_{p-1},v_p)\right),\qquad v_0=i .
$$
先用后验 Jensen 将指数放入每层 $\mu$，各层展开此上盖与常数一，再按 (1) 估计。每次给定上一位置，按球体积界求和，
$$
       \sup_v\sum_w e^{-L\eta_l d_0(v,w)/2}
                                      \le C_L'\eta_l^{-3}.
$$
最后可放开确定计数中的互异限制，选择 $C_1,K_*$ 使每个位置的费用
$C_L'\eta_l^{-3}\exp(C_{2L}-LK_l^2)$ 至多 $(2+l)^{-2}$。再和 $k,l$ 及根就得到 (5)。对有权矩阵用每根另选的方向、固定扣除 $B_0|T|$，同样按 (1) 与普通连通集计数得各层 $\max_i\log\mu\exp W_i$ 的小指数联合界。由 (4)、[有权矩阵的估计](collective.md#去掉单个方向的大数值)，$\|M^{[P]}|_U\|$ 至多为这些量和 $X$ 的固定多项式。这给出 (3) 末式。

## 截断和分组

取 $l=\lceil\ell(X)\rceil$，$K=K_l$。按[端点分层 (4)](../isolation/visit.md#每个端点的读数分层)，
$$
             \|C_U\|\le 2 K^2\|G\|+
                             C(\eta_l X\ell(X)^A+W_U).
$$
这里 $G$ 仍是 $f_i=\phi_K(F_i)/K$ 的有号协方差。$K^2\le C h(X)$。按单根的 (4)，带权的 $|G|$ 的范数至多 $C(X\ell(X)^A)^{P+1}$。在半径 $X^3$ 做相同的分片，远片的总范数有固定上界，乘 $K^2$ 后仍为 $o(X)$。所余球中至多 $C(1+X)^9$ 个胞。

[随机抽取 (8)](collective.md#随机抽取一批源)用 $k=\lceil\sqrt X\rceil$、$r\le C X^3$，在最大系数模至多 $m^{-1/2}$ 的 $m$ 点上给出方差上界
$$
        C\left(X^{3/4}\ell(X)^A+X^2\ell(X)^{2A}/m\right).
$$
取 $m_0=\lceil X\ell(X)^{2A+2}\rceil$。按相同的排序分组和 Cauchy，最初 $m_0$ 枚以外的方差乘 $K^2$ 以后是 $o(X)$。为付最初一组，令 $T_0$ 是该组中的任意一行，用 $i$ 表行根。置
$$
           u=\ell(X)^{-(2A+4)},\qquad
           J=\{j\in T_0:|G_{ij}|\ge u\}.
$$
低于 $u$ 的行和乘 $K^2$ 后至多 $K^2 m_0 u=o(X)$。

## 保留行和

记 $s=\sum_{j\in J}|G_{ij}|$。若 $s<X/\ell(X)$，则 $K^2s=o(X)$。否则，由[单源抽取](collective.md#只留下少数大坐标)，每个 $j\in J$ 被访问的概率至少 $|G_{ij}|/2$。在 $M\le C X\ell(X)^A/u$ 上仍至少 $|G_{ij}|/4$，这是由 (4) 的一阶界及 $|G_{ij}|\ge u$ 得到的。将概率按 $j$ 相加，此范围内的访问点数期望至少 $s/4$。取一次样本得到 $n\ge s/4$ 个这样的点，因此
$$
        K^2 s\le 4K^2 n,\qquad
        \ell(n)\asymp\ell(X),\qquad
        M\le C n\ell(n)^{3A+5}.
$$
因为 $3A+5<2D$，取小 $c$ 就有 $n\le N_U$。行和乘 $K^2$ 因而至多 $C N_U h(N_U)$。这里保留了各个实际的 $|G_{ij}|$，若先把所有相关都降到门槛 $u$，将多付 $1/u$。按绝对行和估计首组，再把各项 $o(X)$ 用任意小的正系数乘 $X$ 加常数上盖，最后按 (5) 和 $X$ 的指数作 Cauchy 即得 (3)。

## 多源只需检查到对数幂

(2) 的右端可以显著放宽。给定任意固定 $B_1>2A+2$，允许将其中的 $|S_j|\ell(|S_j|)^B$ 换成
$$
                    \exp\big(C_3 |S_j|^{1/B_1}\big).
$$
于是按[同档事件](../clock/level.md#从同一档回到全部时刻)取矩时，只须在大小 $n$ 的档上检查 $|S|\le \ell(n)^{B_1}$。其余非空档的最大 $n$ 至多为 $\exp(|S|^{1/B_1})$，这一段的十三次幂和由其最大档的十三次幂乘常数上盖。任何固定正幂 $n^\delta$ 也足够，此时 (2) 右端允许改用 $C_\delta(1+|S|^{1/\delta})$，可先把 $\delta$ 减至 $1/2$。

具体地，在预算 $X$ 的上确界内扣去
$$
                 C_0\left(\exp(C_3 |S|^{1/B_1})+|S|\ell(r)\right)
$$
并令
$$
            k=1\vee\left\lfloor\left(
                     \frac{\log(2+X)}{2(1+C_3)}\right)^{B_1}
                                \right\rfloor .
$$
仍有同一指数预算，(4) 对 $|S|\le k$ 成立，因为 $r\le C X^3$ 时两项扣除都至多为 $C'X$。对[随机抽源 (8)](collective.md#随机抽取一批源)保留这份 $k$，得到
$$
        \lambda\le C\left(
            X\ell(X)^A/\sqrt k + X^2\ell(X)^{2A}/m\right).
$$
排序后第一项只付一次 $C\ell(X)$ 的组数，再乘截断的 $K^2\le C h(X)$ 仍为 $o(X)$，因 $B_1/2>A+1$。第二项与原计算相同。故 (3) 及其成团门槛均不变。这里未把每档后验概率门槛 $n^{-16}$ 放宽成对数负幂。
