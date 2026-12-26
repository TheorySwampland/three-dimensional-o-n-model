# 强交换算子笔的解与角能量

**研究推导，待复核。** 三维自由 XY 在 $\beta_\chi$ 满足 [W](../normalization.md)。用[正半径的算子笔](../modular/pencil.md)与[外楔交的弱虚移](../atlas/pencil.md)，**另假设**该笔的 $B,C$ 有强交换的自伴实现。精确地，在重数空间 $\mathcal V$ 的共同谱表示中 $B,C$ 的形式由实乘子给出，$\mathcal D$ 是 $C$ 的形式域。可只在含全部 $u(z)$ 的约化部分作谱计算，最后带形状的结论则取整个空间的强交换假设。未从 W 证明这一前提。

设
$$
   B=2b,\qquad C=b^2+c^2,\qquad c\ge0,\qquad \nu=3/2-\Delta .
$$
$c$ 实由 $\tau^2+\tau B+C\ge0$ 对实 $\tau$ 成立。写 $E$ 为 $(b,c)$ 的共同谱。取 $U(s)=u(is)$，$\Re s>0$，$U(s)$ 当 $s>0$ 时按[楔模共轭](../atlas/limit.md#不必选择子列)为实向量。该共轭 $j$ 将 $b$ 变号，保持 $c$。

## 谱解

存在唯一的 $jw=w\in\mathcal V$，$\|w\|\le1$，$E(c\ge1)w=0$，使
$$
 \boxed{\quad
  U(s)=G_{b,c}(s)w,\qquad
  G_{b,c}(s)=
   \frac{\Gamma((s+1-ib+c)/2)\Gamma((s+1-ib-c)/2)}
        {\Gamma((s+1+\nu)/2)\Gamma((s+1-\nu)/2)}
       \quad(\Re s>0).
       \quad}                                                     \tag{1}
$$
乘子在 $c\ge1$ 处取零即可。令 $d\omega(b,c)=\langle w,E(db,dc)w\rangle$，它对 $b$ 反号不变。实边上
$$
 \boxed{\quad
   \frac{\|u(-t)\|^2}{\cosh(\pi t)+\cos(\pi\nu)}
       =\int\frac{d\omega(b,c)}
                    {\cosh(\pi(t-b))+\cos(\pi c)}
                  \quad\text{几乎处处}.
       \quad}                                                     \tag{2}
$$
两式均保留可能的零半径漏失。

由弱虚移测试共同紧谱段内全部向量，
$$
     U(s+2)=\frac{(s+1-ib)^2-c^2}{(s+1)^2-\nu^2}U(s)
$$
在该段上成立。取 $|b|,c\le n$，先限于 $\Re s>n+1$。Gamma 递推给 $G$ 同一等式，且它和倒数在该段上一致有界。事实上当 $|s|$ 大时，右半平面的 Stirling 公式给出
$$
              G_{b,c}(s)=(s/2)^{-ib}(1+O_n(1/|s|)).
$$
其余紧片由无零极点及连续性。于是 $G^{-1}U$ 在该谱段全纯、有界、二周期，按周期延伸至整个平面后为常向量 $w_n$。在正实轴 $s\to\infty$ 时 $|G|\to1$ 一致，得 $\|w_n\|\le1$。各段相容，得到 $w$ 及其实性。

处置可能的极点时，直接使用朝小 $s$ 的递推。对每个固定 $s$，除去谱乘子分母消失的集合，即可由 $U(s+2k)$ 逐步还原 $U(s)$。这些例外在每个固定 $(b,c)$ 的 $s$ 平面上是离散集。因此对二维 Lebesgue 几乎处处的 $s$，谱投影意义下有 $U(s)=G(s)w$，此句暂保留 $c\ge1$。若 $c>1$，在 $s=c-1+ib$ 有真正的简单极点，分母两枚 Gamma 在此均正则且非零，分子另一枚为 $\Gamma(c)$。在 $c=1$ 时该极点在实部零的边上。两种情形下 $|G|^2$ 对包含该点的任意开圆盘交右半平面的面积积分均无穷。按可数圆盘穷竭，Tonelli 与 $\|U(s)\|\le1$ 迫使 $\omega(c\ge1)=0$。又在 $c\ge1$ 的每个紧段 $U$ 已在右方开片消失，所以全片消失。在 $c<1$ 的各紧谱段没有极点，解析延拓给每个 $s$ 的 (1)，随后作谱穷竭。

取 $s\to it$，先在 $|b|\le n,\ c\le1-1/n$，此处可逐点取边值并有局部一致界。由[边值收敛](../atlas/causal.md#有方向的嵌入)，在范数 Lebesgue 点逐段成立，作谱穷竭即可。Gamma 反射公式给
$$
 \left|\Gamma((1+ix+c)/2)\Gamma((1+ix-c)/2)\right|^2
          =\frac{2\pi^2}{\cosh(\pi x)+\cos(\pi c)} ,
$$
故有 (2)。

## 真实角能量上的一次项

仍在强交换条件下，$b$ 与[标准化形状](../modular/shape.md)的有界 Borel 乘子强交换。确实 $\mathcal D\subset\operatorname{Dom}b$ 且按 $b$ 图范数为核心，截 $C$ 的谱即可。$\Phi_f$ 保持 $\mathcal D$，在该核心用[形状等式 (1)](../modular/shape.md#结论)得到 $b\Phi_f=\Phi_f b$，故推广到整个算子域，继而到生成的有界 Borel 函数。

在 $w$ 中读取 $(\sigma,-b)$ 的联合谱律 $\rho_w$，$\sigma$ 为光面形状。则[外楔交在过去无穷的标准部分](../atlas/spectrum.md#结论)压到一次空间上的联合律 $\eta$ 满足
$$
           \boxed{\qquad
        d\eta(\sigma,\lambda)=e^{\pi\lambda}\,d\rho_w(\sigma,\lambda).
                   \qquad}                                       \tag{3}
$$
所以标准部分的质量为 $\int\cosh(\pi b)\,d\omega\le1$。并且 $\eta$ 几乎处处的角形状二阶矩恰为一。即在这份压缩上，标准部分在射影无穷方向没有能量原子。此结论仍未断言标准部分占满。

证明 (3) 时，对实 $Y\to\infty$ 有范数收敛
$$
             U(Y)-(Y/2)^{-ib} w\longrightarrow0 .
$$
在紧谱段已由 Stirling 公式证明。对 $0\le c<1$ 和实 $Y\ge2$，Euler 积分使分子模至多为把 $b$ 换零后的分子，该商按同一渐近在 $0\le c\le1$ 一致有界，故可撤去紧谱段。对任意 $F\in C(\Sigma)$，取 $Y=T e^v,Z=T e^r$，$v,r$ 为实常数。于是
$$
   \lim_{T\to\infty}\langle U(Y),F(\sigma)U(Z)\rangle
       =\langle w,F(\sigma)e^{-ib(r-v)}w\rangle .
$$
由[贴边联合律 (3)](../atlas/spectrum.md#结论)及 Fourier 唯一性即得 (3)。光面形状在正半径上按定义方差一，所以 $\rho_w$ 在该 Borel 集上集中。由[角形状缺失二阶矩的公式](../atlas/spectrum.md#两个切面的归一)，即得无穷方向的断言。

这里没有把 $b,c$ 的投影穿过物理质量算子。仅凭正半径内部的微分表达，无法断言不同谱段下的零端边界条件也各自独立。下一步从 (2) 得[一次项的谱隙判据](gap.md)。
