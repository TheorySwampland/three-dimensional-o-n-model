# 一次受控换端的振幅误差率

**研究推导，待复核。** 用[双场读路](../longitudinal/drop.md)的 W 和可积纪录，$N\ge3$。原图按 $t_A X_f+t_B Z_f$ 抽两块的全体振幅 $r,1-r$，两块维数均可为一。$f$ 光滑紧支非负，$G(f,f)=1$，$t_A,t_B\ge1$，$p=G*f$，$t=(t_A^2+t_B^2)^{1/2}$。按[给定振幅的抽样](../longitudinal/sample.md#先给振幅再读路)，从 $A$ 块的当前图读不连场的实际桥。其未归一测度记为 $\nu^r_{ff}$。给定 $0\le g\le C f$ 光滑，真实终点为 $z$，置
$$
             J=g(z)/f(z),\qquad W=L(g/p)/\alpha,\qquad
                     D(\gamma)=(1+uJ)e^{-uW}.
$$
$L$ 为定标后的整桥时间，$u$ 是固定非负数。零分母处任取零。则在原图有场振幅律下有
$$
        \boxed{\qquad
           \limsup_R\mathbb E
                 \left|\int D(\gamma)\,d\nu^r_{ff}-1\right|
                                \le C_u t_A^{-1/4} .
        \qquad}                                                       \tag{1}
$$
在任意固定有界 $u$ 区间常数可统一。格距上极限含先取热力学上极限。同式适用于交换后的两块。

## 多加一条桥的误差

给定 $r$，在 $A$ 块连续读 $k$ 条 $f,f$ 桥，逐条扣量。保留 $r$ 和全部已读路径的联合未归一积分记作 $\mathbb Q_k$，末图振幅表为 $a$，$k=0$ 时即原有场振幅律。新增一条桥在给定已读资料下的总质量为 $m_A(f;a)/t_A$。与[边缘一致](../longitudinal/sample.md#先给振幅再读路)相同的计算给
$$
      \lim_R\|\mathbb Q_k\|=1,\qquad
      \limsup_R\int|m_A(f;a)/t_A-1|^2\,d\mathbb Q_k
                                          \le t_A^{-2} .             \tag{2}
$$
重要的是上界不含 $k$。确实用 Jensen 并卷回整图后，选一根与 $X,Z$ 正交的磁色 $Y$，把 $k$ 条桥全染成 $Y$。两个端窗相同，放开配对后除以 $(2k-1)!!$ 正好恢复原积分。因此第二式由
$$
     \lim_R \frac{\langle Y_f^{2k}(X_f/t_A-1)^2\rangle_{t_A,t_B}}
                           {(2k-1)!!}=t_A^{-2}
$$
上控，第一式去掉纵窗因子即可。每次仍是先固定场强和整数 $k$ 送格距；不需要 $k$ 随格距变化的 Wick 误差。由 (2)，对带任意模不超过一的旧资料读数，多加一条再投回的误差上极限至多 $1/t_A$。

## 一条和两条的有界读数

若不看 $r$，每份 $\mathbb Q_k$ 上的实走路径恰为整图带场的 $k$ 条普通桥，可把场转到一根轴。对 $\mathbb Q_1$ 上的 $D_1$ 和 $\mathbb Q_2$ 上的 $D_1 D_2$，积分与一之差的绝对值上极限均为 $O_u(1/t)$。确实在[负轴方程 (5)](../longitudinal/resolvent.md#给定额外整桥)中取势 $u g/(\alpha p)$，新端窗恰为 $f+ug$，起始窗为 $f$。因此目标仍是 $G(f,f)=1$。两条时先给定另一条并保留其有界乘子，再用单条估计即可。这里不需要先从一般的时间矩求出带速率的 Laplace 收敛。

在 $\mathbb Q_k$ 下用 (2) 逐次投掉其余桥。每个不同编号的 $\int (D_i-1)(D_j-1)d\mathbb Q_k$ 的绝对值上极限至多 $C_u k/t_A$，而重复编号用有界性。因此
$$
   \limsup_R\int \left|k^{-1}\sum_i D_i-1\right|^2d\mathbb Q_k
                                    \lesssim_u k^{-1}+k/t_A .
$$
用 Cauchy 配任意模不超过一的原始振幅函数，按交换性只读第一个编号，再用 (2) 投掉 $k-1$ 条。最后 $\nu^r_{ff}$ 本身质量与一的误差由 (2) 的 $k=0$ 控制。取 $k=\lceil\sqrt{t_A}\rceil$ 即得 (1)。
