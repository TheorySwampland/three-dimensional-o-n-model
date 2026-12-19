# 删点增压的三角界与切缝的非均匀测试

在[内区真空比较](integrate.md)中保留[删迹余图的增压](../lee/erasure.md)，可将真空的整体平方泡图代价换成**仅在开迹所经点求和**的三角图。这里给出一个不含真空体积项的充分条件，及其对全部边和单缝的两种应用。

## 结论

取 $L=2R+2$，$B_R=[-4R,4R]^2\cap\mathbb Z^2$，$D=[-L,R+L]\times B_R$，$I=[0,R]\times B_R$。同[主文](proof.md)，横截面自由，时间方向的传递核在每端含本层作用的一半。允许每类边取时间平移不变的 $0<J_e\le\beta_\chi$。$\mathscr E$ 为一层的横边和通往下一层的时间边。$E_p$ 为这一背景的相对能量，$T=\mathcal T_R$ 始终取未减弱的原临界模型。记 $\ell_e(p)$ 为[平稳贯穿差迹](../lee/density.md)在该类边的每步平均副本数。

在 $D$ 上取临界全格核 $K_{ij}=G(i-j)$，$G(x)=\langle s_0\cdot s_x\rangle_{\beta_\chi,\mathrm{free}}$。本篇 $K$ 只记协方差核。取正的横截面权 $w$，沿时间复制，亦记 $w$ 为对角矩阵。相邻点的权比在 $[1/2,2]$ 内，边权 $v_{ij}=\max(w_i,w_j)$。定义
$$
 M(w)=\max_{i\in D}\sum_{j\in D}K_{ij}w_j,\qquad
 D_z(w)=[K w K w K]_{zz}.
$$
有绝对常数 $\epsilon>0,C<\infty$，使得
$$
 \begin{split}
 &M(w)\le\epsilon,\qquad
 D_z(w)\le\epsilon w_z\quad(z\in D)\\
 &\hspace{8mm}\Longrightarrow\quad
 \boxed{\quad R\sum_{e\in\mathscr E}v_e\ell_e(p)
       \le C(p+T+R E_p),\qquad p\ge1.\quad}
 \end{split}                                                            \tag{1}
$$
常数对 $R,p,J,w$ 一致。可只减弱选定的边。在 $0\le-\frac d{dt}\log J_e(t)\le v_e$ 的任意分段光滑路径上，[逐边变分界 (2)](../lee/density.md) 的 $0\le-\partial_{\log J_e} E_p\le\ell_e(p)$ 给
$$
 p+T+R E_p(t)\le e^{Ct}(p+T+R E_p(0)).                                  \tag{2}
$$

写 $X_s=\sum_{|x|_\infty\le s}G(x)$，以下 $s$ 跑遍 $1\le s\le32R$ 的二进幂。取
$$
 U_R=X_{32R}+\sum_s\frac{X_s^3}{s^3},\qquad
 A_R=\max\left\{1,\max_s\frac{X_s}{s^{3/2}}\right\}.
$$
从原临界模型出发，假如 $P\asymp T$ 且 $R E_P\le C_0 P$，就可同时将全部边乘 $e^{-u/U_R}$，将任意一条横向直缝上穿缝的边再乘 $e^{-v/(\sqrt R\,A_R^3)}$，得到
$$
 \boxed{\qquad
 \sup_{0\le u,v\le a}\ \max_{1\le p\le P} R E_p(u,v)/p\le C_a
 \qquad(a<\infty).\qquad}                                               \tag{3}
$$
这是逐尺度结论，无须假设 $A_R$ 有界。振幅可与[整体真空界](integrate.md)逐项取优。若 $A_R=O(1)$，则两种允许幅度至少分别为 $c R^{-3/2}$ 与 $c R^{-1/2}$。例如在 $G(x)\asymp (1+|x|_\infty)^{-3/2}$ 的条件情形，整体真空界对两者分别给出
$$
 R^{-3/2}\min(1,\sqrt{T/\log(2R)}),\qquad
 R^{-1/2}\min(1,\sqrt{T/R})
$$
的量级。新估计消去了这两个由平方泡图带来的因子。临界两点函数的这个幂律并未作为输入断言。

## 有限真空删点

