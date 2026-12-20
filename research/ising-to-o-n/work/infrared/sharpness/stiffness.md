# 两键正关联等价于端角刚度随任一内边不减

固定整数 $N\ge2$，$n=N-1$。所有图有限，边强非负，单点先验为单位球面均匀概率。记 $C_{ij}=\sigma_i\cdot\sigma_j$。以下等价性对每个固定的 $N$ 分别成立，不要求先在其它维数证明。

## 三种检验

以下三项等价。

1. 每张零场图上任意两点对的点积协方差均非负，两点对可以是虚边。
2. 任取图中两个端点 $p,q$，将它们固定，积分其它点后设对数配分为 $H(c)$，$c=\sigma_p\cdot\sigma_q$。则对任意一条两端都在内部的边 $e$，
   $$
                       \partial_{J_e} H'(1)\ge0.                    \tag{1}
   $$
   只检验 $p,q$ 各以单条直达边连入的情形已经足够。
3. 在任意图上加非负同轴场 $\sum_i h_i X_i$。这里 $X,Y$ 是正交单位轴，$X_i,Y_i$ 为投影。记 $m_i=\langle X_i\rangle$，$G_{ij}=\langle Y_iY_j\rangle$。对任意实列 $v$ 令
   $$
      D_h(v)=\sum_i h_i m_i v_i^2-\sum_{ij}h_i h_j G_{ij}v_i v_j
                 =\frac12\sum_{ij}h_i h_jG_{ij}(v_i-v_j)^2 .        \tag{2}
   $$
   则对任意一条原图边或任意两点间的增边，
   $$
                     \boxed{\quad\partial_{J_e}D_h(v)\ge0 .\quad}  \tag{3}
   $$

等式 (2) 来自整体旋转的分部恒等式 $m_i=\sum_jG_{ij}h_j$。若把各点的场方向分别转角 $\theta v_i$，对数配分在零点的负二阶导数正是 $D_h(v)$。因而 (3) 等价于转动这些场时，内部任一键的均值在对齐处的二阶变化非正。只有场方向参与转动，内部相互作用保持各向同性。

在有限个端口 $s$ 分别给方向，允许每一端口向任意多个内点 $i$ 发出非负场腿 $A_{is}$。若端口转角为 $\theta v_s$，其刚度是
$$
 \begin{split}
 D_A(v)&=\sum_{s,i} A_{is}m_i v_s^2-
               \sum_{s,t,i,j} A_{is}A_{jt}G_{ij} v_s v_t\\
       &=D_h(\bar v)+\sum_i h_i m_i\operatorname{Var}_{A_i/h_i}v ,
      \quad h_i=\sum_s A_{is},\quad \bar v_i=\sum_s A_{is}v_s/h_i .
 \end{split}                                                       \tag{4}
$$
零场点在末两项取零。以上等价条件也等价于对任意这种多端口系统有 $\partial_{J_e}D_A(v)\ge0$。确实共端点正关联给出 $\partial_{J_e}m_i\ge0$，做法是给全部场增加一个公共自旋端，再利用整体正交不变性固定其方向。

## 从真键到端角

假设第一项。在保留端点的图上，另加一条 $K C_{pq}$，然后把两个方向都积分掉。端点内积的概率为
$$
     \nu_K(dc)\propto(1-c^2)^{n/2-1}\exp(Kc+H(c))\,dc,
                           \qquad -1<c<1 .
$$
写 $M_e(c)=\partial_{J_e}H(c)$。全图上两键协方差为
$\operatorname{Cov}_{\nu_K}(M_e(c),c)$。角核和插入在闭区间附近光滑，由球面偶矩的点积展开或端角 Taylor 可知。置 $x=K(1-c)$，则 $x$ 的各个固定阶矩收敛到单位率、形状 $n/2$ 的 Gamma 律相应矩。可先在 $c\ge0$ 上用 Gamma 积分支配，另一半区间指数小。因而
$$
        \lim_{K\to\infty}K^2\operatorname{Cov}_{\nu_K}(M_e(c),c)
                    =\frac n2\,M_e'(1)
                    =\frac n2\,\partial_{J_e} H'(1).               \tag{5}
$$
由非负性得 (1)。

反向只需分别在 $i,j$ 接两条同样小的场腿 $a>0$，通到两个端点。该两端刚度为 $a^2 G_{ij}$，由 (2) 取两点转角速度 $1,0$ 即得。于是 (1) 限于单腿端点，或 (3) 限于这种场，都给出
$$
          0\le\lim_{a\downarrow0}
             \partial_{J_e}G_{ij}
              =\frac1N\operatorname{Cov}_0(C_{ij},C_e).
