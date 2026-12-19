# 正场折叠的随机削弱与相对方差

取有限铁磁 XY 图，允许任意非负余弦场 $h_i$。记 $z_i=e^{\mathrm i\theta_i}$，$X_i=\cos\theta_i$，$Y_i=\sin\theta_i$，
$$
 m_i=\langle X_i\rangle,\qquad
 K_{ij}=\langle Y_iY_j\rangle,\qquad
 C_{ij}=\operatorname{Cov}(X_i,X_j),\qquad
 G_{ij}=\langle z_i\bar z_j\rangle,\quad H_{ij}=\langle z_iz_j\rangle .
$$
$G$ 在本页保留实场。记 $F_t(i,j)$ 为去掉场并将普通边强度替换为 $J_{uv}\sqrt{t_u t_v}$ 后的点积，再乘 $\sqrt{t_it_j}$。

## 结论

存在一组共同的 $t_i\in[0,1]$。令 $D_i=1-t_i$，则
$$
 \boxed{\begin{aligned}
 \mathbb E D_i &=m_i^2,\\
 \mathbb E F_t(i,j)&\le K_{ij}+C_{ij},\\
 -2m_i m_j(K_{ij}-C_{ij})
 &\le \operatorname{Cov}(D_i,D_j)
 \le \min\{2m_i m_j C_{ij}+C_{ij}^2+K_{ij}^2,
             \tfrac12 m_i^2m_j^2+2m_i m_j(K_{ij}+C_{ij})\}\\
 &\le 5m_i m_j K_{ij}.
 \end{aligned}}                                                       \tag{1}
$$
前两行是[镜面折叠 (2)](../sector/fold.md)只把公共幽灵点作为镜面的形式。新增的是同一份削弱的二阶控制。粗略四腿估计会出现 $K_{ij}^2$，在 $K_{ij}\gg m_i m_j$ 时损失很大。这里用[双点访问](../sector/residue/source.md)的消去方法，保留了一项四条腿都不通往幽灵点的直连质量。

三维最近邻齐次场 $h>0$，全格取自由穷竭，$\beta=\beta_\chi$。取 $M=\langle X_0\rangle_h$，$\chi=M/h=\sum_x K_{0x}$，$\xi^2=\sum_x x_1^2 K_{0x}/(2\chi)$，$Q(h)=h M\xi^3$。有限图的 $D$ 可取任一局部子列极限。对任意非空有限集合 $S$，
$$
 \boxed{\quad
 \mathbb E\left|\frac1{M^2|S|}\sum_{x\in S}D_x-1\right|^2
 \le \frac5{h M |S|}.
 \quad}                                                                \tag{2}
$$
因此若 $Q(h_j)\to\infty$，则在边长为 $\xi(h_j)$ 固定正倍数的每个盒内，相对方差为 $O(1/Q(h_j))$。即使边长 $r_j=o(\xi(h_j))$，只要 $r_j(h_j M(h_j))^{1/3}\to\infty$，仍有均方集中。不需给 $M^3/h$ 预设上界。若相反能证明在该相关长度盒上的相对方差有统一正下界，则 (2) 即推出 $Q$ 有界。这里未证这个下界，估计本身也适用于有序相。

## 折叠与三次移荷

把两份独立图的场边都接到同一个固定角零的点 $g$。把两份边叠合，对每个有编号边副本取两个方向 $\eta,\alpha$。第一份上两方向相同，第二份上两方向相反，$\eta$ 均为原方向。给每个内点的 $\alpha$ 入出半边独立配对，幽灵点上不配对。两方向都只需在内点平衡。对 $\alpha$ 披露所有通向 $g$ 的迹，包含这些迹上的 $\eta$ 方向。披露后余图无场。取[镜面折叠 (4)–(5)](../sector/fold.md)的参数 $t$、整数荷 $q$ 与正测度 $d\rho$。具体地，若内点已经披露 $l\ge1$ 对，余有 $d$ 对，其配对权按
$$
 \frac1{(d+l)!}=\frac1{d!}\int_0^1 t^d\frac{(1-t)^{l-1}}{(l-1)!}\,dt
$$
分解，$l=0$ 时取 $t=1$。披露部分在内点的 $\eta$ 散度是偶数，除以二后给余图两份共同的荷 $q$。$d\rho$ 含披露部分、上述积分及原双份配分的倒数。余图的单份无场未归一化荷积分记为 $Z_t(q)$。下文的内积在 $L^2(d\rho)$ 上取，置
$$
 Z=Z_t(q),\quad U=Z_t(q+i-j),\quad V=Z_t(q-i+j),\quad P=\sqrt{t_i t_j},
 \quad \mu=m_i m_j.
$$
点名也表示一单位整数荷。于是 $\|Z\|^2=1$，$D$ 的概率律用 $Z^2d\rho$。镜面是单个点，红正蓝负二点恰等于 $\mu$，故折叠的直连公式给出
$$
 \langle PU,Z\rangle=\langle PV,Z\rangle=G_{ij}-\mu .
$$
令 $i=j$ 得 $\mathbb E t_i=1-m_i^2$，对两式取平均并在余图用 Ginibre 得 (1) 的 $F_t$ 界。

再只在 $\eta$ 方向加 $\pm2(i-j)$ 的外荷。$\alpha$ 没有新增半边，披露和径向参数均不变。红蓝原图各加同一个二点插入，故
$$
 \|U\|^2=\|V\|^2=G_{ij}^2 .                                            \tag{3}
