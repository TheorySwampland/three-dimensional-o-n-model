# Q1　增长区域内每一个格点的邻边都有正的净响应

本页把[大分量方程](mass.md)的解认作一条随机游走的格林核。这给出距端点随 $N$ 增大的整片区域上的热响应正性，包括任意小磁化的情形。另一个关键是对一条已有的强边作复变形时，在条件符号模型内消去远端二点的倒数。研究证明待复核。

## 一　真实变温的局部项

在三维零场周期极限中令 $a\ne0$，$C_{ij}=s_i\cdot s_j$，$g(a)=\langle C_{0a}\rangle$。定义
$$
    S_a(z)=\frac{\beta}{2g(a)}
                  \sum_{l\sim z}\operatorname{Cov}(C_{0a},C_{zl}).
$$
这正是把每条边平分到两端之后的局部对数热响应。在有限周期图的相同定义下有 $\sum_z S_a(z)=\partial_{\log\beta}\log g(a)$。

令 $G_1=\mathcal L^{-1}$ 为三维正格点 Laplace 算子的格林核，$G_0=G_1(0)$，$b=\beta/N$，$L=\log(2N)$。设 $\beta\le NG_0$ 且 $g$ 不可和。令
$$
     \pi(x)=\frac1{2G_0}\sum_{y\sim x}(G_1(y)-G_1(x))^2,\qquad
     U(x)=\sum_{n\ge0}\pi^{*n}(x).
$$
这是一个概率分布及其游走的访问核，零次幂为原点单位质量。对充分大的 $N$ 和 $|a|_\infty\ge\sqrt N$，
$$
 \boxed{\quad 2S_a(z)=\frac b{G_0} U(z)-\mathbf1_{z=0}
                         +O(N^{-1/4}\sqrt L)
      \qquad(|z|_\infty\le c\sqrt N).\quad}                          \tag{1}
$$
常数绝对，不需对 $g(a)$ 或 $m_*$ 给任何下界。换端点有相同结论。若另知 $g(a)\ge N^{-20}$，余项可改为 $O(N^{-1/2} L^2)$。

因此存在绝对常数 $c_1,c_2>0$ 使得
$$
 \boxed{\qquad
 S_a(z)\ge c_1/(1+|z|)^2
       \qquad\big(|z|\le c_2 N^{1/8}L^{-1/4}\big).
 \qquad}                                                             \tag{2}
$$
在 $g(a)\ge N^{-20}$ 时半径可取 $c_2 N^{1/4}/L$。两个半径都是由完全相同的正主项得到的。这里控制的是一点周围六键之和。

## 二　严格正的访问核

记 $h=1/\lambda$ 如[窗口式 (2)](mass.md)。逐点平方的格点乘法公式给
$$
        \mathcal L(G_1^2)=2G_0\mathbf1_0-2G_0\pi .
$$
由格林核的一阶差分界 $\pi$ 可和。傅里叶变换后
$$
      \lambda(p)(h*h)(p)=2G_0(1-\widehat\pi(p)).
$$
这里 $G_1^2$ 是可积函数 $h*h$ 的傅里叶系数，故变换无需在零点除以 $\lambda$。由[对角测试](diagonal.md)的卷积界，左边在 $p\to0$ 时趋零，于是 $\sum\pi=1$。在其它点左边严格正。$\pi(0)>0$ 且每个单位邻点亦有正质量，因为 $G_1(0)-G_1(e)=1/6$。对 $t\uparrow1$ 用 $(1-t\widehat\pi)^{-1}$ 的几何级数，正的 Fourier 系数逐项趋于访问核，函数受 $C(1+|p|^{-1})$ 控制。得到
$$
            D^*(z)=\frac b{G_0} U(z),\qquad
            \widehat {D^*}=\frac{2b h}{h*h},
$$
恰是[对角方程](diagonal.md)的解。

更精确地，欧氏距离下
$$
                  D^*(z)=\frac{8b}{\pi_{\rm c}^2 |z|^2}
                                      +o(|z|^{-2}) ,                 \tag{3}