在 $D$ 的自由柱中，两端层内边计半，取两个副本。仅对 $i,j\in I$ 间的最近邻边，置 $H_{ij}=J_{ij}v_{ij}$，其余项为零。写
$$
 F=\exp\left(\sum_{ij} H_{ij}s_i\cdot s'_j\right).
$$
两份独立真空下 $\log\mathbb E F$ 记为 $\Pi_D$。在两份中同时删去 $W\subset D$，即删去与 $W$ 相邻接的全部普通边及跨副本边，所余增压记为 $\Pi_{D\setminus W}$。将证在 $M=M(w)$ 足够小时有
$$
 0\le\Pi_D-\Pi_{D\setminus W}
 \le C\sum_{z\in W}\big(D_z(w)+M w_z\big).                              \tag{4}
$$

允许普通边和跨副本边分别减弱到任意非负值，两个副本内的普通耦合仍相同，当前跨副本矩阵记为 $0\le H'\le H$，逐项比较。再将 $H'$ 整体乘以 $u\in[0,1]$，记双图点积矩阵为 $C(u)$，
$$
 B=\begin{pmatrix}0&H'\\(H')^t&0\end{pmatrix}.
$$
[能量协方差 (4)](finite.md) 的第一重上界适用于双图任意四点，给出逐项不等式
$$
 0\le C'(u)\le \tfrac12 C(u) B C(u),\qquad
 C(0)\le \operatorname{diag}(K,K).
$$
因此
$$
 C(1)-C(0)\le\sum_{k\ge1}2^{-k}C(0)(B C(0))^k .                         \tag{5}
$$
右侧加 $C(0)$ 并给 $k$ 阶项乘 $u^k$，就是相同初值下矩阵微分方程的等号解。比较可将正部差取最大元，用非负矩阵乘积的单调性和有界集上的 Lipschitz 性，再用 Gronwall。级数收敛见下。

令 $Q_k=K(wK)^k$。每一项的非零块逐项至多 $C_*^k Q_k$。事实上每次 $H'$ 跳跃均至邻点，跳出 $i$ 的总权至多 $Cw_i$，将跳后紧接的全格 $G$ 的起点移回 $i$ 只损失常数，由[有界荷移位 (3)](../embedding/energy.md)。常数只用全格 $\beta_\chi$。矩阵 $S=w^{1/2}Kw^{1/2}$ 半正定，其范数为 $Kw$ 的谱半径，至多 $M$。对 $k\ge m\ge1$ 有
$$
 (Q_k)_{zz}\le M^{k-m}(Q_m)_{zz},\qquad
 (Q_k)_{zz'}\le\sqrt{(Q_k)_{zz}(Q_k)_{z'z'}}.
$$
这是 $Q_k=Kw^{1/2}S^{k-1}w^{1/2}K$ 的直接推论。由此当 $C_*M\le1/2$ 时级数一致收敛。

删去与 $z\in W$ 关联的一条普通边 $zz'$ 时，增压对该边耦合的导数是同副本点积的增量。式 (5) 中只有偶数阶贡献，且 $(Q_k)_{zz'}\le C(Q_k)_{zz}$ 由末端邻点移动，故导数至多 $C D_z(w)$。删去跨副本边时，导数为异副本点积，只有奇数阶贡献，至多 $C(Q_1)_{zz}\le CM$，这里用了 $G^2\le G$。跨副本边的待删强度总计至多 $C w_z$。对所有待删边沿直线积分，普通边和跨副本边的导数都非负，于是得到 (4)。

## 保留余图

在两端延长到 $-n,R+n$ 的柱体取自由端层半权，$n>L$。第一份在两端同一横向位置插入相反的 $p$ 单位荷，第二份无荷。令 $\mathcal R_n$ 为插入 $F$ 后与原带荷双份配分之比。按[删迹余图](../lee/erasure.md)的证明，在 $p,0$ 双流上取差方向的均匀配对，$O$ 为全部 $p$ 条贯穿开迹所用边副本，$W$ 为其在 $D$ 中访问的点。则
$$
 \log \mathcal R_n
 \ge -p\log 2+\mathbb E\left[
      \sum_{\substack{c\in O\\e(c)\subset I}}\log(1+v_{e(c)})
         +\Pi_{D\setminus W}\right].                                   \tag{6}
$$
确切地说，在该文偶标记单射中保留带荷新配分，不作最后一步去荷。每条迹在 $I$ 中的偶标记权至少为 $\prod_c(1+v_{e(c)})/2$，因 $v_e\le M\le1$。余图的同荷配分比由 Ginibre 至少为相应径向减弱真空的增压指数。再把全部访问点的径向参数置零，并去掉 $D$ 外普通边、令两端层内边计半，都只会减小真空增压。最后取对数用 Jensen，便得 (6)。

