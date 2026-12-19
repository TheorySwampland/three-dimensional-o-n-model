# 任意集中在中段的补偿场

取三维临界最近邻 XY。令 $B_R=[-4R,4R]^2\cap\mathbb Z^2$，$L=2R+2$，$T=\mathcal T_R$ 是自由侧壁、两固定端的角曲率，且为纪录，即 $\mathcal T_j\le T$ 对 $1\le j\le R$。去掉端面后用第一层和末层上强度 $\beta_\chi$ 的场 $u,v$ 表示端面。令
$$
 n=2\lfloor R/2\rfloor,\quad a=\lfloor (L-n)/2\rfloor,\qquad
 I=[a,a+n]\times B_R .
$$
用 $\mathsf T_J(u,w)=u^\mathsf T K_{u+w,J}w$ 表示两组非负源的相对角曲率，$K_{b,J}(x,y)=\langle\sin\theta_x\sin\theta_y\rangle_{b,J}$。普通边可任意减弱到 $0\le J\le\beta_\chi$。写 $\rho(h)=h^2\sum_x x_1^2 K_h(0,x)/2$，此处 $K_h$ 在未减弱的全格自由极限齐次纵场 $h>0$ 下计算。

## 总量估计

对任意支撑在 $I$ 中的 $w\ge0$，任意 $h>0$，所有充分大的纪录半径有
$$
 \boxed{\quad
 \mathsf T_J(u,w)+\mathsf T_J(v,w)
 \le
 \frac{C T}{1+\log_+^2(T/(R\rho(h)))}
 \left(1+\frac{\sum_{i\in I}w_i}{hR^3}\right).
 \quad}                                                               \tag{1}
$$
常数只依赖模型。允许把 $hR^3$ 的全部质量放在一处。证明只在增边后用固定立方体比较，不需要横向周期化，也不假设 $K_{b,J}$ 对普通边单调。

## 两次缩小固定盒

记 $Q_r=[-r,r]^3\cap\mathbb Z^3$。设 $\Lambda$ 为有限盒，外邻居全固定在同一硬标签上，普通边强度 $\beta_\chi$，等效硬场为 $b$。给软场 $d\ge0$，记
$$
 U_{\Lambda,d}(i)=(K_{b+d} b)_i
     =m_i(b+d)-(K_{b+d} d)_i,\qquad m_i=\langle\cos\theta_i\rangle .
$$
这里用了 Ward 等式。$U$ 随软场增加而下降，由第一式和[横向核比较](../lee/response.md)。在保持软场不变时，增加硬场只会增大 $U$，由第二式、Ginibre 和同一横向核比较。特别地，若把盒缩小到包含 $i$ 的子盒，并在子盒中减小软场，则 $U(i)$ 不减。严格地说，先去掉子盒外软场，再将子盒外格点的硬场增至无穷。对保留点用第二式取极限，因子盒外锁定于零角，得到所述比较。无需对内部耦合作微分。

取 $r=\lfloor R/256\rfloor$。在 $\Lambda=Q_{32r}$ 上加 $d=h\mathbf1_{Q_{8r}}$。对每个 $i\in Q_r$ 和每个 $y\in Q_r$，以 $i-y$ 为新中心，缩到 $(i-y)+Q_{4r}$，软场减到 $h\mathbf1_{(i-y)+Q_r}$。两个包含关系均成立。故
$$
 U_{\Lambda,d}(i)\le U_{Q_{4r},h\mathbf1_{Q_r}}(y).
$$
右边对 $y$ 求平均，乘 $h$ 后的总和恰是硬端与该软块的曲率。由[混合扭角 (1)](arm.md)，
$$
 \sup_{i\in Q_r} U_{\Lambda,d}(i)
 \le\frac{C T}{hR^3[1+\log_+^2(T/(R\rho(h)))]}.                         \tag{2}
$$
这里及以下用到 $z/(1+\log_+^2 z)$ 不减、$\mathcal T_r\le T$。对 $\Lambda,d$ 自身以 $8r$ 代入同一估计，也有
$$
 \mathsf T_{\beta_\chi}(b,d)
 \le\frac{C T}{1+\log_+^2(T/(R\rho(h)))} .
$$

对任意支撑在 $Q_r$ 的 $w$，先用[相位单调性](../lee/phase/rayleigh.md)把同一软标签增加 $d$，再用 $U$ 对软场的反向单调性，
$$
 \mathsf T_{\beta_\chi}(b,w)
 \le (w+d)^\mathsf T U_{\Lambda,w+d}
 \le \mathsf T_{\beta_\chi}(b,d)+w^\mathsf T U_{\Lambda,d}.
$$
代入 (2) 即得单盒结论。这里若直接去掉 $d$，就只得到固定边界磁化，失去 $1/(hR^3)$ 这一因子。

最后把 $I$ 分成有界多个片，每片在以其内一点为中心的半径 $r$ 盒中。由横向核随场下降可分片取和作上界。对每片，先补齐缺边至原参数和半径 $32r$ 盒，再将该盒外所有点锁到所取硬标签。两端标签分别处理，另一端不在相应的两源读数中。所取硬源全在大盒外，故相位单调性使每片可用上面的单盒结论。求和即得 (1)。

## 用一个端点标记时的推论

取 $R\rho(h)\le c_0T$，$c_0$ 固定得足够小。允许只在 $I$ 内任意指定边减量 $0\le\Delta_e\le\beta_\chi$。写 $W$ 为 $Q_{\lfloor R/8\rfloor}$ 外固定时的中心磁化。若
$$
 \sum_{e\subset I}\Delta_e\le hR^3/(2W),                               \tag{3}
$$
则减弱后再将 $I$ 两端锁定，得到的零场短柱曲率至少 $T/2$。事实上取
$w_i=W\sum_{j:ij\subset I}\Delta_{ij}$。由 (1)，沿 $J=\beta_\chi-s\Delta$，$0\le s\le1$，有 $\mathsf T_J(u,w)\le T/4$。令 $F(s)=u^\mathsf T K_{u+v+w,J}v$。新增场接到 $v$ 给 $F(0)\ge3T/4$。由[标记一步 (4)](mark.md)，
$$
 -F'(s)\le w^\mathsf T K_{u+v+w,J}u\le T/4 .
$$
去掉 $w$ 后横向核增加，再锁定即可。若沿时间重复减弱，按[中段补偿 (2)](shield.md)的两个场选择，记
$$
 N=\max\{1,\sup_{1\le R^3 hM(h)\le\max(1,T^3)}Q(h)\},\qquad
 Q(h)^2=\rho(h)^3/(hM(h)).
$$
当 $T/N$ 足够大时，每步的**总减量**可达 $c(T/N)^{7/3}(1+\log^2(T/N))^{1/6}$，这是将该页逐边上限放大 $R^2$ 后改用总量，故也能用于分散的完全删边。此处临界性用于该页估算 $h/W$ 的临界红外界和零剩余刚度。式 (1) 本身在一般固定铁磁参数下也成立，常数可依赖参数。
