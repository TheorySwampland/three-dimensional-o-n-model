# 逐圈披露中的第一色磁化鞅

取任意有限无自环图，$J_e=\beta a_e$，$a_e\ge0$，$\beta>0$。单位圆坐标为 $X,Y$，可另加非负纵场 $h_x X_x$。用[稀疏标记](thin.md)的第二色 Taylor 展开、局部配对和次数 $m$。此处从无源图出发，$X$ 方向可有任意额外外腿。结论都是有限图公式，待复核。

在每个第二色边副本上独立放单位速率指数时钟。每个圈在其上最早的时钟响起时被完整披露。记 $\mathcal F_s$ 为截至时刻 $s$ 已披露的圈及披露时刻，不读未披露的重数。各圈在其首次响铃的边上定根，再独立等概率选方向。若从原带号配对出发，只记录按顺序走过的底边，忘去原副本编号。令 $m_x(s)$ 为已披露圈在 $x$ 的总经过次数。

## 跳率和条件核

给定 $(s,m)$，以 $Z_s(m)$ 表示下列余图的配分函数。
每点 $(u_x,v_x)$ 的先验为 $S^{2m_x+1}$ 上均匀概率的头两坐标，指数为
$$
       \sum_{xy}J_{xy}(u_xu_y+e^{-s} v_xv_y)+\sum_x h_xu_x .
$$
另记
$$
          W_s(m)=Z_s(m)\prod_x(2^{m_x}m_x!)^{-1}.
$$
则给定 $\mathcal F_s$，未披露部分等于这个余图对第二色的原始配对展开，第一色的原 $X$ 读数用 $u$ 读取。每次跳动添一条有根有向的非空闭游走 $\gamma$，$k=k(\gamma)$ 为其逐点出发次数，$\ell=\ell(\gamma)$ 为其长度。跳率为
$$
       \boxed{\qquad
       q_s(m,\gamma)=
       \frac12 e^{-s\ell}
           \left(\prod_{xy\in\gamma}J_{xy}\right)
             \frac{W_s(m+k)}{W_s(m)} .
       \qquad}                                                       \tag{1}
$$
乘积按实际步数，允许往返与重访。新状态为 $m+k$。

