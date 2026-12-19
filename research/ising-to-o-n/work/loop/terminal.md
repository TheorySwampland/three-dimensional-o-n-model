# 单个接线点的通行概率平方

取有限无自环铁磁 XY 图，可以有平行边。把全部固定角为零的端子合成同一点 $v$。零扭角下在 $v$ 积分或取固定角零给相同的配分。相位测试只放在接到 $v$ 的腿上，不同腿可取不同实值。以下证明一个[逐图定向平方界](../os/direction.md)的多端版。它适用于正场的幽灵点、两面同角接线的柱体，也可给[周期绕数](../continuity/winding.md)作单调上界。

## 固定重图

取任意带标号边副本的偶图 $m$，抽一次均匀平衡定向 $\alpha$。令 $i$ 遍历接在 $v$ 的边副本，$\alpha_i$ 以指向 $v$ 为正。其余边副本 $c$ 任取参考方向。在 $v$ 以外各点独立均匀配对入出半边，得到首尾都是 $v$ 的开迹及不碰 $v$ 的闭迹。令
$$
 Q_c=\Pr(c\text{ 在开迹上}),\quad
 P_{ci}=\Pr(c\text{ 在含 }i\text{ 的开迹上}),\quad
 J_c(u)=\mathbb E\big[\alpha_c\sum_i u_i\alpha_i\big].
$$
这里 $c$ 不接在 $v$，并且 $\sum_i P_{ci}=2Q_c$。有
$$
 \boxed{\quad
 |\mathbb E\alpha_c\alpha_i|\le Q_c P_{ci},\qquad
 |J_c(u)|\le Q_c\inf_{b\in\mathbb R}\sum_i |u_i-b|P_{ci}
 \le (\max u-\min u) Q_c^2 .
 \quad}                                                               \tag{1}
$$
无源腿时各项取零。第一式还给出第二式，因为 $\sum_i\alpha_i=0$。右端的 $Q_c^2$ 只计一次是否碰到接线点。

**切换。** 切下边副本 $c$，记余图 $H$。把 $c$ 的参考方向取为 $b\to a$，以下 $a,b$ 也表示相应点的单位电荷。给定 $\alpha_c=1$ 后，$H$ 的净出量为 $q=a-b$。记 $N_t(H)$ 为净出量 $t$ 的定向数，置
$$
 q'=a+b-2v,\qquad n=N_q(H),\qquad n'=N_{q'}(H).
$$
在 $a,b$ 留外端头以代表切掉的 $c$。若在 $v$ 外已配对且两个端头彼此接通，则两端都是起点的 $q'$ 情形不可能。否则两个端头各接到 $v$，把 $b$ 到 $v$ 的一段反向即把 $q$ 变为 $q'$。局部配对的分母不变，且原先开迹的两条源腿仍然是两个端头分别到达的源腿。反变换反向从 $b$ 出发的段。全反向保持无向配对的律，故
$$
 Q_c=n'/n,\qquad P_{ci}=Q_c\,\mathbb E_{q'}\alpha_i.                     \tag{2}
$$
第二式中，从两个起点到达 $v$ 的源腿均取正。其余 $v$ 到 $v$ 开迹可独立反向，对均值没有贡献。若 $n'=0$，下文只须用相应的未归一化等式。

再取两份独立均匀的 $q$ 定向，在同向的边上保留共同方向，称为红层。异向的边取第一份方向，称为蓝层。红层净出量 $q$，蓝层平衡。给定红边集合 $S\subset H$，两层各自均匀且独立。因此
$$
 n^2=\sum_{S\subset H}N_q(S)N_0(H\setminus S),\qquad
 (n')^2=\sum_{S\subset H}N_{q'}(S)N_0(H\setminus S).
