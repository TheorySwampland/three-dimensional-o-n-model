# 球谐沿热核图的凸性和生成树补集

研究推导，待复核。用[多重荷净流](multipole.md)说明有限度量图上球谐的逐边对数凸性及曲率的全图约束。这里变化的是热核边上**读数的位置**。没有断言关于球谐次数的[对数凸性](../inequality/casimir.md)，后者在一般图不成立。

取任意连通有限图，每条边 $e$ 长 $t_e>0$，边权为 $S^{d-1}$ 的热核 $k_{t_e}$，半群取 $e^{t\Delta}$。允许任意分支和多重边，可先细分以去掉自环。任意 $d\ge2$。沿用[端点移动](cable.md)的度量图约定。取 $k\ge1$ 和总数为 $k$ 的非负整数汇表 $Q$，在其支点先作细分。令
$$
       H_Q(x)=\langle z_x^k\bar z^Q\rangle,\qquad
        \lambda_k=k(k+d-2),\qquad f_Q(x)=\frac{\log H_Q(x)}{\lambda_k}.
$$
沿边移动 $x$ 时所有汇都留在原处。下面包含 $H_Q>0$ 的证明。

## 两端斜率

在任意点 $a$ 和一条朝 $b$ 的臂 $e$ 上，出发方向导数满足
$$
          \partial_e f_Q(a)=2p_Q(a,b)-1,                             \tag{1}