先固定 $R,p,J,w$，令 $n\to\infty$。带荷比收敛到夹首向量的读数，由[内区真空比较 (4)](integrate.md)
$$
 \limsup_{n\to\infty}\log\mathcal R_n\le C(T+R E_p)+\Pi_D .
$$
因此 $\Pi_D$ 与 (6) 相减后只须控制 (4)。每个访问点至少有一个开迹副本与之关联，因两端荷在 $D$ 外。由 (1) 的两项小量条件，
$$
 \Pi_D-\Pi_{D\setminus W}
 \le C\epsilon\!\!\sum_{\substack{c\in O\\ e(c)\cap D\ne\varnothing}}\! v_{e(c)} .
$$
这里沿时间延伸了 $w$。上述两个有限窗口的开迹计数期望都收敛到平稳值，由[逐边变分界](../lee/density.md)末段的双侧再生割局部逼近和单边重数的一致可积性。每类边在 $I$ 内至少有 $R$ 次，与 $D$ 相交至多有 $C R$ 次。用 $\log(1+v_e)\ge v_e/2$ 得
$$
 \tfrac12 R\sum_e v_e\ell_e(p)
 \le C(p+T+R E_p)+C\epsilon R\sum_e v_e\ell_e(p).
$$
取 $\epsilon$ 足够小吸收即得 (1)。这里保留短柱比较中的 $O(T)$ 损失，以避免在无限时间方向估计三角图的长尾。

## 选取测试权

先取常数权 $w=c/U_R$。显然 $M\le w X_{32R}$。按三角形 $z,i,j$ 的最长边的 $\ell^\infty$ 距离分壳，壳上限为 $s$，$s=1$ 包括零距离。由[自由态两尺度估计 (1)](../infrared/scale.md)，最长边的 $G$ 至多 $C X_s/s^3$，另两边构成以 $z$ 为根的树，求和至多 $X_s^2$。故
$$
 D_z(w)\le C w^2\sum_s X_s^3/s^3\le C c w .
$$

再取一条直缝，两侧横坐标分别为 $a_0,a_0+1$。对点 $z$ 记相应坐标为 $z_3$，$h(z)=1+|z_3-a_0|$。令
$$
 w_z^0=R^{-1/2}2^{1-h(z)}+R^{-1} h(z)^{-1/2},
 \qquad w=c A_R^{-3} w^0 .                                               \tag{7}
$$
第一项把测试放在缝上，第二项用于支付离缝较远的删点代价。相邻权比符合要求。写 $A=A_R$，在 $D$ 的差集上有 $G(x)\le C A(1+|x|_\infty)^{-3/2}$。沿法向求和后，每个半径 $s$ 的立方体内 $w^0$ 的和至多 $C R^{-1/2}s^2$，因为 $h\le 9R$。再按距离分壳得
$$
 \max_{i\in D}\sum_{j\in D,\ |j-i|_\infty\le s}K_{ij}w_j^0
 \le C A R^{-1/2}\sqrt s .
$$
故 $M(w^0)\le C A$。三角图同样按最长边分壳，去掉最长边后在树上从叶至根求和，每壳至多
$$
 C A s^{-3/2}\big(A R^{-1/2}\sqrt s\big)^2
 = C A^3 R^{-1}s^{-1/2}.
$$
对 $s\ge h(z)/8$ 求和至多 $C A^3 R^{-1} h(z)^{-1/2}$。对更小的 $s$，两点都在 $z$ 的 $s$ 邻域，故权至多 $C(R^{-1/2}2^{-h(z)/2}+R^{-1}h(z)^{-1/2})$。改用无权树和 $X_s^2$，得到这些壳的总贡献至多
$$
 C A^3 h(z)^{3/2}\big(R^{-1}2^{-h(z)}+R^{-2}h(z)^{-1}\big)
 \le C A^3 R^{-1}h(z)^{-1/2}.
$$
所以 $D_z(w^0)\le C A^3 w_z^0$。式 (7) 满足 (1)，且在穿缝边上 $v_e\ge c A_R^{-3}/\sqrt R$。两种测试分别用 (2)，先取 $p=P$，再用整数凸性，得 (3)。

$\beta_\chi$ 的作用在于可使用原临界的两尺度估计及[主文](proof.md)中从无界刚度得到的同阶顶荷。式 (1) 的比较本身不排除有序相。即使 $A_R$ 有界，(3) 的切缝幅度仍趋零。若只用 $X_s\lesssim s^2$，三角图甚至可给出比整体真空界更小的窗口。故尚不能据此切成独立子盒或排除临界近线性谱。
