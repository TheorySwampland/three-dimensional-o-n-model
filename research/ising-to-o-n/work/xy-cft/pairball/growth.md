# 调和入口密度沿自己的路径超过任意固定幂

**研究推导，待复核。** 沿用[大球上的全部逃逸](vanish.md)，特别真实平面正调和函数 $h$ 平移不变、非负且 $\langle v,h\rangle=1$。令 $\mu=v^2q,\ \xi_a=64e^{-C}a^{-3}L_{1/a} h,\ F_a=\xi_a/v$。为免与原格振幅混淆，$a$ 只表示物理尺度。所需的[正底权变换](affine.md#用正底权变换)为
$$
          P_s f=e^{3s}v^{-1}e^{-sD}(vf),\qquad
                        P_s F_a=F_{ae^{-s}} .
$$
该半群在概率 $\mu$ 上保常数、自伴、保正，且每个正时间在二阶中紧。后者由[全部物理径向有限带](../copy/purity.md)得到。

## 结论

对 $a\ge1$ 用 $\mathbb Q$ 表以下路径律。单尺度上 $X_a$ 的分布是 $F_a\mu$，由大尺度 $b$ 往小尺度 $a$ 的转移是 $P_{\log(b/a)}$。给定任一可数尺度集时这相容，因 $P_s$ 自伴且有上述入口式。对任何固定 $\ell>0$ 及 $a_0\ge1$，
$$
 \boxed{\qquad
    \frac{\log F_{a_n}(X_{a_n})}{\log a_n}
                        \longrightarrow+\infty
                    \quad\mathbb Q\text{ 几乎处处},
               \qquad a_n=a_0 e^{n\ell}.
        \qquad}                                                      \tag{1}
$$
任意实 $a\to\infty$ 时也有同一依概率极限。故对每个 $L>0$ 有
$$
 \boxed{\qquad
          \int_{\{F_a\le a^L\}} F_a\,d\mu\to0,\qquad
          \frac1{\log a}\int F_a\log F_a\,d\mu\longrightarrow+\infty .
       \qquad}                                                       \tag{2}
$$
允许熵为正无穷。这只加强了[共同截幅的消失](vanish.md#归一密度的逃逸)的**自身测度**版本。没有说 $a^L\int(F_a\wedge1)\,d\mu$ 也趋零。

## 紧性压低连续命中的概率

取固定 $\ell>0$，记 $P=P_\ell$。对 $K>1$ 令
$$
      \delta_K=\sup_{\mu(E)\le1/K}
                       \|\mathbf1_E P\|_{L^2(\mu)\to L^2(\mu)} .
$$
则 $\delta_K\downarrow0$。确实 $P$ 的二阶单位球像预紧，其每个有限网的各元平方均可积，取有限网后即可。没有用任何热核逐点界。

对一段等比尺度 $a_j$，先从 $\mu$ 出发，始终按 $P$ 向小尺度走，记为平稳律 $\mathbb Q_0$。对任一有限段 $m\le j\le n$，
$$
             d\mathbb Q=F_{a_n}(X_{a_n})\,d\mathbb Q_0 .             \tag{3}
$$
设 $E_j=\{F_{a_j}>K\}$。则 $\mu(E_j)\le1/K$，由连续插入乘子得
$$
             \mathbb Q_0(X_{a_j}\in E_j,\ m\le j\le n)
                         \le \delta_K^{\,n-m} .
$$
这是用 $n-m$ 次 $\mathbf1_{E_j}P$，两端向量的二阶范数至多一。故
$$
     \mathbb Q\big(X_{a_j}\in E_j,\ m\le j\le n,\,
                         F_{a_n}(X_{a_n})\le a_n^L\big)
                 \le a_n^L\delta_K^{\,n-m}.                         \tag{4}
$$

## 从高阈值起不再跌回

在 $\mathbb Q$ 下，按 $j$ 增大的方向，$Z_j=1/F_{a_j}(X_{a_j})$ 是非负上鞅。各分母几乎处处正且有限。确实 (3) 在第 $j+1$ 步配 $Z_{j+1}$ 只留下 $\mathbf1_{\{F_{a_{j+1}}>0\}}$。将它按平稳律给定此前的记录，其值至多一，且在 $F_{a_j}=0$ 处为零，由 $P F_{a_{j+1}}=F_{a_j}$。所以用任何非负较早测试，所得质量至多为 (3) 在第 $j$ 步配 $Z_j$ 的结果。

由[截幅逃逸 (1)](vanish.md#归一密度的逃逸)，
$$
          E_{\mathbb Q}(Z_j\wedge1)=\int(F_{a_j}\wedge1)\,d\mu\to0 .
$$
$Z_j\wedge1$ 本身也是上鞅。对任一 $m$，其后曾有一次 $F_{a_j}\le K$ 的概率至多为
$$
                    K\int(F_{a_m}\wedge1)\,d\mu .                  \tag{5}
$$
因此每个固定 $K$ 在一条路径上最终一直被超过。

给定 $L$，取 $K$ 充分大使 $\delta_K e^{\ell L}<1$。对每个固定 $m$ 把 (4) 沿 $n$ 求和，几乎处处只会有限次命中该式的事件。再用上一段的最终持续命中，对 $m$ 作可数并，再令 $L$ 走正整数，即是 (1)。

任意大 $a$ 取 $a_0\in[1,e^\ell)$ 使 $a=a_n$。式 (5) 的右端随 $m\to\infty$ 一致消失，因截幅积分随 $a_m$ 不增，而 (4) 仍有共同的指数衰减。先送 $n\to\infty$ 再送 $m\to\infty$，得 (2) 首式。对熵只需在 $F_a>a^L$ 上用 $\log F_a\ge L\log a$，其余部分用 $x\log x\ge-1/e$。$L$ 任意，故得 (2) 末式。

这些概率论证可直接在可分的角测度图中取正条件核。若只用算子，也可将所需的可数个 $F_{a_j}$ 的有理分割沿可数个时间作 $P_s$、乘积、截幅和二阶闭包，得到可数生成的事件域，全部有限时间概率由此读出。

## 两种直接障碍

* 若沿任意趋无穷的尺度列有某 $\epsilon>0$ 及 $B<\infty$ 使 $\|F_a\|_{1+\epsilon}\le a^B$，则 (2) 不可能。确实在 $F_a>a^L$ 上，质量至多为 $a^{B(1+\epsilon)-L\epsilon}$。特别 $\|e^{-C}h_a\|$ 的二阶多项式上界已足够，因为 $\|F_a\|_{L^2(\mu)}=\|\xi_a\|_{L^2(q)}$。
* 无须知道高阶矩也有相同要求。用 $\sqrt{F_a}$ 作二阶单位向量，它弱趋零，由 (1) 之前的截幅逃逸及平方根的二阶界即得。因此
$$
         \lim_{a\to\infty}
             \big\| \mathbf1_{\{D\le L\}}\sqrt{v\xi_a}\big\|=0
                              \qquad(L<\infty).
$$
从而 $\sqrt{v\xi_a}$ 的径向能量亦趋无穷。这里的物理角向量取平方根，未要求单份 $\xi_a$ 二阶可积。
