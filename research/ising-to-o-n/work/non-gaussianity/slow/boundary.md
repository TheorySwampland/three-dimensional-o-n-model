# 从时间上指数到对齐边界的幂降

**研究推导，待复核。** 取三维最近邻球面铁磁，$2\le N\le4$，固定[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$。记 $X,Y$ 为两根标准实轴，$z=X+\mathrm iY$。$Q_L=[-L,L]^3\cap\mathbb Z^3$ 外全部自旋对齐于 $X$，记所得盒内律为 $+$。取[盒平均估计](moment.md#三维端点)的 $L_R,p$。不用磁场 Wick，允许 $R^3g_R$ 的上指数为二。

## 对齐边界

令
$$
      U_L=\langle X_0^2-Y_0^2\rangle_+,\qquad
      W_L=\langle X_0\rangle_+.
$$
则对任意 $\epsilon>0$，
$$
  \boxed{\quad
     W_{3R}^4\le U_{3R}\lesssim\sqrt{L_R/R}
                          \lesssim_\epsilon R^{-(2-p)/2+\epsilon}.
        \quad}                                                      \tag{1}
$$
关键在于只转动壳上的坐标，就能比较正边界与原态中任一内侧递增振幅事件的概率。这个比较不需要知道真实角流的临界扭角曲率。

### 一个带壳的振幅比较

取大偶周期图，分解 $A,B$ 两块，每块为一或二维，$X\in A,Y\in B$。写 $d=\dim A,\ a_i=|s_i^A|^2$。设 $v\ge0$ 支在 $Q_{2R}$ 外，$\mathbb P_X,\mathbb P_Y$ 表在零场律 $\mathbb P$ 上分别加 $v\cdot X,v\cdot Y$ 得到的概率。对支在 $Q_R$ 的非负有界递增振幅函数 $F(a)$，
$$
            \mathbb E_X F\le e^{CR}\mathbb E_Y F
                           \le e^{CR}\mathbb E F.                   \tag{2}
$$
后一式用[两个方向块的比较](../../center-plane/twoblock.md#两个有序测试)。具体地，给定 $a$ 后两块角度独立，给 $B$ 加非负同轴场时，方向配分的比值随 $a$ 递减。零场振幅有 FKG，故 $\mathbb E_Y F\le\mathbb E F$。同理在 $X$ 场时，$F$ 的均值随场逐点不减。

第一式对任意非负有界振幅函数都成立。取角度 $\phi_i$ 在 $Q_R$ 内为零，在 $Q_{2R}$ 外为 $\pi/2$，逐边差不超过 $C/R$。将 $X,Y$ 平面在每一点转 $\phi_i$，因而原来在 $X$ 场下的样本移到 $Y$ 场时场项与 $F$ 都不变。两场配分相同。换元时边作用之差为
$$
  \beta_*\sum_{ij}\left[
        (\cos(\phi_i-\phi_j)-1)(X_iX_j+Y_iY_j)
             +\sin(\phi_i-\phi_j)(X_iY_j-Y_iX_j)\right]
$$
其中正弦项的整体符号不影响估计。第一部分绝对值至多 $CR$，因只有 $O(R^3)$ 条边有角度差。第二部分在 $F$ 倾斜的 $X$ 场下均值为零，由 $Y\mapsto-Y$ 即知。对换元后的指数用 Jensen 即得 $\mathbb E_Y F\ge e^{-CR}\mathbb E_X F$，若 $F$ 零均值则直接成立。

### 由盒平均回到单点

令 $v$ 在 $Q_{2R}$ 外趋正无穷，内侧不变，$\mathbb P_X$ 在该盒内变为对齐边界。置
$$
            D=|Q_R|^{-1}\sum_{i\in Q_R}(a_i-d/N).
$$
把 (2) 用于 $(D_+)^{2R}$。再取大周期图极限，对应的 $R$ 和矩阶都已固定。由[一次阶数的二荷矩 (3)](moment.md#三维端点)，
$$
       \mathbb E_X D\le e^{C/2}\|D\|_{2R}
                                \lesssim\sqrt{L_R/R}.
$$
每个 $i\in Q_R$ 都有 $Q_{2R}\subset i+Q_{3R}$，锁住更多点在 $X$ 方向只增加 $\mathbb E_X a_i$。在有 $X$ 向边界的任一图上，绕 $X$ 的对称性给
$$
      \mathbb E_X(a_i-d/N)
                 =\frac{N-d}{N}\mathbb E_X(X_i^2-Y_i^2).
$$
故 $\mathbb E_X D\ge (N-d) U_{3R}/N$。最后给定 $X,Y$ 平面各点的振幅，角度是带同向外场的 XY，可把场端并成一枚公共固定角。对 $z_0$ 用[两份角度图的比较 (1)](angle.md#有限图)，也可先令公共角转动并用 $z_0\bar z_{\rm 公共}$，得到
$$
           |\langle z_0\rangle_+|^4
                 \le\langle z_0^2\rangle_+\langle |z_0|^2\rangle_+
                 \le U_{3R}.
$$
这证明 (1)。

## 允许任意零场铁磁外图

取任意有限零场铁磁图，假设 $Q_{4R}$ 及其全部相接边是原来的最近邻单位球面图。允许在盒外改变任意边，或在盒外各点改为任意确定半径，吸收到耦合即可。记 $\mu$ 为此图的律，$\pi$ 表原偶周期极限。对于 $i,j\in Q_R$ 及 $S\subset Q_R$，有
$$
 \boxed{\quad
 \begin{aligned}
   |\mathbb E_\mu X_iX_j-\mathbb E_\pi X_iX_j|
                                      &\le W_{3R}^2,\\
   \|{\cal L}_\mu(a_S)-{\cal L}_\pi(a_S)\|_{\rm TV}
                                      &\lesssim |S| U_{3R}.
 \end{aligned}\quad}                                                 \tag{3}
$$
这里 $\|\cdot\|_{\rm TV}$ 取有号测度总变差范数。

在两图中分别将整个外部锁在 $X$ 或 $Y$ 轴，所得正边界律为 $\mu_X,\mu_Y$，内盒相同。由[两块夹逼](../../center-plane/twoblock.md#夹逼与恢复)，$\mathbb E X_iX_j$ 的两份零场读数都介于 $\mathbb E_{\mu_X} X_iX_j$ 与 $\mathbb E_{\mu_Y} X_iX_j$ 之间。两端之差为 $\mathbb E_{\mu_X} z_i z_j$，按[钉点同号比较 (2)](../reconnect/pin.md#钉点后的同号源)至多是 $\mathbb E_{\mu_X} X_i\,\mathbb E_{\mu_X} X_j$，把外边界合成同一枚公共点即可。后两项各至多 $W_{3R}$，仍用盒包含及磁化的同轴单调性。

振幅边缘方面，给定全部 $r=a_S$，两个块角度积分后，$\mu_X$ 与 $\mu$ 在 $S$ 上的似然比逐坐标递增。事实上在锁定前先以有限场给盒外加 $X$ 场，给定全部振幅的似然比递增，再给定 $a_S$ 对其它振幅积分时由格条件保序。送场至无穷即得。同样论断适用于 $\pi$，先在大周期图证明再取极限。对 $\mu$ 记这一比为 $F(r)$。由[逐个读振幅坐标](edge.md#一点径向改动对整份振幅边缘的作用)的第一矩比较，
$$
      \mathbb E_\mu|F-1|
           \lesssim\sum_{y\in S}\operatorname{Cov}_\mu(F,a_y)
           =\sum_{y\in S}(\mathbb E_{\mu_X} a_y-d/N)
           \lesssim |S| U_{3R}.
$$
此处 $S$ 上单点条件密度相对于 Beta 先验的一致下界只用相接边的有界耦合，常数与外图无关。也可全程先在有限场使用此式，最后对全变差取下极限。对 $\pi$ 做同样比较，按三角不等式即得 (3)。

当 $p<2$ 时，(3) 可用于任意真实桥的所有前缀，直到第一次到达 $Q_{4R}$。若原始单位图中只扣去盒外顶点的实际时间，相接边中由盒外端点半径产生的削弱可以通过把内盒缩小一格来避开。也可直接在原始单位图中把这项看作外端自旋半径，先把比较盒取为 $Q_{4R-1}$ 并在所有式中略调固定倍率。该结论逐图成立，允许先对任意稀薄的历史作筛选。若 $f$ 为 $Q_R$ 内的磁窗，第一式给出的绝对误差是 $O(\|f\|_1^2 W_{3R}^2)$，还不能直接用于与 $R$ 同阶的方差一磁窗。
