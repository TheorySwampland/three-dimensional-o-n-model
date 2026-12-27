# 用条件圆周的出盒高矩监测所有旧桥前缀

**研究推导，待复核。** 沿用[条件角表](higher.md#条件角表)的三维最近邻零场三、四分量单位球面、偶周期磁化率端点原温度周期热力学极限和内外尺度。$3/2<\rho<3$，$B_s\lesssim b_s$，$g_u/g_s\lesssim(s/u)^{1+\delta}$ 于 $u\ge s$，$\delta>0$。$D=Q_s$，$S=Q_R^c$，$R\ge C s$，$H=R/s$，$C$ 充分大。外端包络用 $\widetilde B_R=\max_{t\le R}(t/R)^3 b_t$。不要求 W。

## 结论

用[旧桥测度](boxtable.md#模型和声明) $\Pi$、同一份读取的当前半径表 $q_t$、位置测度 $\mu_s$ 及实际角腿 $S_x=z_x/\sqrt{g_s}, Q_x=z_x^2/b_s$。给定平衡表 $F$，各腿的位置在 $D$，每处一枚普通或二荷腿，可以各取共轭。普通位置彼此及与真二荷无间隙要求，真二荷位置两两相距至少 $\gamma s$，$\gamma>0$ 固定。用 $d\mathbf x$ 表每处一份 $\mu_s$ 的乘积，只积允许的位置。设
$$
             E=\sup_{t:\,q_t|_{S^c}=1}\int
                  |\langle F(\mathbf x)\rangle_{q_t}
                              -\pi F(\mathbf x)|\,d\mathbf x .
$$
对 $p\ge2$，
$$
 \boxed{\qquad
           \|E\|_{L^p(\Pi)}
              \lesssim_p (1+R^2\widetilde B_R) H^{-c_\rho/\sqrt p}.
      \qquad}                                                       \tag{1}
$$
适用下列两种表。

* $N=4$，任意固定阶的上述平衡表，二荷两种符号各自的个数均无额外限制。
* $N=3,4$，任意固定阶的同轴实偶矩，全部为普通腿。尤其适用于普通复二点。

三分量另有[一枚真二荷和普通端窗](singlebox.md#结论)的上偏差版本。此时用该页的 $F_x$，普通联合位置权预先固定且非负，令
$$
              E_+=\sup_{t:\,q_t|_{S^c}=1}
                    \int_D (\langle F_x\rangle_{q_t}
                                      -\pi F_x)_+d\mu_s(x).
$$
则 (1) 对 $E_+$ 仍成立。这里没有把高次估计扩展到三分量的下偏差。

## 判断事件时保留同一张振幅表

取主动平面 $A$，$a$ 是其平方振幅；互补块 $B$ 是另一平面或一根实轴。先在有限偶周期图上做估计。在前两类表中，给定 $a_S$，令 $H_{\mathbf x}^A,H_{\mathbf x}^B$ 分别为两块同一读数的条件均值，$c_{\mathbf x}$ 为原图均值。给定任意 $a_S$ 的非负递增函数 $U_{\mathbf x}$，有
$$
 \begin{aligned}
    \pi[U_{\mathbf x}(H_{\mathbf x}^A-c_{\mathbf x})],\
    \pi[U_{\mathbf x}(c_{\mathbf x}-H_{\mathbf x}^B)]
          &\le\pi[U_{\mathbf x}(H_{\mathbf x}^A-H_{\mathbf x}^B)]\\
          &\le\pi[U_{\mathbf x} J_{\mathbf x}^A(a)] .
 \end{aligned}                                                     \tag{2}
$$
第一步为格条件。第二步用[两种染色](exterior.md#一张共同的外部表)。把全部测试链归给 $A$ 或 $B$，路径不触 $S$ 的部分相消。在其余部分只留给 $A$ 的正项。于是 $J_{\mathbf x}^A$ 是在**给定整表 $a$** 后把所选触壁路径都留在主动圆周上的费用。同轴实偶矩对全部无向配对求和；在主动平面上用 $X=(z+\bar z)/2$ 展开即可。

取
$$
       D_+=\int(H_{\mathbf x}^A-c_{\mathbf x})_+d\mathbf x,\qquad
       D_-=\int(c_{\mathbf x}-H_{\mathbf x}^B)_+d\mathbf x .
$$
在 (2) 令 $U_{\mathbf x}$ 为相应正部非零的指示乘 $D_\pm^{p-1}$，仍非负递增。对所有位置积分，用 Hölder 即得
$$
                    \|D_\pm\|_p\le
                         \left\|\int J_{\mathbf x}^A d\mathbf x\right\|_p .
$$
右边由[条件角表 (1)](higher.md#条件角表)上控。这一步允许在各自的位置取不同的事件，因而取得了整个一次绝对误差的矩。

## 只有一根被动轴时的上偏差

在[实轴代替另一平面 (1)](ghost.md#有限图的比较)中现用 $a=1-Z^2$，故所选事件关于 $a$ 递增。把该式右侧两项改成保留 $U$ 的版本。在有标记的开桥上只留 $X$ 的正项。对额外根闭迹，原来是 $U$ 在根给 $X$ 时的值减去根给 $Z$ 时的值，只留前者，其余所有场腿仍归 $Z$。因此
$$
 \pi[U(T_x-c_x)]\le
     \pi\left[U\left(J_x^A(a)+
        \tfrac12\mu^a_{xx}\{\text{触壁}\}\ \pi[e^{Z_w}\mid a]\right)\right]. \tag{3}
$$
其中 $T_x,c_x,w$ 取该页的定义，$J_x^A$ 为该页开桥代价在给定 $a$ 的主动圆周中计算的量。根桥系数为 $1/2$，因为用一根实轴。给定振幅时两块相互独立，故最后两因子分开。和[取出角词系数](singlebox.md#从实轴系数到角词)相同，(3) 在左边换成 $b_s(F_x-\pi F_x)$ 时右边只须多乘固定阶常数。仍用正部指示乘整体正部的 $p-1$ 次方为 $U$，最后按 $m_s^{-1}$ 倍计数对 $x$ 求和。

根项的 $p$ 阶由[触壁根圈 (1)](spread.md#结论)和实轴磁指数的任意高矩给出。对开桥项，先按该页之前的[同窗匹配计数](ghost.md#按真二荷位置平均)在给定 $a$ 的圆周上展开。用 $L_i=T_D^i/m_s$，$K_k(a)$ 表 $k$ 条指定共表实轴桥 $w\to w$ 的积分
$\int\mathbf1_{\rm 至少一条触壁}\sum_{i=1}^k L_i$。给定 $a$ 后，同一事件的未标质量至多
$$
             k J(a)\langle|z_w|^2\rangle_a^{k-1},
$$
其中 $J$ 为[条件出盒 (1)](hadamard.md#设定)的读数。确实先取触壁一条，以圆周删量单调性放大其它各条。也可避免该式中的高次角均值，直接对全级数求和。以 $d\mathcal L_a$ 表每个 $k$ 乘 $1/(2^kk!)$ 的圆周共表实轴桥之和，包括空表。先取一条触壁桥后余表重组成实场，故
$$
       \mathcal L_a(\text{至少一条触壁})
                  \le J(a)\langle e^{X_w}\rangle_a .
$$
在各个角图的实场配分中，余下的半径削弱只会减小同向场的增压，由同轴展开各项单调。原实轴开桥费用的和即
$\int\mathbf1_{\rm 至少一条触壁}\sum_i L_i\,d\mathcal L_a$。对固定 $h$，$\pi\int(\sum_i L_i)^h d\mathcal L_a\lesssim_h1$，按[单桥求和](ghost.md#按真二荷位置平均)，不用触壁限制。取 $h>2p$，先在每张角图用 Hölder 插值，再用振幅上的 Hölder、条件出盒的 $4p$ 阶界以及磁指数高矩。这就给出 (3) 右边位置和所需的上界。

## 监测与幂次

由[只保留外部振幅](../arrival/scout.md#只在外面保留被动块的振幅)，当前图相应正部的总量至多是其振幅律对上述 $D_\pm$ 的平均。确切说，余图被动幅度为 $b$ 时在原来的预测里用 $a=1-b$。放开旧桥配对、取后验鞅及 Doob 估计，按[整体正部 (2)](boxtable.md#监测整个正部和负部)，$p$ 次范数至多是初图该函数的 $2p$ 次范数乘固定常数。只用旧桥初始角矩的二阶有界性。合并即得 (1)。

例如 $R^2\widetilde B_R\le H^{o(1)}$ 且 $H\to\infty$ 时，对任意预先给定的 $M$ 和 $\epsilon_0>0$，有
$$
                           \Pi(E>\epsilon_0)\lesssim H^{-M}.
$$
先取 $p$ 使 $c_\rho\sqrt p>2M$ 再送尺度。也可只要求 $R^2\widetilde B_R\le H^{\eta_M}$，其中 $\eta_M>0$ 充分小。若 $\limsup_{l\to\infty}\log_l(l^3b_l)=1$，则对 $R/s\ge R^\alpha$ 的任意固定 $\alpha>0$ 可以这样用。固定倍率上的同等结论尚未得到。