$$
反之，只在 $\alpha$ 方向加 $2(i-j)$，即在 $i$ 加两个正口、$j$ 加两个负口，$\eta$ 不变。总质量仍为 $G_{ij}^2$，因为红蓝加相反的二点荷。记四口都不接 $g$ 的质量为 $R$。披露后四个标记口留在余图，加入的原图荷一份为 $i-j$、另一份为 $-i+j$。每个标记口在自己点乘一个 $\sqrt t$，故
$$
 R=\langle PU,PV\rangle
 \ge 2(G_{ij}-\mu)^2-G_{ij}^2 .                                       \tag{4}
$$
最后用 $2\|P(U+V)/2\|^2-(\|PU\|^2+\|PV\|^2)/2$，第一项向 $Z$ 投影，第二项用 (3)。四口内部所有配对都已计入 $R$。

## 同一参数的两点乘积

在 $\alpha$ 方向仍有四个标号口，按顺序前两个在 $i$，后两个在 $j$，$\eta$ 不添口。四口符号给定后，质量分为三类。记全部通向 $g$ 的质量为 $a$，只有一对口在内部相连且它跨越两个标号组的质量按**指定的这一对**记为 $b$。给定的内部对必须异号，允许的各跨组选择质量相等。事实上通向 $g$ 的各段都可以单独反向，而内部段可以整段反向，均保持 $\eta$ 和配对不变。同点的两个口可交换标号。类似地记只有第一组或只有第二组的两个口在内部相连、另外两个通向 $g$ 的质量为 $c_1,c_2$。

在 $++++$ 下全部通向 $g$，红蓝分别有荷 $i+j,-i-j$，故 $a=H_{ij}^2$。在 $++--$ 下有四个跨组选择，加上 (4) 的内部直连项，
$$
 G_{ij}^2=a+4b+R .
$$
在 $+++-$ 和 $+-++$ 下，原图读数分别是 $m_i^2,m_j^2$，因而
$$
 m_i^2=a+2b+c_2,\qquad m_j^2=a+2b+c_1 .
$$
最后在 $+-+-$ 下总质量是一。四个口都留在余图的部分恰为 $\mathbb E(t_it_j)$，因为净加入的荷为零，留下四个 $\sqrt t$。于是
$$
 1=a+2b+c_1+c_2+\mathbb E(t_it_j).
$$
上述计数对 $i=j$ 也有效，组别由标号区分，允许零长度内部段。相减得精确恒等式
$$
 \boxed{\quad
 \mathbb E(D_i D_j)=a+2b=\tfrac12(H_{ij}^2+G_{ij}^2-R).
 \quad}                                                                \tag{5}
$$

由[同向场比较](../lee/partner.md)，$0\le C_{ij}\le K_{ij}$，
$G_{ij}=\mu+C_{ij}+K_{ij}$，$0\le H_{ij}=\mu+C_{ij}-K_{ij}\le\mu$。用 $a\le\mathbb E(D_i D_j)$ 得协方差下界。对 (5) 分别用 $R\ge0$ 和 (4) 即得两个上界。在 $K_{ij}\le\mu$ 时用第一个，否则用第二个，即得末行。固定 $h$ 取有限自由盒局部极限时只用 $D_i\in[0,1]$ 及自旋矩的收敛。对 (1) 求和，应用正场 Ward 等式即得 (2)。

## 与 Ising 幽灵簇比较

相同有限图改用铁磁 Ising，在 $g$ 接同样的场边。取两份独立无源随机流，以 $D_i$ 表示 $i$ 在两流之和所支撑的图中连到 $g$ 的指示，$t_i=1-D_i$。记 $m_i=\langle\sigma_i\sigma_g\rangle$、$G_{ij}=\langle\sigma_i\sigma_j\rangle$、$C_{ij}=G_{ij}-m_i m_j$。此时
$$
 \mathbb E D_i=m_i^2,\qquad
 \mathbb E F_t(i,j)= C_{ij},\qquad
 \operatorname{Cov}(D_i,D_j)
 = 2 m_i m_j C_{ij}-\operatorname{Var}(F_t(i,j)).
$$
$F_t$ 改为未删除部分的自由 Ising 二点，两端有一端被删去就置零。

确实，随机流换源给 $\Pr(i\leftrightarrow j)=G_{ij}^2$，取 $j=g$ 得第一式。再取第一流有源 $i,j$、第二流无源，将两者未归一化质量除以无源配分平方。在这对流中，$i$ 连到 $g$ 的质量为 $m_i m_j$，因为此时可切换 $i,g$，反向的确各源流已有所需连通。故未连到 $g$ 的质量为 $C_{ij}$。先披露幽灵簇及其上流量，未连通部分的边界切边全无流，余图一份有源、一份无源，故所得正是 $\mathbb E F_t(i,j)$。换源均可在固定总流上按红蓝副本数计数，沿确定的可用路径交换颜色。最后在两份无源流中，$i,j$ 连通的事件分成同在幽灵簇和同在余图的一簇，后者质量为 $\mathbb E F_t(i,j)^2$，即 $\mathbb E[(F_t(i,j))^2]$。展开 $G_{ij}^2$ 得末式。这说明 (1) 在圆自旋上解决了同一种裸平方项的消去，但只给常数倍上界。

在 XY 的应用中也可只给一层或一条线正权。具体地，对 $f_i\ge0$，若 $s=\sum_i f_i m_i^2>0$，(1) 与 Cauchy–Schwarz 给
$$
 \Pr(\exists i:\ f_i D_i>0)
 \ge \frac{s^2}{s^2+5\sum_{ij} f_i m_i K_{ij} m_j f_j}.
$$
左侧正是至少一条被披露的幽灵迹访问支撑的概率。该估计对场只加在支撑以外的情形也成立，无须取均匀场或假定两位置的访问正相关。