$$
其中 $p_Q$ 用[多重荷极值 (1)](multipole.md#结论)在每条热核边换成长指数链后读出，在该臂第一条边上取极限。于是每条臂的右侧在 $[-1,1]$ 内，且
$$
 \begin{aligned}
   \sum_{e\ni a}\partial_e f_Q(a)&=2-2Q_a/k-\deg a,\\
       \sum_{a\in S,\ b\notin S}p_Q(a,b)&\ge 1-Q(S)/k
                 &&(\varnothing\ne S\subset V).                     \tag{2}
 \end{aligned}
$$
在链逼近中用割式时，把两端都在 $S$ 的整条链加入 $S$，其余链只保留原来在 $S$ 的端点。细分后仍可再用 (2)。

### 一阶计算与严格正性

记 $V_e=\nabla_{s_a}\log k_{t_e}(s_a,s_b)$。沿此边走出的 $H_Q$ 导数为
$$
          -\lambda_k H_Q(a)+2\langle \bar z^Q
                                     \nabla z_a^k\cdot V_e\rangle.   \tag{3}
$$
如[一次、二次端点移动](cable.md#顶点与边内的一阶式)，只把 $z_a^k$ 移到相邻内点，使用热半群的乘积公式。即使 $Q_a>0$ 也不微分 $\bar z^Q$。

先在指数链近似上计算第二项，此时 $V_e$ 是第一条边强乘邻点向量的切向投影。用[固定第一点的平面](multipole.md#固定出发边的第一个点)，取 $s_a=e_1$，$z_a=r$，写 $w=\sqrt{1-r^2}\,e_3+\mathrm i e_2$，$d=2$ 时取 $r=1$ 且 $w=\mathrm i e_2$。在固定后的平均 $\mu$ 下，
$$
     \mu(\bar z^Q)=B r^k,\qquad
             \mu(V_e\bar z^Q)=A_e r^{k-1}\bar w .
$$
因为切向量不能接至纵场，必须接到一枚外腿。两个系数均与 $r$ 无关，$B>0,A_e\ge0$。按净流定义，$p_Q(a,b)=A_e/(k B)$。另一方面 $\nabla z_a^k=k r^{k-1}w$，$w\cdot\bar w=2-r^2$。半径均值满足
$$
       \frac{\mathbb E[r^{2k-2}(2-r^2)]}{\mathbb E r^{2k}}
                    =\frac{k+d-2}{k}.
$$
所以 $\langle\bar z^Q\nabla z_a^k\cdot V_e\rangle=\lambda_k H_Q(a)p_Q(a,b)$。积掉链内部后，$V_e$ 的插入成为整条链核的初端梯度除以核。[链的一阶收敛](cable.md)因而先给出 $H_Q\ge0$ 和 $|\partial_e H_Q|\le\lambda_k H_Q$，在正处给出 (1)。

还需排除处处为零。若 $Q_a\ge1$，则 $H_Q(a)\ge(2/d)H_{Q-a}(a)$，右边按低一次的定义取值，零次置一。确实新增的一对同点腿给出 $r^2$。固定 $a$ 后低一次读数是 $r^2$ 的非负系数多项式，故乘 $r^2$ 再平均至少乘上 $2/d$。这一论证可先在指数链上作再取极限。对 $k$ 归纳，利用刚才的一阶界沿路传播严格正性即得结论。

## 非负的曲率和割

在不含顶点的开边上置
$$
                  d\nu_Q(s)=\tfrac12 f_Q''(s)\,ds ,
$$
顶点不给质量。取同一条边上任意两点 $a,b$，把这两点加入顶点表，若还有其它连接这两点的平行边就把其它边再细分。对 $\{a,b\}$ 用 (2)，扣去两行的和，即得
$$
        \nu_Q([a,b])=1-p_Q(a,b)-p_Q(b,a)\ge0.                       \tag{4}
$$
这里把 $[a,b]$ 视作单段，不在它内部保留额外顶点。因而 $f_Q$ 在每条边内凸。由 (2) 还有
$$
   \boxed{\begin{aligned}
         \nu_Q(\mathcal G)&=|E|-|V|+1,\\
       \nu_Q(E(S))&\ge |E(S)|-|S|+1
                                     &&(\varnothing\ne S\subset V),
    \end{aligned}}                                                   \tag{5}
$$
$E(S)$ 为两端都在 $S$ 的边，$\mathcal G$ 是全度量图。等式对细分保持不变。

具体地，在原图或它的任意有限细分中，存在生成树的概率分布，使每段不入树的概率正好是 $\nu_Q$ 在该段上的质量。写 $w_e=1-\nu_Q(e)\ge0$，则 $\sum w_e=|V|-1$，且 (5) 给 $\sum_{E(S)}w_e\le|S|-1$。对任意边表 $F$，在各连通分量上相加得 $\sum_F w_e\le |V|-\#\mathrm{comp}(V,F)$。对任意线性费用先统一加常数到非负，再按降序逐边贪心保留不成圈的边。得到的生成树在每个前缀上都达到此秩上界，因此线性费用至少为 $w$ 的费用。由有限维分离，$w$ 在生成树指示向量的凸包内。

## 回到二次球谐的指数

取 $Q=k y$，用 $h_k(x,y)=\langle P_k^{(d)}(s_x\cdot s_y)\rangle$ 表示通常归一球谐。由共同旋转或固定 $s_y$，有 $H_{k y}(x)=\mathbb E r^{2k}\,h_k(x,y)$。记 $\nu_k=\nu_{k y}$。令 $U$ 为在 $y$ 接地、从 $x$ 注入一个单位电流时的电位，每段电阻取段长，在边内作线性延拓。即对任意连续分段光滑函数 $v$，
$$
                    \int_{\mathcal G} U' v'=v(x)-v(y).
$$
则
$$
  \boxed{\quad \frac{\log h_k(x,y)}{\lambda_k}
                  -\frac{\log h_1(x,y)}{d-1}
         = 2\int_{\mathcal G} U\,d(\nu_1-\nu_k).\quad}               \tag{6}
$$
确实 $v=f_{k y}-f_y$ 在所有顶点的外向导数和为零，故逐边分部即给此式。若为树，(5) 迫使两份测度均为零，(6) 给出精确球谐指数。一般图要得到 $h_2\ge h_1^{2d/(d-1)}$，等价于证明 $\int U\,d\nu_2\le\int U\,d\nu_1$。两者虽然有完全相同的 (5)，这里仍缺对同一电位的次序。
