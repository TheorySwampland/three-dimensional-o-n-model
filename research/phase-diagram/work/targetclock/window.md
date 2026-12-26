# 四分量真实改键的时间尺度

研究推导，待复核。三维最近邻四分量铁磁球面，采用[三访中点切口](middle.md)的规范。所有二点均在实际变动后的图上取值，不另加 Wick 假设。下文温差用逆温度。

## 一只观测盒内的温度窗口

在 $\beta_*$ 的偶周期极限记
$$
      g_l=G_{0,l e_1},\quad X_l=\sum_{x\in Q_l}G_{0x},\quad
      b_l^2=\langle z_0^2\bar z_{l e_1}^2\rangle,\qquad
               d_l=b_l/g_l,\qquad m_l=l^3 b_l .
$$
固定 $3/2<\rho<3$，取与[真桥小盒占时](../../../ising-to-o-n/work/non-gaussianity/onset/visit.md#远处小盒)相同的几何及纪录参数。即 $R,s,t$ 为二进合格距离，$s,t\le R$，合格指 $b_j\le C_*(l/j)^\rho b_l$ 于 $1\le j\le l$。两端 $x,y$ 距边长可比于 $t$ 的格盒 $D$ 内每点均为 $\asymp R$，彼此相距 $\asymp s$，亦可重合，此时 $b_s=d_s=1$。

置 $v=\mathbf1_D$。任取 $|\delta_i|\le\delta$，在 $D$ 外置零，改动实际键强为
$$
             \frac{\beta_*}{\sqrt{(1-\delta_i)(1-\delta_j)}} .
$$
以 $M_{xy}^\delta=\int T_D\,d\mu_{xy}^{q}$ 记新表 $q_i=(1-\delta_i)^{-1}$ 上的未归一一访，$G^\delta$ 用同一表。端点在盒外，故 $G^\delta_{xy}$ 即真实单位自旋的复二点。若
$$
        \delta\le c\min\left\{\frac1{\sqrt{m_t X_t}},
                                 \frac{d_R}{m_t\sqrt{d_s}}\right\},
                    \qquad 0\le\delta\le1/2 ,
$$
则
$$
  \boxed{\begin{aligned}
      M^\delta_{xy}&\asymp M^0_{xy}\asymp t^3 b_R^2/d_s,\\
      |G^\delta_{xy}-G^0_{xy}|&\lesssim
             \delta\, t^3 b_R^2/d_s
             \asymp \delta\,G^0_{xy} m_t\,\frac{b_R^2}{b_s b_t}.
  \end{aligned}}                                                     \tag{1}
$$
在 $s=t=R$ 时允许 $\delta\le c/\sqrt{m_R X_R}$，在整个窗口二点相对误差至多 $C\sqrt{d_R}$。当 $d_R$ 小时可比只据 $X_R$ 选取的温差 $1/X_R$ 放大 $d_R^{-1/2}$ 倍。第一行是按真实时间读的标记量，并未得到 $G^\delta-G^0$ 的正下界。

确实，未改图的第一行由[一访式 (1)](../../../ising-to-o-n/work/non-gaussianity/onset/visit.md#远处小盒)及端点质量 $G^0_{xy}\asymp b_s/d_s$ 得。取[行和比较 (3)](middle.md#实际星形调温)的 $L,E,B$。由[弱腿时间矩 (1)](../../../ising-to-o-n/work/non-gaussianity/twoplane/weak.md#任意有限分量原图上一根弱腿的时间矩)在 $i\in D$ 作一端、另一端求和，$L(0)\lesssim X_t m_t$。对 $j\in D$，
$$
        M_{xj}^0=\tfrac12\sum_{i\in D}
                 \langle z_i^2\bar z_x\bar z_j\rangle
                     \lesssim g_R m_t
$$
由[远近端 (3)](../../../ising-to-o-n/work/non-gaussianity/twoplane/regular.md#结论)在 $1\vee|i-j|_\infty$ 分壳，内端的包络至多 $C b_t(t/l)^\rho$，$\rho<3$ 可和。若 $l$ 略超过 $R$，可按固定大二进倍率放大合格 $R$，用[纪录倍率比较](../../../ising-to-o-n/work/non-gaussianity/twoplane/envelope.md#二荷纪录处的普通轴值)。于是 $E_x(0)\lesssim g_R m_t$，$B_y(0)\lesssim t^3 g_R m_t$。沿直线从零到给定 $\delta_i$，由该行和比较
$$
     |\sqrt{M^\delta_{xy}}-\sqrt{M^0_{xy}}|
                            \lesssim\delta t^{3/2}g_R m_t .
$$
取小常数使右侧小于初值的一半，积分[普通二点式 (2)](middle.md#实际星形调温)即得 (1)。以上先在固定几何上取充分大周期，输入仅须初态的有限个格点量。改动有限条边及一访均是有界局部插入，故可以再送体积。

## 真实周期磁化率

任意偶周期上记
$$
      S=\sum_jG_{ij},\qquad
      \ell=S^{-1}\sum_j\int T_{\rm 全}\,d\mu_{ij},\qquad
          \lambda=S\ell,\qquad d=\ell/S
$$
所有实际半径在这里取一，与前节的 $d_R$ 分开。沿均匀逆温度变化，有
$$
  \boxed{\quad
       |\partial_\beta\lambda^{-1/2}|\le C,\qquad
                          |\partial_\beta S|\le C\lambda .
       \quad}                                                       \tag{2}
$$
常数在正紧温区内一致。由于 $G_{ii}=1/2$，对角的单点时间质量为固定正常数，$\lambda$ 一致离零。用[三访式 (1) 及行和式 (3)](middle.md)，在任一温度将全体 $q_i$ 同时按 $(1-s)^{-1}$ 放大，$S$ 变成 $(1-s)^{-1}S(\beta/(1-s))$，$\lambda$ 则变成 $(1-s)^{-2}\lambda(\beta/(1-s))$，因为同点一访有四根实际腿。故 $|2\lambda+\beta\partial_\beta\lambda|\le4\sqrt6\lambda^{3/2}$，$|S+\beta\partial_\beta S|\le3\lambda$。最后 $S\lesssim \lambda$ 由两端中至少一个被访问及[命中后的时间律](../../../ising-to-o-n/work/non-gaussianity/traceaxis/slope.md#同一点的时间分布)得证。$d\lesssim1$ 由[同号核 (1)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#一访的矩阵)对终端取共同均匀窗，按平移不变求和。

因此温差 $\Delta\le c/\sqrt{S\ell}$ 时，整个区间内的 $\lambda,S,\ell,d$ 都与起点值相当，$S$ 的相对变化至多 $C\Delta\ell\le C'\sqrt d$。只用 $S^{-1}$ 的连续模没有给出这段上的 $\ell$ 比较。这里的 $\ell$ 是按普通真桥读的总时间，其与[场腿平均步数](../disorder/duration.md)同阶，亦可直接由一访式及零场 $h$ 的首项看出。正负温差均允许。