$$
最后一步在零场用转动不变性。因此两端检验已经等价于第一项。

## 从两个端角实现任意实位移

下面从 (1) 的完整形式推出 (3)。因为 (2) 消去共同常数且为二次式，只需 $0\le v_i\le1$。固定两端方向 $p,q$，夹角 $\theta$。对每个有场的内点 $i$ 加一颗单位球面自旋 $S_i$，添加作用
$$
        L\,S_i\cdot\big[(1-v_i)p+v_i q\big]
                                      +h_i S_i\cdot\sigma_i .
$$
内部原边 $e$ 不动。令 $r_i(\theta)$ 为方括号的长度，$e_i(\theta)$ 为其单位方向。小角下
$$
       r_i(\theta)=1-\tfrac12 v_i(1-v_i)\theta^2+O(\theta^4),
                \qquad\arg e_i(\theta)=v_i\theta+O(\theta^3) .
$$
把新自旋积分掉得到因子
$$
         A_N\!\left(|L r_i e_i+h_i\sigma_i|\right),
$$
其中 $A_N$ 是单点第一坐标的矩母函数。可先除以 $A_N(L r_i)$，这不影响对 $J_e$ 的导数。对每个 $i$，除后的因子在 $\theta=0$ 处连同前两阶角导数一致于 $\sigma_i$ 收敛到
$\exp(h_i e_i(\theta)\cdot\sigma_i)$ 的对应值。

说明最后的导数收敛。用第一坐标 $x$ 的密度 $(1-x^2)^{n/2-1}$，在端点 $x=1$ 令 $y=t(1-x)$，可得
$$
       (\log A_N)'(t)=1-O(1/t),\qquad
       (\log A_N)''(t)=O(1/t^2).
$$
第二项是方差。置 $d=Lr_i$，则
$|d e_i+h_i\sigma_i|-d=h_i e_i\cdot\sigma_i+O(1/d)$，对方向求到二阶也有此界。固定 $r_i$ 时，用上两式即得方向导数收敛。在 $\theta=0$ 处有 $r_i'=0$，故剩余只须控制一次 $r_i$ 导数。对数差关于 $d$ 的导数为 $O(d^{-2})$，因为两个自变量相差有界，范数的一次 $d$ 导数为 $1+O(d^{-2})$。再乘 $L$ 仍趋于零。于是可在内点积分中对角度微分，也可同时插入有界的 $C_e$。在 (1) 中送 $L\to\infty$ 即得 (3)。

这个辅助自旋步骤保留了场腿的长度。若把同一点的场直接分成 $h_i v_i$ 与 $h_i(1-v_i)$ 两条腿，则二阶会多出 (4) 的方差项，从该式非负不能直接扣掉此项。

## 一种矩阵写法

固定内边 $e$，取 $B_{ij}=\operatorname{Cov}(C_e,Y_iY_j)$。则 (3) 是
$$
                  \operatorname{diag}(h_i(Bh)_i)
                      -\operatorname{diag}(h)B\operatorname{diag}(h)
                                    \succeq0 .                      \tag{6}
$$
只须在模型本身的 $h$ 上检验，不要求 $B$ 的每个非对角元都非负。若 (6) 在全图成立，取另一个很强的同向场点作为参考，还可得到下述必要条件。在同轴场下任给 $i$，令 $H_{ij}=\operatorname{Cov}(X_i,X_j)$，则
$$
 \operatorname{diag}(h_j H_{ij})
   -\operatorname{diag}(h)\,\partial_{h_i}G\,\operatorname{diag}(h)
   -\frac{(G_{ij}h_j)_j(G_{ik}h_k)_k^{\mathsf T}}{m_i}\succeq0
                   \qquad (m_i>0).                                \tag{7}
$$
事实上在原图外加一颗场强趋于无穷、方向也可转动的辅助自旋，用从它到 $i$ 的零强度测边。极限中其方向固定，(3) 要求该方向与第 $i$ 点的条件均值点积，在任何各点小转角和该方向自身的小转角下都具有非负二次亏损。把该方向角速度记为 $w$，计算亏损得到前两项的二次式，加上
$m_i w^2-2w\sum_j G_{ij}h_j v_j$。对 $w$ 取最小值即得 (7)。这等价于在对齐处，任意内点的均值向量长度对于场方向的二阶变化非正。若原图在该点是两部分之间唯一的接点，两个场方向各属于一侧，则两组方向的对应结论见[中点恒等式 (4)–(5)](cycle.md#任意两条端角核之间的中点)。一般情形仍待解决。
