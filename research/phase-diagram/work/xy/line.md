# 单臂源与真空在稀疏振幅记录上的等价

研究推导，待复核。三维零场最近邻 XY，$\beta_\chi\le\beta\le\beta_c$，取自由态。记录 $t_v=X_v^2$，$\mu$ 是真空在振幅上的律，$\eta_o^X,\eta_o^Y$ 是[单轴振幅上的两种单源](../../../ising-to-o-n/work/xy-threshold/dormant/axis.md)。它们在全格上两两互奇。本文只观察指定位置集 $D\subseteq\mathbb Z^3$，可以无限，不给记录附加任何噪声。记 $A(v-o)$ 为从 $o$ 出发的普通单臂访问 $v$ 的概率，用 $H(P\mid Q)$ 表示相对熵。

## 结论

对 $\mu,\eta_o^X,\eta_o^Y$ 中任意两律 $P,Q$，有
$$
 \boxed{\qquad
     H(P_D\mid Q_D)+H(Q_D\mid P_D)
                       \le C_\beta\sum_{v\in D} A(v-o) .
 \qquad}                                                           \tag{1}
$$
因此若右边有限，三种记录律互相绝对连续，且跳过半径趋大的内窗时，它们在剩余全部记录上的总变差距离趋零。

若 $\beta_\chi\le\beta<\beta_c$，任意有限根集、任意有限条固定宽度的直管都满足这一结论。事实上 $A(x)\le G(x)\le g(|x|_\infty)$，其中 $G$ 是点积，$g(r)=G(r e_1)$。由[内壳求和](../../../ising-to-o-n/work/os/temperature.md#结论)有 $\sum_r g(r)<\infty$。对任意一条直线及其固定宽度邻域，每个二进壳中格点数至多 $C 2^k$，常数与直线的位置和方向无关。因而右侧可和，任一有限根处的单源记录均与真空等价。这里未把 (1) 右侧改成平方和。特别地，证明不处理整个面上的记录。

## 有限窗的对数密度

先取有限图。除真空外，用 $X_oX_b$ 或 $Y_oY_b$ 插入并归一，取 $o,b$ 连通，包含 $o=b$。任意有限振幅窗的这三律在开立方内相对先验乘积
$$
                   \prod_{v\in D}\frac{dt_v}{\pi\sqrt{t_v(1-t_v)}}
$$
都有正密度。任一密度 $f$ 满足
$$
             |\partial_{t_v}\log f|\le C_\beta/[t_v(1-t_v)] .       \tag{2}
$$
常数不依赖端点、窗或图大小，只用度和耦合上界。

给定全部振幅，两种符号为独立的零场铁磁 Ising。先看第一色，记 $a=\sqrt{t_v}$，$a_w=\sqrt{t_w}$，在 $v$ 有 $m\in\{0,1,2\}$ 条第一色外腿。把触及 $v$ 的边权按双曲余弦和双曲正切展开，先对 $v$ 的符号求和。保留 $a$ 的因子是非负线性组合
$$
       a^m\prod_{w\sim v}\cosh(J_{vw}a a_w)
                    \prod_{w\in B}\tanh(J_{vw}a a_w),
       \qquad |B|+m\text{ 偶},\quad B\subseteq\{w:w\sim v\}.
$$
系数是删去 $v$ 后的 Ising 自旋乘积未归一矩与其它振幅因子的乘积，均非负。对 $a$ 取对数尺度导数，每一项的相对导数至多 $2+\sum_{w\sim v}(J_{vw}+1)$，因为 $s(\log\tanh s)'\le1$。第二色把 $a$ 换为 $\sqrt{1-t_v}$，同样估计。相乘并积分掉窗外振幅即得 (2)。

## 序与单点边缘

给定振幅后，第一色插入相对于真空的归一密度随各 $t_v$ 不减，第二色的不增，由符号 GKS。真空振幅满足 FKG，故有限图上按 $t$ 的坐标序有 $\eta_{ob}^Y\preceq\mu\preceq\eta_{ob}^X$。任取其中一对，下称 $P\succeq Q$。取 $D$ 上的保序耦合 $t'\ge t$，两边缘为 $P_D,Q_D$。令 $L=\log(dP_D/dQ_D)$。由 (2)，
$$
 \begin{aligned}
 H(P_D\mid Q_D)+H(Q_D\mid P_D)
 &=\mathbb E[L(t')-L(t)]\\
 &\le 2 C_\beta\sum_{v\in D}
      \big[\mathbb E_P \log\tfrac{t_v}{1-t_v}
                          -\mathbb E_Q\log\tfrac{t_v}{1-t_v}\big].
 \end{aligned}                                                       \tag{3}
$$
这里用的是确定性的逐坐标差分上界。它允许靠近端点时导数无界，因为对数坐标差在保序耦合下的绝对均值只用两份单点边缘。对数密度本身的可积性也直接由 (2) 对固定内点积分和下面的边缘公式给出。

在有限图上，真空单点律为上述先验 $\rho$，另两份单点律恰为
$$
       \left[1\pm A_{ob}(v)(2t-1)\right]d\rho(t),\qquad
       A_{ob}(v)=\frac{\langle z_v^2\bar z_o\bar z_b\rangle}
                            {\langle z_o\bar z_b\rangle},
       \qquad z_j=e^{\mathrm i\theta_j}.                            \tag{4}
$$
正号对应 $X$。确实在 $X_oX_b$ 或 $Y_oY_b$ 插入下，转动对称只允许 $\theta_v$ 的零次与二次谐波，二次余弦矩正是 $\pm A_{ob}(v)/2$。这也给出 $0\le A_{ob}(v)\le1$。故 (3) 每项至多为
$$
             2 A_{ob}(v)
                \int_0^1(2t-1)\log\frac{t}{1-t}\,d\rho(t),
$$
积分为有限常数。

固定 $D$ 先自由扩盒，再送 $b$ 至无穷。由[一荷极限](../../../ising-to-o-n/work/xy-threshold/fusion.md#两次极限)，(4) 中 $A_{ob}(v)\to A(v-o)$。由相对熵的弱下半连续性得有限 $D$ 的 (1)。对任意 $D$，沿有限子集耗尽，熵为递增极限，即得所述结论。