$$
其中 $\pi_{\rm c}$ 表示圆周率。确实 $h*h$ 在零附近的主项为 $1/(8|p|)$。沿任意趋零方向缩放卷积积分，两个奇点附近用局部可积性，外部尾按 $|q|^{-4}$ 控制，得到连续积分
$$
 \int_{\mathbb R^3}\frac{dq}{(2\pi_{\rm c})^3 |q|^2|q-e|^2}
  =\int_0^1\frac{dt}{8\pi_{\rm c}\sqrt{t(1-t)}}=\frac18
       \quad(|e|=1).
$$
中间用 $1/(AB)=\int_0^1(tA+(1-t)B)^{-2}dt$ 和径向积分。故 $\widehat {D^*}$ 的主项为 $16b/|p|$。局部光滑径向截断后的 $1/|p|$ 的傅里叶系数为 $(2\pi_{\rm c}^2|z|^2)^{-1}+o(|z|^{-2})$，由角积分后对径向正弦积分分部即可。余项用[对角测试第二节](diagonal.md)的导数界作二进分解。对半径 $s$ 的带，绝对值至多 $o(s^2)$，同时至多 $C_M s^2(1+s|z|)^{-M}$。按 $s|z|$ 求和即得 (3)。

因此 $U(z)>0$ 及 (3) 给出非原点的统一下界。原点有 $U(0)\ge1+\pi(0)$，而 $b/G_0\to1$，故扣除单位质量后仍有严格正下界。这就由 (1) 推出 (2)。

## 三　任意小分母下沿强边求导

固定 $N,a$ 后取充分大偶环面。按[大分量窗口第二节](mass.md)，$m=g_{0a}>0$，窗 $Q_{\gamma\sqrt N}$ 内 $w_i=g_{ia}/m$ 一致有界，且 $|w_i-1|\le C(1+|i|)/\sqrt N$。以下用[归一化能量](leg.md)的记号。对窗内任意 $j,k$ 和一条邻边 $e=uv$，有
$$
        \frac N m|\kappa(C_{0a},C_{jk},C_e)|\le C L/\sqrt N .       \tag{4}
$$
为证明它，变动真实边 $J_e=\beta+s\sqrt N$，保留 $m$ 为原分母。令
$$
                f(s)=N\operatorname{Cov}_s(C_{0a},C_{jk})/m.
$$
在 $|s|\le c$ 的实段，$J_e\ge c' N$。由[四腿式 (1)](leg.md)及该页的扰动估计，$g_{0a}(s)\asymp m$，窗内 $g_{ia}(s)\le C m$，$|f(s)|\le C$。以下在固定小复圆盘证明 $|f(s)|\le C N$，常数不依赖 $m$。

先吸收实部，未加下标的期望暂指此时实律。写 $t=\sqrt N\operatorname{Im}s$。复配分比 $\langle e^{\mathrm i t C_e}\rangle$ 模长至少 $1/2$，由 $\operatorname{Var}(C_e)\le C/N$ 先去掉均值相位即可。对只含点积的因子 $B=1$ 或 $C_{jk}$，用旋转对称，
$$
        \langle C_{0a}B e^{\mathrm i t C_e}\rangle
               =N\langle X_0 X_a B e^{\mathrm i t C_e}\rangle .
$$
给定除 $X$ 外的所有分量，$X_i=r_i\sigma_i$，$r_i\ge0$，符号为零场铁磁 Ising。写 $T_I$ 为符号乘积均值，指标按奇偶计。拆出 $e$ 的作用立即给
$$
       T_{I\triangle\{u,v\}}\,\tanh(J_e r_u r_v)\le T_I .
$$
确实拆去边的两个未归一化读数均非负，加边后各加上另一个乘 $\tanh$。又
$|\sin(t r_u r_v)|\le C\tanh(J_e r_u r_v)$。故对任意 $I$，附加相位后的条件符号读数绝对值至多 $C T_I$，这是把相位写成余弦加符号乘正弦的直接结果。

现在 $B=C_{jk}$ 时将它分成条件数据上模长至多一的一项和 $X_jX_k$。上式右边的绝对值因而至多
$$
 C N\big(\langle X_0 X_a\rangle+\langle X_0 X_a X_j X_k\rangle\big)
                 \le C m .