事实上截至 $s$ 的保留概率是 $1-e^{-s\ell}$，再给出各保留圈的首次标记与方向不改变[余图分解](thin.md#条件化整条圈)。在余图上沿指定起点的游走顺次选择边副本，选择数消去 Taylor 阶乘，给每个使用点增加 $k_x$ 枚配对。单点球矩将余图由 $m$ 改为 $m+k$，并给 $m_x!/[2^{k_x}(m_x+k_x)!]$。指定首枚副本本身以速率一响铃，指定方向另付 $1/2$，即得 (1)。这个推导不按无根圈的长度归一。特别地
$$
        \sum_\gamma q_s(m,\gamma)
          =e^{-s}\sum_{xy} J_{xy}\langle v_x v_y\rangle_{s,m}.
$$
交叉检查可直接按所有未披露的第二色副本求期望。全图副本总数有全部指数矩，过程几乎必然只跳有限次。

## 非负连续漂移和非正跳变

令 $A$ 是非负系数的第一色多项式，记
$$
                 F_s(m)=\langle A(u)\rangle_{s,m}.
$$
则
$$
 \boxed{\qquad
 F_s(m+k)\le F_s(m),\qquad
 \partial_s F_s(m)=
       \sum_\gamma q_s(m,\gamma)\,[F_s(m)-F_s(m+k)]\ge0 .
 \qquad}                                                            \tag{2}
$$
第二式表示在计数表固定时的偏导。过程 $F_s(m(s))$ 是初值为 $\langle A(X)\rangle$ 的有界鞅。

第一步用 $w_x=u_x^2+v_x^2$，给定 $w$ 后写
$u_x+\mathrm i v_x=\sqrt{w_x} e^{\mathrm i\theta_x}$。两种边指数合成
$$
 \frac{J_{xy}\sqrt{w_xw_y}}2\,
  \big[(1+e^{-s})\cos(\theta_x-\theta_y)
      +(1-e^{-s})\cos(\theta_x+\theta_y)\big].
$$
各系数均非负，$A$ 按角展开也只有非负的余弦系数。Ginibre 保证给定半径的期望对各 $w$ 递增，且角配分的对数在不同半径间混合差非负。未乘角配分前，$m_x=0$ 时 $w_x=1$，$m_x\ge1$ 时 $w_x$ 的先验为 $\mathrm{Beta}(1,m_x)$。增加 $m_x$ 使先验按密度比序下降，故乘入角配分后仍按随机序下降，由 FKG 或逐点条件化可见。由一变到小于一的情形可先固定该点半径再积分。得到第一式。

鞅来自条件期望。给定当前状态，令时间前进一个微量便有 (2) 的补偿式，也可从任一确定的 $(s,m)$ 重新启动余图。特别地，关于第二色强度的偏导有
$$
 -e^{-s}\sum_{xy}J_{xy}\operatorname{Cov}_{s,m}(A(u),v_xv_y)
                    =\sum_\gamma q_s(m,\gamma)[F_s(m)-F_s(m+k)] .
$$
只给指定的非负边集运行时钟也可逐边得到这种分解。

## 方差和相对熵

对另一第一色非负系数多项式 $B$，令 $G_s(m)=\langle B(u)\rangle_{s,m}$。记 $\delta_\gamma F=F_s(m)-F_s(m+k)$，$\delta_\gamma G$ 同理。对 $0<T\le\infty$，
$$
 \begin{aligned}
 \operatorname{Cov}(A(X),B(X))
 &=\mathbb E\operatorname{Cov}_{T,m(T)}(A(u),B(u))\\
 &\quad+\int_0^T \mathbb E\sum_\gamma
                   q_s\,\delta_\gamma F\,\delta_\gamma G\,ds .
 \end{aligned}                                                       \tag{3}
$$
两项非负。条件余图中的协方差可先固定 $w$ 使用 Ginibre，再对 $w$ 用正关联。积分是两个鞅的交叉变差期望，跳前状态取 $m=m(s-)$。 特别地，披露越多，留在条件核中的平均第一色协方差越小。$T=\infty$ 时条件核仅有第一色的标量相互作用。

若 $F_0(0)>0$，在已披露历史上以 $F_s(m(s))/F_0(0)$ 换测度为 $\nu_A$，原律记作 $\nu$。新跳率为 $q_s r_\gamma$，其中
$$
                    r_\gamma=F_s(m+k)/F_s(m)\in[0,1].
$$
因此
$$
 \boxed{\quad
 \frac12\mathbb E_{\nu_A}\int_0^T\sum_\gamma
                   q_s(1-r_\gamma)^2\,ds
 \le D(\nu_A|_{\mathcal F_T}\Vert\nu|_{\mathcal F_T})
 \le\mathbb E_{\nu_A}\int_0^T\sum_\gamma
                   q_s(1-r_\gamma)^2\,ds .
 \quad}                                                             \tag{4}
$$
事实上在对数密度中，固定计数表的连续变化率为 $\sum q_s(1-r_\gamma)$，跳变为 $\log r_\gamma$。在新律下取期望后被积项为 $\sum q_s(1-r_\gamma+r_\gamma\log r_\gamma)$，即得所述两界。也可对有界密度用 $z\log z$ 和截断，避开对数零点。对 $A=X_x X_y$，则 (4) 中间项不超过 $\log(2/G(x-y))$，在此句取零场。这个熵估计控制的是第一色源对第二色披露的偏移，不包含把第二色本身的源开迹加入披露时的额外信息。

## 温度导数

固定 $s$ 和当前计数，定义
$$
       U_s(m)=\partial_{\log\beta}\log Z_s(m),\qquad
       S_s(m,\gamma)=\ell+U_s(m+k)-U_s(m).
$$
$S$ 是 (1) 关于 $\log\beta$ 的对数导数，场强 $h$ 和时间表均保持不变。又有 $U_s(m+k)\le U_s(m)$，因为固定半径后的待测量就是上述两类非负系数的带权余弦，沿用 (2) 的单调性。故 $S\le\ell$。令 $\dot F_T(m)$ 为固定 $m$ 的 $\log\beta$ 偏导，则
$$
 \boxed{\quad
 \partial_{\log\beta} F_0(0)
    = \mathbb E_\nu \dot F_T(m(T))
      -\int_0^T \mathbb E_\nu\sum_\gamma
                          q_s\,\delta_\gamma F\,S_s(m,\gamma)\,ds .
 \quad}                                                              \tag{5}
$$
右侧第一项非负，再次由固定半径 Ginibre 和半径正关联。第二项保留每条被披露圈的长度与余图总能量变化之差。

具体地，设 $N$ 是把原两种边作用都展开后的总边副本数，不计场腿。其在 $\mathcal F_s$ 下的条件均值为已披露总长度加上 $U_s(m)$，这是 (1) 所用的同一个余图分解。该鞅的跳变正是 $S$。原响应为 $\operatorname{Cov}(A(X),N)$，其中带 $A$ 的项按插入后展开解释。条件于 $\mathcal F_T$ 后，其余图响应为 $\dot F_T$，两个条件均值的交叉变差给负的积分项。若要避免同时把自旋值和展开重数置于同一概率空间，只须对同一圈历史的两份未归一权微分。分母权的对数导数是已披露总长度加 $U_T$，分子权还要对 $F_T$ 微分，故只对两个实际的历史鞅取交叉变差即可。副本总数有二阶矩，取 $T=\infty$ 亦成立。用同一个 $N$ 鞅还得到
$$
 \int_0^T\mathbb E_\nu\sum_\gamma q_s S_s(m,\gamma)^2\,ds
                          \le\operatorname{Var}_\nu N .
$$

在 (5) 中仅以 $\ell$ 代替 $S$ 会忽略总能量降低。即使 (4) 给出相对跳变的平方和控制，最后一个平方和仍按真空而非带源平均。尚未从这两种平均得出足以排除中间温区的界。
