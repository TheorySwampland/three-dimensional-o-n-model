# 零场自由盒的一项齐次均场扰动

取三维最近邻、$N\ge4$ 的单位球面铁磁模型，固定 $\beta>0$，假设最大平移不变态磁化 $m_*=0$。记 $\pi$ 为[唯一平移不变态](../continuity/sphere.md)，$m(h)$ 为同温度齐次正场 $h$ 的无限体积磁化。自由盒 $Q_L=[-L,L]^3$ 的体积为 $V$，总自旋为 $M$，$C_{xy}=s_x\cdot s_y$。在真正零场自由盒的指数上只加
$$
                         \frac{t}{2V}|M|^2 .                          \tag{1}
$$
即所有异点对等量增键 $t/V$，对角常数不影响概率。以下常数与 $L$ 无关。

## 定理

若普通自由盒中心有局部极限 $\eta\ne\pi$，则可取
$$
 \frac{m(a_L)}{a_L}=\frac{L}{C_0\log L},\qquad
        c(\log L/L)^2\le a_L=o(\log L/L).                              \tag{2}
$$
这里 $C_0$ 是固定充分大的常数。沿该列半径，有以下两项结论。

* 存在 $0<t_L^*\le C\log L/L$，使 (1) 的扰动自由盒在精确中心局部趋于 $\pi$。同时
$$
              \int_0^{t_L^*}\frac{\langle |M|\rangle_t}{V}\,dt
                   \le C a_L .                                       \tag{3}
$$
* 任给固定有限内区 $A$，有固定的有限最近邻削弱 $J_{xy}=\beta p_xp_y$，$p\in(0,1]^{\mathbb Z^3}$ 在 $A$ 的一阶邻域内及另一个有限集外恒为一，以及一条固定最近邻边 $ij$，$i,j\notin A$。在此削弱的自由盒上再作 (1)，有 $t\in(0,t_L^*)$ 和点对 $x,y$ 满足
$$
 \boxed{\begin{gathered}
  \min\{|x-y|_\infty,\operatorname{dist}_\infty(\{x,y\},\{i,j\})\}
                             \ge c' a_L^{-1/3},\\
  \operatorname{Cov}_{p,t}(C_{ij},C_{xy})
                      \le -\frac{c''}{L^2\log L} .
 \end{gathered}}                                                     \tag{4}
$$
因此在这张图上有两条互不相交、均有严格正强度的真键出现负协方差。全图只用了原格点，总新增耦合度每点 $O(\log L/L)$，单对新增耦合 $O(\log L/L^4)$。取 $x,y$ 时甚至可要求二者在任意预先指定、大小为 $o(1/a_L)$ 的禁区以外。