$$
末步由三种 $W$ 的和及[四腿估计](leg.md)。$B=1$ 时只需第一项。这就证明复圆盘中的界。

在半径缩小一半的实段上截 Taylor 到 $C_1 L$ 阶，尾项至多一，故多项式在实段上一致有界。此处零是内点，导数界只花一次次数。具体地将区间缩放为 $[-1,1]$，令 $P$ 为截断式，$n$ 为次数。$w^n P((w+w^{-1})/2)$ 为次数至多 $2n$ 的多项式，在单位圆上有界，故半径 $1+1/n$ 内模至多常数乘 $(1+1/n)^{2n}$，用外域最大模原理即可。对 $w=\mathrm i$ 用 Cauchy 估计得 $|P'(0)|\le C n$。恢复实段，$|f'(0)|\le C L$，即 (4)。

## 四　不作长边迭代时的精度

在原环面上直接将 (4) 用于[局部方程第二节](leg.md)中的累积量。因为实际求和只过六条强边，$|\delta|\le3$，用 $G=(b\mathcal L)^{-1}$ 及[大分量窗口式 (3)](mass.md)得到
$$
 b\mathcal L_j R_{jk}=
       \mathbf1_{j=0}w_k-D_j G(j-k)+O(L/\sqrt N).
$$
所有误差在窗内一致。取 $r=\lfloor N^{1/4}/\sqrt L\rfloor$，对 $|z|_\infty\le\gamma\sqrt N/2$ 用[对角测试式 (3)](diagonal.md)。第零行贡献为 $O(1/\sqrt N)$，由[大分量窗口第三节](mass.md)的零行一阶矩估计。故
$$
           |D_z-D_z^*|\le C(1/r+rL/\sqrt N)
                          \le C N^{-1/4}\sqrt L .
$$
取体积极限，用 $D_z=\mathbf1_{z=0}+2 S_a(z)$ 得 (1)。有 $g(a)\ge N^{-20}$ 时，[大分量窗口第三节](mass.md)的 $d_M$ 估计对整个剩余盒有效，取 $\rho=\sqrt N$ 即得较强误差。

## 五　若有有序分支的右端

取欧氏半径 $R\to\infty$，$R=o(N^{1/8}L^{-1/4})$。由 (1)、(3) 和 $\sum_{0<|z|\le R}|z|^{-2}\sim4\pi_{\rm c}R$，
$$
     \sum_{|z|\le R}S_a(z)=
            (16 b/\pi_{\rm c}+o(1))R .                               \tag{5}
$$
这在上述全部温度和 $|a|_\infty\ge\sqrt N$ 上一致。对固定的大 $N$，若 $R\le c_2N^{1/8}L^{-1/4}$ 且 $R\ge1$，由 (2) 已有下界 $cR$。

假设 $(\alpha,\theta)$ 重入，取含 $\alpha$ 的有序分支的右端 $r_*$。对 $\alpha<\tau<r_*$，有限盒中把 $\partial_{\log\beta}\log g(a)$ 的格点和删去以 $0,a$ 为中心的两个半径 $R$ 球，记剩下的和为 $I_{a,V}$。则
$$
 \limsup_{|a|\to\infty}\limsup_{V\to\infty}
       \int_\alpha^\tau I_{a,V}\frac{d\beta}{\beta}
       \le 2\log\frac{m_*(\tau)}{m_*(\alpha)}
                           -2cR\log(\tau/\alpha) .                  \tag{6}
$$
确实 $\theta<NG_0$，整个积分区间二点不可和。未删前为端点对数差。固定 $N,a$ 后，有限周期二点在该紧温区有一致正下界（可保留一条固定符号路径，或用[球面分类](../continuity/sphere.md)的联合连续极限和严格正性）。因此有限个被删项可在积分内取极限。再用[纯态混合](../continuity/glue.md)和球面分类给 $g(a)\to m_*^2$，即得 (6)。最后令 $\tau\uparrow r_*$，右边趋负无穷。

因此重入要求余下位置既抵消随 $R$ 线性增长的正贡献，又在趋近右端时额外产生无界的负积分。本页尚不能控制比 (2) 中半径更大的全部位置。
