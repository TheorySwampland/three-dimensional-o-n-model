# 只读振幅协方差的高特征值

**研究推导，待复核。** 用[早期创新](innovation.md)的设定，将[有限次项的最后一步](product.md#只在未展开的末端使用正性)改用于一次有控制的线性方程。被保留的协方差矩阵允许有符号，只需控制相应转移的算子范数。剩余各列在原报告的条件律下计费。

## 三个门槛

三维最近邻零场球面，$N=3,4$，沿 $1<\rho<3/2$ 的二荷纪录，先取 $\beta_*$ 偶周期热力学极限。沿用[振幅试验](innovation.md#试验和结论)的 $Q,J,C_s,D,\delta$ 及初值。$C_s$ 是信号 $Q_i=q_i/(\sqrt n\,b_R)$ 在时间 $s$ 的后验协方差。增大全局常数 $C_0$，缩小固定 $t_0>0$ 后，对
$2C_0\delta\le a\le t_0$、$a>0$，
$$
 \boxed{\quad
    \int_0^a \mathbb E\left[
          \|C_s\|_{\rm op}^{1/2}\|(C_s-a^{-1}I)_+\|_{\rm HS}
                      \right]\,ds
             \ \ge\ c\sqrt{\log(1/a)/a} .
       \quad}                                                       \tag{1}
$$
这里正部按谱取。另有
$$
 \boxed{\quad
       a\int_0^a
          \mathbb E\|(C_s-a^{-1}I)_+\|_{\rm HS}^2\,ds
                          \ \ge\ c\log(1/a).
       \quad}                                                       \tag{2}
$$
若 $\lambda$ 遍历 $C_s$ 的特征值，(1) 被积函数至多为
$$
                       \mathbb E\sum_{\lambda>1/a}\lambda^{3/2}.
$$
确实最大特征值超过门槛时，
$\lambda_{\max}\sum_{\lambda>1/a}\lambda^2
        \le(\sum_{\lambda>1/a}\lambda^{3/2})^2$。
因此只要存在固定 $\tau,L>0$ 使
$$
           \int_0^\tau
              \mathbb E\sum_{\lambda>L}\lambda^{3/2}\,ds\le C,
                                                                    \tag{3}
$$
就有磁四阶亏损的严格正下界。这里取 $a\downarrow0$，使 $a\le\tau$ 和 $1/a\ge L$。由 (1) 也可对任意固定 $p\ge3/2$ 将 (3) 的幂改成 $p$，或只要求 (1) 的左侧沿某列 $a\downarrow0$ 一致为 $o(\sqrt{\log(1/a)/a})$。这些条件尚未从零场的逐腿权推出。

## 从后验选择一份矩阵

为处理 (1) 先将 $J$ 在充分大的固定上下限处截断并减去均值，以下仍记 $J$。因为原来有四阶上界，条件 Jensen 保证截断后的预测仍在 $C_0\delta\le t\le t_0$ 有一次范数正底。原读数按[两块投影](../symmetric/projection.md#单次报告)递增，截断保留递增性。在偶周期极限时可先于有限图截断那份只读振幅的条件均值。对于每个固定 $R$，取有限张预定振幅和该有界截断量的联合聚点即可。后验积分关于终值连续，振幅协方差及与截断量的条件协方差逐项非负传到极限，且未截断量给定报告的预测由真实磁窗平方差给出。故格距固定以后仍可直接在所得有限维信号上使用创新公式。

仍写 $Z_t=\mathbb E[J\mid Y_t]$，$V(t)=\mathbb E Z_t^2$，$c_s=\operatorname{Cov}(Q,J\mid Y_s)$。由[一次投影的上界及导数下界](innovation.md#从小的一阶投影取回导数下界)，
$$
     \mathbb E\|D^B_{\cdot}Z_t\|_{L^2[0,t]}
                     \ge c\sqrt{\log(1/t)} .
$$
这里只用截断后的初始 $|c_0|^2\le \|C_{s=0}\|_{\rm op}\operatorname{Var}J\le C$ 及非负性，并不对截断后的读数重新使用双函数一次投影下界。

取任一可预测实矩阵 $B_s^0$，$\int_0^a\|B_s^0\|_{\rm op}ds\le1$ 逐路径成立。记 $E_s=C_s-B_s^0$，
$w_s=(|E_s e_i|)_i$，$e_i$ 是坐标单位列。用 $U_{u,s}$ 表从 $u$ 到 $s$、按上端点求导为 $B_s^0 U_{u,s}$ 的转移，则 $\|U_{u,s}\|_{\rm op}\le e$。写 $D_{u,t}=D^B_u Z_t$。由[反向方程 (3)](product.md#只在未展开的末端使用正性)，
$$
        D_{u,t}=U_{u,t}^\top c_t+
                    \int_u^t U_{u,s}^\top E_s^\top D_{s,t}\,ds .
$$
下文取对称的 $B_s^0$。一般矩阵时只须把 $w_s$ 中的 $E_s$ 换成 $E_s^\top$。先在 $u$ 上取二阶范数，再对概率取一次平均，利用 $D_{s,t}\ge0$ 及其在时刻 $s$ 的条件均值正是 $c_s$，得
$$
    c\sqrt{\log(1/t)}
      \le e\sqrt{t V'(t)}+ e\sqrt t\int_0^t\mathbb E[w_s^\top c_s]ds .
                                                                    \tag{4}
$$
这里没有对 $E_s$ 或 $U_{u,s}$ 要求逐项正性。

在 $[a/2,a]$ 选 $t$ 使 $tV'(t)\le C$，再取 $t_0$ 充分小压下第一项。所以对每份允许的矩阵，
$$
              \sqrt a\int_0^a\mathbb E[w_s^\top c_s]ds
                                \ge c\sqrt{\log(1/a)} .              \tag{5}
$$
第三个直接可检验的量是 $\sqrt{w_s^\top C_s w_s}$，因为 $w_s^\top c_s$ 由条件 Cauchy 至多为它乘固定常数。选 $B_s^0=C_s-(C_s-a^{-1}I)_+$，用 $w_s^\top C_s w_s\le\|C_s\|_{\rm op}\|E_s\|_{\rm HS}^2$ 后即得 (1)。另一方面 (5) 在时间及概率上直接 Cauchy，利用 $\int_0^a\mathbb E|c_s|^2ds=V(a)\le C$，得 (2)。

## 与同协方差高斯的熵

无真面，令 $\Lambda=\operatorname{Cov}Q$，$H_s=\Lambda(I+s\Lambda)^{-1}$，
$$
          f(s)=D_{\rm KL}(\mathcal L(\sqrt s\,Q+Z)
                                  \Vert\mathcal N(0,I+s\Lambda)),
$$
其中 $Z$ 独立标准高斯。因初始算子范数有界，固定 $s$ 有 $\|H_s\|_{\rm op}\le C$。由[条件协方差的导数](../matched/entropy.md)或从高斯报告直接求导，
$$
 \begin{aligned}
       2f'(s)&=\operatorname{tr}(H_s-\mathbb E C_s),\\
       2f''(s)&=\mathbb E\|C_s-H_s\|_{\rm HS}^2
                       -2\operatorname{tr}\big(H_s(H_s-\mathbb E C_s)\big).
 \end{aligned}
$$
第一式比较真实后验与线性预测的均方误差，第二式再用协方差的负平方漂移。$H_s-\mathbb E C_s\succeq0$，由线性预测的可用性即得。故 $f'\ge0$、$f''\ge-2C f'$。在 (5) 用 $B_s^0=H_s$ 后同样得到 (2) 的左侧换成
$a\int_0^a\mathbb E\|C_s-H_s\|_{\rm HS}^2ds$。
这不超过 $2af'(a)+4Ca f(a)\le C' f(2a)$，最后用 $e^{2Cs}f'(s)$ 不减。因此
$$
                  f(2a)\ge c\log(1/a) .                          \tag{6}
$$
这说明为何[有限分量磁似然幂](../harmonic/renyi.md)还不直接控制此处的门槛。该处观测 $s_i$ 的确定线性组合，这里输入为 $s_i$ 的平方振幅，在相应的二荷单位下读到。
