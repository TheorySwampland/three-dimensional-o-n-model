# 只在两个端点模拟高斯读数

**研究推导，待复核。** 对[额外读数](probe.md)的两个信息条件，给出一条只需对实际时段的两个端点分别成立的充分条件。模拟时钟不参与实际报告，可以依赖当前端点的全部历史。末节指出按整面行和设计时钟时的幂次限制。

## 预测的代价

沿用[一段报告和额外读数](probe.md#一段报告和额外读数)的 $A,H,t,\Delta,b_s,D,L$。先不限定 $t$ 的数值。固定 $r>1$，假定 $\max_j\|A_j\|_{4r}\le C$，并设
$$
 \begin{aligned}
  \max_j\|E_v A_j-E_u A_j\|_{2r}&\le C\sqrt a,\\
  \max_j\|\mathbb E[A_j\mid V,\mathcal Y_s]-E_s A_j\|_{2r}
                            &\le C\sqrt{a_*},\qquad s=u,v,\\
  \|\mathbb E[H\mid V,\mathcal Y_v]-E_v H\|_2&\le C\sqrt{a_*}.
 \end{aligned}                                                      \tag{1}
$$
这里 $V=\sqrt t A+G$，$G$ 为独立标准高斯向量。则
$$
       \boxed{\quad D\lesssim \Delta+a_*,\qquad
                    \|L\|_r\lesssim 1+t M(a+a_*) .\quad}          \tag{2}
$$

第一式由定义。为证第二式，将额外读数改写成与全部实际报告噪声独立的布朗观察
$$
            Z_l=l A+W_l,\qquad 0\le l\le t .
$$
归一终点 $Z_t/\sqrt t$ 就是 $V$。给定任一实际报告端点 $\mathcal Y_s$ 时，布朗桥部分都不再带有信号信息。记 $m_{s,l}=\mathbb E[A\mid \mathcal Y_s,Z_l]$。

在已给出 $\mathcal Y_v$ 的额外观察创新下，对数似然比恰为
$$
    L=N_t+\frac12[N]_t,\qquad
    [N]_t=\int_0^t |m_{v,l}-m_{u,l}|^2 dl .
$$
这是两种初始资料下对同一额外观察的似然比。与[由实际报告计算同一密度](probe.md#额外信息的两个代价)相比，积分变量已经换成额外剂量 $l$。对 $s=u,v$ 分别用 Jensen，
$$
       \|m_{s,l,j}-E_s A_j\|_{2r}
                        \le \|m_{s,t,j}-E_s A_j\|_{2r}.
$$
在两个 $m$ 之间插入 $E_v A,E_u A$，逐坐标用 (1) 可得
$\|[N]_t\|_r\lesssim t M(a+a_*)$。对 $N_t$ 用鞅平方函数不等式即给 (2)。两个端点用同一个 $Z$ 写似然比，但验证 (1) 不要求两次模拟相互耦合。

## 允许低概率的模拟失败

对 $s=u,v$，从给出 $\mathcal Y_s$ 后的后验出发，另外运行一份可预测的振幅报告，记它连同允许使用的独立随机种子为 $O_s$。设这份报告满足[一段时钟 (1)](../discovery/tilt/leg.md#结论)的加权版本，即[伴随估计 (1)](../discovery/tilt/clock.md#伴随估计)中上界为 $a_0$。若原图量为 $F$，由[高阶时钟 (3)](../discovery/tilt/leg.md#一段时钟的高阶估计)对 $p\ge2$ 有
$$
      \|\mathbb E[F\mid O_s,\mathcal Y_s]-E_s F\|_p
                      \le C_p\sqrt{a_0}\|F\|_p .
$$

权可在 $\mathcal Y_s$ 给定后确定。该高阶结论只需要每个余段上的条件二阶界，加权伴随估计同样给出这一点。$p=2$ 时直接用二阶界。

假设存在 $(O_s,\mathcal Y_s)$ 的函数 $V^\sharp$，可以在同一份原图变量和同一份 $\mathcal Y_s$ 上耦合所需的 $V$，使
$\mathbb P(V^\sharp\ne V)\le e$。那么
$$
  \|\mathbb E[F\mid V,\mathcal Y_s]-E_s F\|_p
              \le C_p(\sqrt{a_0}+e^{1/(2p)})\|F\|_{2p}.           \tag{3}
$$
具体令 $B=\{V^\sharp=V\}$，$J=\{\mathbb P(B\mid V^\sharp,\mathcal Y_s)\ge1/2\}$。有 $\mathbb P((B\cap J)^c)\le3e$。置 $F_0=F-E_s F$，这个补集对 $F_0$ 条件投影的贡献在 $p$ 阶下至多 $2(3e)^{1/(2p)}\|F\|_{2p}$。在 $B\cap J$ 上两种观察相同，按条件 Jensen，
$$
 \begin{aligned}
   \|\mathbb E[F_0\mathbf1_{B\cap J}\mid V,\mathcal Y_s]\|_p^p
    &\le\mathbb E\!\left[
      \mathbf1_{B\cap J}|\mathbb E[F_0\mid V^\sharp,\mathcal Y_s,B]|^p\right]\\
    &\le 2^{p-1}\|\mathbb E[F_0\mathbf1_B\mid V^\sharp,\mathcal Y_s]\|_p^p .
 \end{aligned}
$$
第一行的条件中 $B$ 表示事件发生。最后先去掉 $\mathbf1_B$ 再扣去补集，用高阶时钟和 Hölder 即得 (3)。

在 (1) 中可取 $a_*\lesssim_r a_0+e^{1/(2r)}$。特别固定 $r=2$，$M=h^{-2}$，$a,\Delta\lesssim M^{-1/2+o(1)}$ 时，若有
$$
      a_0\lesssim M^{-1/2+\delta},\qquad
      e\lesssim M^{-2},\qquad 0<\delta\le 1/100,
$$
则对 $k\ge100$ 的正偶数和 $t=M^{-1/2+1/(2k)}$，由 (2) 及[条件估计 (4)](probe.md#条件估计)可取 $\theta=1/4$。上式的 $o(1)$ 也可换成不超过 $1/100$ 的固定损失。还须满足该文中对窗矩及其小幂损失的要求。

## 行和时钟给出的模拟

设 $A_j=\sum_i w_{ji}q_i$，$w_{ji}\ge0$，令 $w_i=\sum_j w_{ji}$，去掉 $w_i=0$ 的位置，$S=\sum_j A_j$。给定端点历史后做时长 $T$ 的同时报告，令
$$
      dO_i(l)=\sqrt{\rho_i(l)}q_i\,dl+dB_i(l),\qquad
      \rho_i(l)=\frac{w_i}{\operatorname{Cov}_{l}(q_i,S)} ,
$$
其中协方差给定端点和当前辅助历史。先假定这些比值有界且正。因而 $a_0=T$，用加权伴随估计中每个坐标 $\chi_i=1/T$。有限个有界振幅、各自单点方差严格为正时，也可将速率上截于充分大的定值。下文保留这一截断的代价。若分母为零，速率就取上截值。

取向量鞅部分来自
$$
      Z_j(l)=\sum_i\int_0^l
                   \frac{w_{ji}}{\sqrt{\rho_i(b)}}\,dO_i(b).
$$
在给出原图信号后，漂移为 $A_j dl$，鞅的瞬时协方差矩阵 $G(l)$ 的第 $j$ 行和为
$$
       \sum_i\frac{w_{ji}w_i}{\rho_i(l)}
                   \le R_j(l)+\delta_0,\qquad
       R_j(l)=\operatorname{Cov}_l(A_j,S).
$$
若上截速率为 $K$，可取 $\delta_0=K^{-1}\max_j\sum_i w_{ji}w_i$。矩阵 $G$ 逐项非负，算子范数不超过最大行和。取 $b\le T$ 为累计协方差矩阵的最大特征值首次达到 $T^2/t$ 的时刻，未达到时取 $T$。用独立高斯向量 $G_0$ 定义
$$
   V^\sharp=\frac{\sqrt t}{T}\left[
      Z(b)+\left(\frac{T^2}{t}I-\int_0^b G(l)\,dl\right)^{1/2}G_0
                                      \right],\qquad
   V=V^\sharp+\frac{\sqrt t}{T}(T-b)A .
$$
给定原图和端点历史，$V-\sqrt t A$ 为标准高斯向量，因为去漂移的停下鞅补上独立增量后的终端协方差确定。可对每个固定方向用复指数鞅，二次变差有上界。故 (3) 可用，且
$$
   e\le\mathbb P\left(
       \max_j\int_0^T [R_j(l)+\delta_0]\,dl\ge T^2/t\right).       \tag{4}
$$

## 还缺的幂次

上式需要的是整个辅助时段中的行和，不仅是端点给出的初值。对[未来一面](../reconnect/arrayline.md)的窗，假设 (1) 第一行仍由实际报告的时钟给出。对 $T\le1$，任意固定 $p\ge2,\epsilon>0$ 有
$$
     \left\|\max_j\sup_{l\le T}R_j(l)\right\|_p
          \lesssim_{p,\epsilon}
                M^\epsilon\big(M^{3\eta/2}+T\sqrt M\big).          \tag{5}
$$
事实上各行均为非负超鞅。用[整段的高阶对偶估计](../discovery/tilt/adjoint.md#整段高矩)，取 $P=A_j,Q=S$，两副本无序对的非负投影的固定阶矩范数至多 $C_\epsilon M^{1/2+\epsilon}$，由单窗及总量的普通矩和条件 Jensen 即得。取截断门槛 $M^{1/2+2\epsilon}$，用充分高阶矩使超门槛的尾部范数至多一。该对偶估计也适用于这里的加权时钟，因为只用[伴随二阶界](../discovery/tilt/clock.md#伴随估计)及其余段版本。于是对单行的极大值矩范数 $R_*$ 得
$$
       R_*\lesssim M^{3\eta/2+\epsilon}
              +\sqrt{T M^{1/2+2\epsilon} R_*}
              + T M^{1/2+\epsilon}.
$$
吸收根式，再提高固定阶以对 $j$ 取最大，缩小起初的 $\epsilon$ 即得 (5)。

用 (5) 代入 (4)，当 $T\sqrt M$ 主导时，只能在 $t$ 小于 $M^{-1/2}$ 一个小幂的范围内直接保证多项式小的失败率。[附加读数](probe.md)中所用的 $t=M^{-1/2+1/(2k)}$ 超过了这一范围。
