# 中性端面上的定向抵消

采用[中性星形端面](injection/neutral.md)的零场有限图和记号。这里说明为何在该图上把带号角流换成同圈概率的任意固定次幂，会失去很大的量。论证只使用有限端面图的真实重数律。

## 能量的积分

端面新增星边分为左右两组 $L,H$，都在收集的圆自旋与层内格点之间。使两组的耦合分别为 $s\beta/2,t\beta/2$，$s,t\in[0,1]$。原有的内边耦合不变。取两份独立的无源有向流，合并为带标号的无向重图 $m$。给定 $m$ 后独立抽取一份均匀平衡定向 $\alpha$，在各点将入出半边独立均匀配对。对于边副本 $c,d$ 定义
$$
 j_{cd}=\mathbb E(\alpha_c\alpha_d\mid m),\qquad
 p_{cd}=\Pr(c,d\text{ 在同一条圈上}\mid m).
$$
各边参考方向任取。$c\mid e$ 表示 $c$ 属于底边 $e$。由[能量协方差的双流式 (2)](../embedding/energy.md#精确比较)和对 $\log Z$ 的两次积分，
$$
 \boxed{\quad
 D(U,U)=\frac12\int_0^1\!\int_0^1
 \mathbb E_{s,t}
  \sum_{e\in L,f\in H}\sum_{c\mid e,d\mid f}j_{cd}^2
     \,\frac{ds\,dt}{s t}.\quad}                                     \tag{1}
$$
其中 $D(U,U)=\log[Z_{UU} Z_{ff}/(Z_{Uf}Z_{fU})]$，$f$ 作为端面下标表示不增强。端点处的收敛由有限图的角积分和原始混合导数保证。给定 $c$ 的方向再切下该边，[定向平方界](../os/direction.md#边定向的条件界)给 $|j_{cd}|\le p_{cd}^2$。可是用这个上界估算 (1) 会产生下面的损失。

## 同圈概率的一阶矩

任取零场铁磁 XY 图，有两条不同底边 $e=xy,f=zw$，强度 $J_e,J_f>0$。令 $G_{xz}=\langle s_x\cdot s_z\rangle$。有
$$
 \mathbb E\sum_{c\mid e,d\mid f} p_{cd}
  =J_e J_f (G_{xz}G_{yw}+G_{xw}G_{yz}),\qquad
 \mathbb E\sum_{c\mid e,d\mid f}1\le 4J_e J_f .                       \tag{2}
$$
若切下标记的 $c,d$，记余图在三个可能的外腿分配下的定向数为
$$
 A=N_{x+y-z-w},\qquad B=N_{x+w-y-z},\qquad C=N_{x+z-y-w}.
$$
原无源定向数为 $2(B+C)$，同圈概率为 $A/(B+C)$。后者由先定向 $c$ 再用[开迹公式 (3)](../os/direction.md#边定向的条件界)得到。分母零时 $A$ 也为零。以标记消去重数阶乘，留下系数 $J_eJ_f/4$，余图按[双定向正泛函](../switch/identity.md)得到 $J_e J_f[A(B+C)]$，正是第一式。第二式也可对双份配分分别求两边的导数，得到两个各自绝对值至多 $2$ 的余弦和的乘积，再乘 $J_eJ_f$。于是若括号内的二点乘积和至少为 $a>0$，对任意固定 $p\ge1$，由 Jensen 有
$$
 \mathbb E\sum_{c\mid e,d\mid f} p_{cd}^{\,p}
       \ge J_e J_f\,4^{1-p}a^p .                                    \tag{3}
$$

## 临界端面

取 $\beta=\beta_\chi$，$r\ge1$，柱长 $n=2r+2$，块边长 $l=8r+1$，横向有 $q\times q$ 块，$M=q^2l^2$。在每块左右两面各选同一侧的一个收集自旋，例如该行的第 $i$ 块都选 $g_{i-1}$，其在左右端面的两个副本记为 $g,g'$。只要 $1/2\le s,t\le1$，就有与 $r,q$ 及所在块无关的
$$
 G_{gg'}\ge c_\beta>0.                                                \tag{4}
$$
事实上删边后只保留该块内的柱体与所选两个星心，把保留的星边强度降到 $\beta/4$。若把两星心固定到给定角，层 $1,n-1$ 就各受均匀场 $\beta/4$。按[有限场与固定端的相对比较 (1)](../ising-ii/force.md#有限场逼近全固定的相对误差)，逐端把场强从 $\beta/4$ 改为 $\beta$，相对角曲率至多增大固定倍数。场强为 $\beta$ 时恰是标准临界柱体的曲率 $\mathcal T_r$，由[临界下界 (4)](../lee/series.md)一致离零。将星心角重新积分，由[角度比较 (2)](../lee/phase/angle.md)知星心点积一致离零。恢复其余边只会增大此读数。

同块上取任意星边 $e=xg,f=zg'$，其中 $x,z$ 是两端面上任意两个块内格点。由单边下界 $G_{xg},G_{zg'}\ge I_1(\beta/4)/I_0(\beta/4)$、(4) 和[三点乘积](../infrared/charged.md)，有 $G_{xg'}G_{gz}\ge c'_\beta>0$。应用 (3)，每个这样的星边对的读数都有统一正下界。令 $\mathcal B$ 表示各块这些有序星边对的并集，$|\mathcal B|=q^2l^4$。故
$$
 \boxed{\quad
 \frac1M\int_{1/2}^1\!\int_{1/2}^1 \mathbb E_{s,t}
  \sum_{(e,f)\in\mathcal B}\sum_{c\mid e,d\mid f} p_{cd}^{\,p}
       \,\frac{ds\,dt}{s t}\ge c_{\beta,p}\,l^2 .\quad}               \tag{5}
$$
反之，把 (5) 中的 $p_{cd}^{\,p}$ 换为 $j_{cd}^2$，由 (1) 及[逐星心固定](injection/neutral.md#逐个固定新增自旋)至多为
$$
 \frac{2D(U,U)}M\le\frac{2D(P,P)}M\le4\log(2)s_n=o(1/n).
$$
有限横截面的曲率除以面积至多为 $s_n$ 由平铺得到，末步使用[刚度起点](../continuity/onset.md)。这些比较对 $q$ 一致。

所以在此中性端面图上，即使把要求的同圈幂次取得任意大但固定，同圈概率也无法单独给出有用的上界。真实的定向二阶矩除以同圈四阶矩，在所选区域按积分求和后是 $o(n^{-3})$。临界问题需要把这里的带号抵消估计得更精确，还要处理星边强度靠近零的部分。