$$
在红层作同样的配对。用 $Q_c^{\rm red}, P_{ci}^{\rm red}$ 记红层碰 $v$ 及同时用到源腿 $i$ 的概率，概率包含抽取 $S$。由于蓝层均值为零，将 (2) 逐 $S$ 求和并在 $q'$ 上也用两份相同定向的拆分，得到
$$
 Q_c^{\rm red}=Q_c^2,\qquad
 P_{ci}^{\rm red}=Q_c^2\mathbb E_{q'}\alpha_i=Q_cP_{ci}.                 \tag{3}
$$
更明确地，第二式分子为 $\sum_S N_{q'}(S)^2N_0(H\setminus S)\mathbb E_{q',S}\alpha_i$，其中 $i\notin S$ 时把均值记零。这个和等于 $(n')^2\mathbb E_{q'}\alpha_i$。

最后 $\mathbb E\alpha_c\alpha_i=\mathbb E_q\alpha_i$，把右边写成红蓝拆分后只有红层中通过 $c$ 的开迹有非零贡献。其绝对值至多 $P_{ci}^{\rm red}$，这就证明了 (1)。红层是两份条件定向的同向边，不能用任意一次均匀重配代替。

## 退火与磁化

用[双份零偏移律](conditional.md#两个重叠场)抽 $m$。对内部底边 $e=\{a,b\}$，记 $c\mid e$ 为全部标号副本，$G_{xy}=\langle z_x\bar z_y\rangle$，$z_x=e^{\mathrm i\theta_x}$。则
$$
 \begin{aligned}
 \mathbb E\sum_{c\mid e}Q_c &= 2J_e G_{av}G_{bv},\\
 \mathbb E\sum_{c\mid e}Q_c^2 &= 2J_e\langle z_a z_b\bar z_v^2\rangle .
 \end{aligned}                                                          \tag{4}
$$
确实，标记一条 $c$ 消去阶乘，给 $J_e/2$，且 $N_0(m)=2n$。由 (2)，两式余下的定向计数分别为 $4nn'$ 和 $4(n')^2$。两套定向净出量的半和、半差就是两份物理电流的净出量，故得到 (4)。

记 $Y=\operatorname{Var}(\sum_i u_i I_i)$，这里 $I$ 为**单份**物理整数流，$i$ 在此按底边取值，各副本用同一 $u_i$。若 $J_e=\beta K_e$，则[增边导数](../continuity/cumulant.md#增边导数)给
$$
 \mathbb E\sum_{c\mid e} J_c(u)^2=2\partial_{\log J_e}Y .
$$
假设 $u$ 在第一组源腿上为一，在第二组为零。选择 $r$ 个边不交的内部截面，每个均隔开两组端点，截面方向都按同一通量约定。记这些底边的并为 $D$。守恒给 $|\mathbb E\sum_{c\mid D} J_c(u)|=2rY$。于是 (1)、(4) 和 Hölder 给出
$$
 \boxed{\quad
 rY\le\sum_{e=ab\in D}J_e\langle z_a z_b\bar z_v^2\rangle,
 \qquad
 (rY)^3\le
 \left(\sum_{e=ab\in D}J_eG_{av}G_{bv}\right)^2
 \sum_{e\in D}\partial_{\log J_e}Y .
 \quad}                                                               \tag{5}
$$
这里第二式用了 $\sum\mathbb E |J_c|\le(\sum\mathbb E\sqrt{|J_c|})^{2/3}(\sum\mathbb E J_c^2)^{1/3}$。取截面时先将两组源腿的共同顶点分成两端，所以在合点图上 $D$ 的每一层代表相同的上同调类。

在三维环面，将时间零层锁在一起成为 $v$。锁层内部边的固定因子抵消。其余各点按时间 $1,\ldots,n-1$ 排列，接头两侧按上面两组腿处理。由[相位单调性](../lee/phase/rayleigh.md)，原环面的绕数方差至多为这个接线图的 $Y$。同样的估计也直接适用于固定端角柱的曲率。若中部磁化有 $G_{av}\le M_n$，取中部正比于 $n$ 个截面，(5) 给
$$
 Y^3\le C_\beta n^3 M_n^4\,\partial_{\log\beta}Y .
$$
与[未接线的逐面访问](../continuity/cumulant.md#立方环面的局部化)相比，这里不需要对同一迹的远处截面逐副本累加，不过要付出将截面接线后的磁化。尚未由 (5) 得到三维临界 $Y$ 的一致上界。
