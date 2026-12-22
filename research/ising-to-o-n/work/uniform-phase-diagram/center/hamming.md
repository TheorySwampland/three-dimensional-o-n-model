# 小自由能代价下整盒自旋的逐点耦合

三维最近邻单位球面铁磁，$3\le N<\infty$，$\beta$ 在正紧区间内，最大体磁化 $m_\beta=0$。记 $\pi$ 为唯一平移不变零场态，$\mu_L$ 为边长 $L$ 的零场立方环面律，$V=L^3$，取 $L\ge4$。以 $D$ 表示相对熵。以下为研究证明，待复核。

## 结论

在同一立方体上取任意自旋律 $\lambda$，置
$$
       \delta=\frac1L+\frac1V D(\lambda\Vert\mu_L),\qquad
       \theta=\frac{\alpha}{1+\alpha}=\frac1{567078},\qquad
       \kappa=\frac25\theta^2 ,
$$
其中 $\alpha$ 取自[正场幂上界 (1)](../ordering/power.md#结论)。则
$$
     \boxed{\qquad
        \inf_{\lambda,\mu_L\ \text{的耦合}}
           \frac1V\sum_i\Pr(s_i\ne s'_i)
                      \le C\delta^\kappa .
        \qquad}                                                      \tag{1}
$$
相等是指球面上的整根自旋严格相等。只比较忘掉任一坐标符号后的欧氏投影，有更好的平方距离界 $C\delta^\theta$，见 (3)。

任意确定外界或其混合、自由边界以及 $\pi$ 在盒内的边缘都有 $\delta\le C/L$，因为与周期图相比只需改边界的 $O(L^2)$ 条键。故任两份这样的律之间有整盒耦合，预期不等点比例为 $O(L^{-\kappa})$。例如在任意 $k$ 个预定位移上读出联合自旋，**各平移处总变差的平均**至多为 $C k L^{-\kappa}$，平均时对能放入盒内的平移求和再除以 $V$。允许位移随 $L$ 改变。这里没有排除不等点恰好集中于指定中心附近。

## 一　沿被略去的轴加场

略去 $T$ 轴符号，以 $z=(z_i)$ 记 $T^\perp$ 上的投影，$r_i=|T_i|$。写 $S=\sum_i T_i$。由体压强增量的幂上界以及周期图和平铺的切边差，
$$
              V^{-1}\log\mu_L e^{hS}
                       \le C(h^{1+\alpha}+1/L),\qquad 0<h\le1.       \tag{2}
$$
这里及下文只须处理 $\delta\le1$。取 $h=\delta^{1/(1+\alpha)}$，由正负两次熵不等式，$h|\lambda S|\le C V\delta$。令 $\mu_L^h$ 是加场后的环面概率，则
$$
          D(\lambda\Vert\mu_L^h)+D(\mu_L\Vert\mu_L^h)
                     \le C V\delta .
$$
对投影用数据处理，按[正场输运式 (1)](transport.md#结论)取点权 $h$，再用三角不等式，有一份投影耦合满足
$$
               \frac1V\sum_i\mathbb E |z_i-z'_i|^2
                          \le C\delta/h=C\delta^\theta .             \tag{3}
$$
撇号对应 $\mu_L$。由单点有限能量有 $\Pr(r'_i<b)\le C b$。在 $r_i'<b$ 上用 $|r_i-r'_i|\le\sqrt{2|z_i-z_i'|}$，其余用 $2|z_i-z_i'|/r_i'$。在随机均匀点上用 Hölder，再取 $b=\delta^{\theta/5}$，有
$$
     \frac1V\sum_i\mathbb E|r_i-r_i'|
       \le C\left(\delta^{\theta/4} b^{3/4}
                             +\delta^{\theta/2} b^{-1/2}\right)
       \le C\delta^{2\theta/5} .                                     \tag{4}
$$
第二项使用 $\mathbb E[\mathbf1_{\{r'_i\ge b\}}/(r'_i)^2]\le C/b$。

## 二　补齐 Ising 符号

写 $\eta_z$ 为 $\lambda$ 给定投影的符号律，$\sigma_r$ 为同一投影下环面 Gibbs 的符号律，即强度 $\beta r_i r_j$ 的零场 Ising。由相对熵链式公式及不同振幅下作用量的逐点比较，
$$
  \mathbb E D(\eta_z\Vert\sigma_{r'})
        \le D(\lambda\Vert\mu_L)+C\sum_i\mathbb E|r_i-r_i'|
        \le C V\delta^{2\theta/5} .                                   \tag{5}
$$

固定 $r'$，在符号表 $\epsilon$ 上用距离 $\sum_i r'_i|\epsilon_i-\tilde\epsilon_i|$，取任一 $1$-Lipschitz 测试 $F$，写 $S'=\sum_i r'_i\epsilon_i$。对 $t>0$ 有
$$
         \log\sigma_{r'}e^{t(F-\sigma_{r'} F)}
                         \le 3\log\sigma_{r'}e^{t S'} .              \tag{6}
$$
事实上 $S'\pm F$ 递增。由于在 $\sigma_{r'}$ 上施加 $\pm u S'$ 的倾斜后仍有 FKG，施加 $uF$ 后的律夹在这两者之间，$u\ge0$。这是把 $e^{u(F-S')}$ 和 $e^{u(F+S')}$ 分别用作递减和递增的密度比。用 $\langle\cdot\rangle_+$ 表示 $uS'$ 的倾斜，$\langle\cdot\rangle_F$ 表示 $uF$ 的倾斜。于是
$$
 \begin{aligned}
   \langle F\rangle_F-\sigma_{r'}F
       &\le\langle F+S'\rangle_+-\sigma_{r'}(F+S')
                                    +\langle S'\rangle_+\\
       &\le3\langle S'\rangle_+ ,
 \end{aligned}
$$
其中用了对称性及 $S'-F$ 递增。从零到 $t$ 积分得到 (6)。

由熵不等式及有限距离空间的一次输运对偶，给定 $z,z'$ 的两份符号可以耦合，使上述距离的均值至多
$$
       t^{-1}\left[D(\eta_z\Vert\sigma_{r'})
                             +3\log\sigma_{r'} e^{t S'}\right] .
$$
可按有限运输线性规划选首个最优基解，故选择可测。右侧的对数项在投影耦合下先用 Jensen，至多为 $\log\mu_L e^{t S}$。结合 (2)、(5)，取 $t=\delta^{2\theta/[5(1+\alpha)]}$，将代价除以 $V$ 得 $C\delta^\kappa$。把真实半径补回，(3)、(4) 及三角不等式给出整盒完整自旋的一份耦合
$$
               \frac1V\sum_i \mathbb E|s_i-s'_i|
                          \le C\delta^\kappa .                       \tag{7}
$$

## 三　使整根自旋相等

将环面图分为至多七个独立点集，每个点集依次更新一次。每步保持两份边缘概率不变。对当前点集 $I$，给定两份表各自在 $I^c$ 上的记录。周期图用自身条件核，是单点热浴的乘积。另一份样本用 $\lambda$ 自身给定外部的联合条件核，按固定次序读其中各点。每点把当前条件分布与对应周期单点律最大耦合。后者对已经更新的点无依赖，故的确生成所需乘积。

在每点先与使用第一份外部记录的周期单点律比较。相应总变差之和的均值至多为 $\sqrt{|I|D(\lambda\Vert\mu_L)/2}$，由 Pinsker、Cauchy 和条件相对熵链式公式即得。再比较两份外部下的周期单点律，其总变差至多为 $C\sum_{j\sim i}|s_j-s'_j|$，因为有界场的球面单点核对场 Lipschitz。故新更新点不等的期望个数至多为
$$
           C V\sqrt\delta+C\sum_{j\in I^c}\mathbb E|s_j-s'_j| .
$$
更新后的弦长至多为不等指标的两倍，所以从 (7) 开始，有限次更新始终维持 (7) 的量级。全部更新一次即得 (1)。

## 四　外部条件的平均影响

若 $\nu$ 是任意零场 Gibbs 态，$Q$ 为边长 $L$ 的盒，$B$ 为 $k$ 点集，则
$$
   \frac1V\sum_{x:\,x+B\subset Q}
     \mathbb E_\nu\left\|
        \nu(s_{x+B}\in\cdot\mid s_{Q^c})-\pi_{x+B}
                    \right\|_{\rm TV}\le C k L^{-\kappa}.            \tag{8}
$$
确实对每份外部条件分别与 $\pi_Q$ 用 (1)。特别将 $\nu=\pi$，在边长 $2R$ 的盒内取离某参考点不超过 $R/2$ 的 $B$，把 (8) 用于边长 $4R$ 的盒及其中间 $2R$ 范围的平移。由平移不变性与条件 Jensen，有
$$
       \mathbb E_\pi\left\|
        \pi(s_B\in\cdot\mid s_{Q_{4R}^c})-\pi_B
                   \right\|_{\rm TV}\le C k R^{-\kappa} ,            \tag{9}
$$
这里 $Q_{4R}$ 为以参考点为中心、最大范数半径 $4R$ 的盒。可将左侧的总变差理解为两份记录的联合律与边缘乘积的总变差。外部记录容许无限多点。固定根估计 (9) 用了参考态平移不变，任意外部给出的 (8) 仍为平均界。
