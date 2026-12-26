# 两组角配分的分数幂与单点易轴

研究推导，待复核。取 $N=k+l$，$k,l\in\{1,2\}$。有限简单图的度数在 $[1,D]$ 内。考虑两张铁磁键强表 $J,A$，满足
$$
             0<b_0\le J_e\le A_e\le b_1<\infty,\qquad
             \delta_i=\sum_{j\sim i}(A_{ij}-J_{ij}).
$$
令 $q_i$ 为第一块的长度平方。写 $Z_X^J,Z_Y^J$ 为两张条件角图的配分，实际半径依次为 $\sqrt{q_i},\sqrt{1-q_i}$。定义 $u,v\in[0,1]$ 的表律
$$
 d\mu_{u,v,h}\propto
 (Z_X^J)^{1-u}(Z_X^A)^u (Z_Y^J)^{1-v}(Z_Y^A)^v
 \prod_i e^{h_i q_i}q_i^{k/2-1}(1-q_i)^{l/2-1}\,dq_i .
$$
省略 $h$ 即零。$(u,v)=(0,0),(1,1)$ 分别是两张真实等向图的表律。其余参数只作比较用。$\preceq$ 表示 $q$ 的随机序。

## 一侧温度变化的下界

对 $|h_i|\le1$，有只依赖于 $b_0,b_1,D,N$ 的 $c>0$ 使
$$
 \boxed{\begin{aligned}
  \mu_{u+a,v,h}&\succeq \mu_{u,v,h+c a\delta},
      &&0\le a\le1-u,\\
  \mu_{u,v+a,h}&\preceq \mu_{u,v,h-c a\delta},
      &&0\le a\le1-v .
 \end{aligned}}                                                     \tag{1}
$$
这两式允许不同边上出现不同的增量。特别地，对 $0\le v<1$，
$\mu_{1,v}\succeq\mu_{1,1,c(1-v)\delta}$。

证明用[两块的格条件](spray.md#半径的最大外界和最小外界)。两块各自满足格条件，改变 $q$ 到 $1-q$ 同时反转各坐标，保持格条件。取非负分数幂的乘积仍然如此。给定其余任意记录，每个单点的密度与其 Beta 先验一致可比，因为各配分所改的指数仅涉及至多 $D$ 条有界边。以下允许 $|h_i|\le2$。

写 $W_X=\log (Z_X^A/Z_X^J), W_Y=\log (Z_Y^A/Z_Y^J)$。第一块满足
$$
   \partial_{q_i} W_X\ \ge\
           c_0 \sum_{j\sim i}(A_{ij}-J_{ij})q_j .
$$
确实，按[两点微分](resolvent.md#单点微分)，导数用相应角图的实际点积二点除以 $2q_i$ 表示。角图增键时二点不减，而原角图中的相邻实际二点至少为 $c q_i q_j$，由单边下界及 Griffiths 或 Ginibre 即得。故
$$
       W_X-c_0\sum_{ij\in E}(A_{ij}-J_{ij})q_i q_j
$$
递增。对任意有界递增测试 $F$，有
$$
  \operatorname{Cov}(F,q_i q_j)
                  \ge c_1\operatorname{Cov}(F,q_i).
$$
事实上给定 $q_i$ 的条件协方差非负，而条件均值
$q_i\mathbb E[q_j\mid q_i]$ 减去 $c_1 q_i$ 仍递增，因为 $\mathbb E[q_j\mid q_i]$ 递增且一致不小于某个正数。交换 $i,j$ 相加得
$$
 \operatorname{Cov}(F,W_X)\ge c\sum_i\delta_i\operatorname{Cov}(F,q_i),
 \qquad
 -\operatorname{Cov}(F,W_Y)\ge c\sum_i\delta_i\operatorname{Cov}(F,q_i).
                                                                    \tag{2}
$$
后者对 $1-q$ 和 $-F$ 用同一证明。将 $c$ 缩小到 $cD b_1\le1$，沿 (1) 两端的连线积分 (2) 即可。最后一条推论取 $h_i=c(1-v)\delta_i$ 及 $a=1-v$。

## 弱块的实际多点

若 $\inf_i\delta_i\ge\delta>0$，以 $\mu_{1,v}$ 抽表，再以第二块的 $A$ 图抽角，记 $Y_i$ 为该块一根轴的实际坐标。取 $2m$ 个可重复的外腿，$\mathcal L$ 为它们按图距离两两匹配的最短总长度。则
$$
        0\le\mathbb E\prod_{a=1}^{2m}Y_{x_a}
                     \le C^m \exp[-c(1-v)\delta\mathcal L].
                                                                    \tag{3}
$$
实际多点的条件均值关于 $q$ 递减。标量块用 Griffiths，圆周块将同一根轴的乘积展开为非负系数的余弦和，用 Ginibre。于是 (1) 将平均从上方控制为真 $A$ 图加单点第一块易轴 $c(1-v)\sum_i\delta_i q_i$ 的多点，再用[弱轴多点指数界 (1)](../axis/transverse.md#有限图)。交换两块，$\mu_{u,1}$ 对第一块有同样的结论。这里给定表后的弱块用较强的 $A$ 图也成立。

## 两块的交叉项

取[两温等式](resolvent.md#两个温度)中的 $K^J,K^A,H^J,H^A$，写
$$
 D=\operatorname{diag}(2\nabla W_X),\qquad
 E=\operatorname{diag}(-2\nabla W_Y),\qquad
 L=A-J,\qquad \Delta K=K^A-K^J .
$$
则
$$
 \boxed{\quad
 \mu_{u,v}\big[\Delta K+((1-u)K^A+uK^J)D H^J
                         +v\,\Delta K E H^J\big]
                 =\mu_{u,v}\big[K^A L H^J\big].
       \quad}                                                       \tag{4}
$$
左边三项均逐项非负。另有
$$
 \mu_{u,v}[K^A-H^A]
       =\mu_{u,v}\big[K^A((1-v)E-(1-u)D)H^A\big].
                                                                    \tag{5}
$$
由两温等式带任意光滑测试的版本，取
$F=\exp(uW_X+vW_Y)$，两倍对数梯度的对角矩阵为 $u D-v E$。对第一块单独变温再减原图，得到 (4)。同时变温得 (5)。这里不需对 $F$ 预设单调性。

(1) 在靠真实 $A$ 图的两条边上给出有符号的比较，(3) 也允许弱块在整张表上用最高键强。沿 $(0,0)\to(1,1)$ 的真实两端变化仍有相反的两项，以上没有比较这两项之差。