这里保持内部旋转对称性，远处观测是总自旋的二次型。与[远处的高阶磁矩和附加公共点](../lee/mass.md#单一阶矩的反向变化)相比，代价是在整个盒内作同一个齐次小改动。与[共端点星边](spoke.md)相比，本页的负协方差发生在两条相距趋于无穷的实键上。本页未排除 (4)。

## 正场的选择

由[零场可逼近态的交叉行和 (12)](../embedding/association/damping.md#任意零场可逼近态的交叉行和)，所假设的异常迫使所有充分小的 $h>0$ 都有 $m(h)\ge c\sqrt h$。正场的平移不变态唯一，故 $m(h)$ 在正轴连续。$m(h)/h$ 在正轴不增，这由[三点半正定核](../embedding/association/response.md)取整图同场方向在周期图上证明，再送周期趋于无穷。它在零点发散，在无穷远趋零，故 (2) 第一式有解，任一选择都趋零。平方根下界及 $m(h)\to0$ 给出 (2) 后半。

记原强度的 $h$ 场自由盒为 $\mu_{L,h}$。以下省写 $a=a_L$。由[按参考态磁化确定的去边条件 (7)](../embedding/association/damping.md#按无限体积磁化确定自由盒的场)，凡 $h\ge a$ 且 $h\to0$，$\mu_{L,h}$ 在中心局部趋于 $\pi$。还有
$$
 d:=\frac1V\sum_{x\in Q_L}\mu_{L,a}(X_x)\ \ge\ c_1 m(a)>0 .            \tag{5}
$$
这里 $X$ 为第一轴。说明所需相对精度。对所有 $x\in Q_{\lfloor L/4\rfloor}$，在上述去边证明中仍在原 $Q_L$ 的外侧锁定并在内侧补偿。旧无限体积横向核从 $x$ 到壳层的距离至少 $L/2$。取锁定场 $L^{12}$，该文 (8)–(9) 及其锁定误差给出
$$
 |\mu_{L,a}(X_x)-m(a)|\le
 C L^{13}\sqrt{m(a)/a}\,
    \exp\left[-\frac L{32}\min\left(1,\frac{a}{6\beta m(a)}\right)\right]
           +C L^{-4}\le C L^{-4}
$$
只须 $C_0$ 足够大。由 (2) 和 $m(a)\ge c\sqrt a$，这是 $o(m(a))$。其余点均值非负，得 (5)。

## 按压强选终点

在无削弱的原自由盒中定义
$$
 P(h)=V^{-1}\log\langle e^{h X_M}\rangle_0,\qquad
 Q(t)=V^{-1}\log\langle e^{t|M|^2/(2V)}\rangle_0 ,
 \qquad X_M=\sum_x X_x .
$$
于是 $d=P'(a)$，$0\le P(a)\le a d$。取
$$
                    t_0=32a/d\le C\log L/L .
$$
对 $0<t\le t_0$，用一个 $N$ 维高斯变量线性化 (1)，可得
$$
 e^{V Q(t)}
 =c_N (V/t)^{N/2}\int_0^\infty h^{N-1}
           e^{V[P(h)-h^2/(2t)]}\,dh .                                 \tag{6}
$$
因此 (1) 的自旋律是各 $\mu_{L,h}$ 整体旋转平均后的混合，混合密度由 (6) 的被积量归一化得到。

在 $2a\le h\le3a$ 上，凸性给 $P(h)\ge P(a)+a d$，而 $h^2/(2t_0)\le9a d/64$。由 (2)、(5)，$V a d\ge c(\log L)^3$，故 (6) 给
$Q(t_0)>P(a)+a d/2$。确实仅取这个区间时，积分的额外因子至少为 $c_N'(Va d)^{N/2}$。选取
$$
              0<t_L^*<t_0,\qquad Q(t_L^*)=P(a)+a d/2 .                \tag{7}
$$
在此处的混合律中 $h\le a$ 的质量至多 $e^{-Va d/2}$，因为该区间原高斯质量至多一。$h\ge4t_0$ 时，由 $P(h)\le h$，指数至多 $-V h^2/(4t_L^*)$，这部分质量也趋零。事实上可以保留一半负指数积分，另一半给 $e^{-2Vt_0}$，且 $t_0\ge32a$。故混合集中在 $[a,4t_0]$。前节的局部收敛对这一区间一致，否则可选出一列违例。$\pi$ 内部不变，所以 (1) 在 (7) 选择的终点有同一局部极限。

最后 $2Q'(t)=\langle |M|^2\rangle_t/V^2$。由 (7) 和 Cauchy，
$$
 \int_0^{t_L^*}\langle |M|\rangle_t\,dt/V
      \le\sqrt{2t_0 Q(t_L^*)}\le\sqrt{96}\,a .
$$
这说明按压强提前停止的作用。只知终点的局部极限，还得不到这个积分界。

## 挑出两条远隔的键

按[有限削弱的选取](spoke.md#选取有限削弱)，选定 $p,i,j$ 使
$\eta_p(C_{ij})-\pi_p(C_{ij})>0$。任一 $t$ 下加入这个局部改动只需按有界且有正下界的固定权重加权。故 (3) 在削弱后仍成立，常数容许依赖 $p$，且两端局部极限分别为 $\eta_p,\pi_p$。令
$D_{xy}(t)=\operatorname{Cov}_{p,t}(C_{ij},C_{xy})$。充分大时有
$$
 \frac1{2V}\int_0^{t_L^*}\sum_{x,y} D_{xy}(t)\,dt\le-\epsilon         \tag{8}
$$
其中 $\epsilon>0$ 固定，求和有序。确实左边就是两端的 $C_{ij}$ 之差。

先把 $x$ 或 $y$ 落在任一给定集合 $E$ 的项去掉。对固定 $x$ 有
$$
        \left|\sum_y D_{xy}(t)\right|
         =|\operatorname{Cov}_{p,t}(C_{ij},s_x\cdot M)|
         \le 2\langle |M|\rangle_{p,t}.
$$
两次相减的重合项用 $|D_{xy}|\le1$。故 (8) 中损失至多
$C_p|E|a+C |E|^2 t_0/V$。在 $|E|=O(1/a)$ 时第二项为 $o(1)$，由 (2) 和 $t_0\le C\log L/L$ 直接得到。

再去掉剩余点对中 $|x-y|_\infty<R$ 的项，假设 $E$ 已含 $i,j$。用[两窗能量比较 (2)](../os/vector/energy.md#两轴与能量)，
$$
 |D_{xy}(t)|\le C\sum_{z\in\{i,j\}}(K_{zx}+K_{zy}),\qquad
 K_{zx}=\langle Y_zY_x\rangle_{p,t}\ge0 .
$$
这里没有场，故 $\sum_x K_{zx}=\langle s_z\cdot M\rangle_{p,t}/N\le\langle |M|\rangle_{p,t}/N$。每个点至多配 $C R^3$ 个近点，代入 (3) 后这部分总损失至多 $C_p R^3 a$。

取 $R=c'a^{-1/3}$，$E$ 包含 $i,j$ 的半径 $R$ 邻域及指定禁区。只要 $c'>0$ 足够小，两次损失合计小于 $\epsilon/2$。剩下至多 $V^2$ 项，积分长至多 $C\log L/L$。取其中某时的一个有序对即得 (4)。
