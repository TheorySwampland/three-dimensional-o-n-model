# 无序 XY 的阈下端质量矩阵

**条件推导，待复核。** 采用[单流热质量阈值](../thermal/edge.md)的三维自由 XY 列。假设临界标准柱曲率一致有界，$Rm_{\rm ax}(\beta_R)\to\mu$，$0<\mu_0\le\mu\le A$。取任何具有[完整二点质量表示](heating.md#结论)的极限，按[全频估计 (2)](../thermal/symbol.md#结论)，横向乘子的质量测度 $\rho$ 的支撑下端为 $2\mu$。在临界点 $\mu=0$ 不使用下面的估计。

## 结论

给定 $0<\delta\le1$，$d=2\mu+\delta$。则对 $n\ge0$ 有
$$
    \boxed{\quad
       \int_{[2\mu,d]}\left|\sum_{l=0}^n a_l M^{2l}\right|^2d\rho(M)
          \ \ge\
          \exp\!\left[-C(n+1)\delta^{-1}\log(e/\delta)\right]
                                \sum_{l=0}^n |a_l|^2 .
      \quad}                                                       \tag{1}
$$
$C$ 只依赖两质量界和柱输入。把变量换成 $(M^2-4\mu^2)/(d^2-4\mu^2)$ 也成立，因逆变换 $M^2=4\mu^2+(d^2-4\mu^2)u$ 在系数范数上至多付 $C^{n+1}$。因而在各个这样的正质量极限中，紧靠 **$2\mu$ 上方** 的任意开段 $(2\mu,2\mu+\delta)$ 都有正对数容量的谱支撑。删去任意 $n$ 个质量附近半径 $\exp[-C'(n+1)\delta^{-1}\log(e/\delta)]$ 的区间后，剩余质量仍至少为该半径，允许增大 $C'$。所用[对数能及删点推论](capacity.md#从多项式到质量分布)只需要 (1) 和 $\rho([0,d])\le C_A$。

具体地，单一 $n=0$ 不排除极端稀疏的原子质量。本页用[两次平滑与局部多项式](capacity.md#多项式和两次平滑)保留所有次数，并采用[带质量的端点权](../thermal/sharpen.md#低角频的端点权)使 (1) 中阈宽的代价与原来的单个能窗同阶。不要求临界磁场在这列的点谱下端保留权重。

## 交换子与读数窗

用[缩小带荷片给出的交换子](../thermal/weight.md#选取外态)，保留原来的定标。由[两种排序的支撑](../thermal/sharpen.md#交换子两端各自的支撑)，有光滑有界的 $C(Y)$，$Y=(t,x,y)$，满足
$$
       |C|\le C_A,\quad
       C=0\ \text{于 }\max(|x|,|y|)>|t|+a\delta^2,\qquad
                      \int C(t,x,y)\,dx\,dy\ge c_A\delta^{40}
$$
且最后的积分为常数。记 $q=(\omega,k,h)$，$s(q)=\omega^2-k^2-h^2$。在
$$
          \mu+\delta/50-\sqrt{\mu^2+k^2}<\omega<d
$$
内，$\widehat C$ 是只含第一种排序的测度，指向正能量 $\omega\ge2\mu$。在此区内有
$$
      \int |P(s(q))|\,d|\widehat C|(q)
             \ \le\ C_A\left(\int_{[2\mu,d]}|P(M^2)|^2
                                         \,d\rho(M)\right)^{1/2}
             =: C_A\lambda_P .                                     \tag{2}
$$
说明这里使用质量测度而非轴向谱。原坐标法向真空平方谱为
$$
            \frac{|p|^2}{2\sqrt{M^2+|p|^2}}\,
                     d\rho(M)\frac{d^2p}{(2\pi)^2},
                 \qquad E=\sqrt{M^2+|p|^2}.
$$
这是[完整离零核](heating.md#结论)在正时间的空间 Fourier 和时间 Laplace 表示，由联合谱唯一性即可识别。缩小片所用新坐标将能动量除回原单位后，平方谱另乘 $(\delta^2)^4$，可以略去。与另一端有一致范数界的向量作 Cauchy–Schwarz 即得 (2)。

取
$$
   j=\lceil B(n+1)\log(e/\delta)\rceil,\qquad
   N=\lceil D j/\delta\rceil,\qquad \epsilon=c_*\delta .
$$
$D,B$ 为稍后选的固定大数。取[两阶乘子](../thermal/sharpen.md#两个截止阶数)中的 $\eta$，仅把第一份正弦的幂提高，写为
$$
   M_*(v)=\eta(v)
       \operatorname{sinc}(v/(48j))^{10j}
       \operatorname{sinc}(v/(16N))^{4N},\qquad
   Z_*(v)=(\mathbf1_{[-K_0j,K_0j]}*M_*)(v)\big/\int M_* .
$$
$\eta(0)=1$，$\eta\ge0$，$|\eta(v)|\le C e^{-c|v|^{3/4}}$，$\operatorname{supp}\widehat\eta\subset[-1/4,1/4]$。两乘子频率支撑都在 $[-1,1]$。仍有 $\int M_*\ge c$，$0\le Z_*\le1$，$|v|\le K_0 j/2$ 时 $1-Z_*(v)\le C4^{-j}$，只需 $K_0$ 充分大。第二份正弦幂仍给
$$
             \int |v|^l(M_*+Z_*)\,dv\le Cj(CN)^l
                                           \quad(0\le l\le N+2).
$$
记 $\varphi$ 为 $M_*(\epsilon t)Z_*(\epsilon x)Z_*(\epsilon y)$ 的 Fourier 变换，卷积常数按[扩维波的约定](capacity.md#多项式和两次平滑)。则
$$
                |(\varphi*\widehat C)(0)|\ge c'_A\delta^{39}.
                                                                    \tag{3}
$$
确实把两份 $Z_*$ 换成一时由空间积分得到右端。在 $|\epsilon t|\le K_0 j/4$ 用锥宽和平台误差，其余时间用第一份正弦幂的尾，合计至多 $C_A\delta^{-3}4^{-j}$，$B$ 充分大即得 (3)。

## 多项式作用的代价

取 $P(s)=\prod_{i=1}^n(1-s/s_i)$，$s_i\in[4\mu^2,d^2]$。按[扩维波](capacity.md#波方程上压低角频)的同一式读 $W$，用
$$
            \xi(q)=\varphi(q)/P(s(q)),\qquad
                 \eta_P=\mathcal F^{-1}\xi
$$
代替那里的两窗。$c_*$ 取足够小使 $\xi$ 只在 $|s(q)|\le2\mu_0^2$ 上除法，故在所需的频率盒的固定复邻域，$1/P$ 至多 $C^{n+1}$。于是 $W(0,0,0)$ 仍恰为 (3) 中的读数。

对低角频，窗的矩界及解析因子的 Cauchy 估计给
$$
            \|\nabla^l\xi\|_\infty
                       \le C^{n+1}(j/\delta)^3(C N/\delta)^l
                                          \quad(l\le N+1).
$$
取[两条固定长度的类时线](../thermal/sharpen.md#固定长度的类时线段)。由于 $\epsilon$ 的选择，沿轴及其 $\epsilon$ 卷积邻域只见 (2)。轴上 $W$ 及任一一阶导数 $f$ 满足
$$
       |\partial^l f|\le e^{C N}\lambda_P (C N/\delta)^l
                   \mathbf1_{\{\omega\ge2\mu-\epsilon\}},
                   \qquad l\le N .
$$
对偶数阶 $z$ 导数使用波方程，奇数阶只需考虑 $f$ 已含一次 $z$ 导数的情形。用[低角频的端点权 (6)](../thermal/sharpen.md#低角频的端点权)，在波回传所需的每个目标圆上，角频绝对值不超过 $N$ 的项的绝对和至多 $e^{C'N}\lambda_P$。该式的关键是圆心公式中非零轴段只在最后 $O(\delta)$ 部分，故第 $l$ 阶的 $(C N/\delta)^l$ 被端点权补回 $\delta^l$。

对高角频，先给独立于 $D$ 的时间尾。$|\alpha|\le2n$ 时有
$$
        |\partial_Y^\alpha\eta_P(Y)|
           \le C^{j}(1+\delta|t|/j)^{-5j}
                                  e^{-c(\delta |t|)^{3/4}} .       \tag{4}
$$
确实 $\widehat{Z_*}$ 的 $L^1$ 范数至多 $C j$。对 $\omega$ 频率导数，把至多 $5j$ 次分给解析因子及第一组的 $10j$ 份均匀卷积，每次付 $C j/\delta$。再把任意 $l$ 次导数分给解析因子及 $\widehat\eta$，付 $(C/\delta)^l(l!)^{4/3}$。由原 $\eta$ 的尾和紧频支撑，这里 $\widehat\eta$ 的 $L^1$ 导数界即取 Fourier 积分的绝对值所得。第二组只用卷积质量一。照[两次平滑 (6)](capacity.md#多项式和两次平滑)分部积分并优化 $l$ 即得 (4)。

把 $P(\mathcal D)$ 分部积分到核和窗上，令 $h_0=j/(j+|t|)$，物理复半径取 $jh_0$，角度及参数取 $h_0$。目标圆及其所用的变换系数乘半径有共同上界。由[核的复半径估计](capacity.md#高角频不付多项式的阶乘代价)，$l\le2n$ 阶物理导数与 $j$ 阶角导数的核代价至多
$$
     (Cj)^j h_0^{-j-l-1} e^{C\delta\sqrt{1+|t|}} .
$$
平方根指数中的 $\delta$ 来自锥宽 $a\delta^2$。用
$$
    h_0^{-1}\le\delta^{-1}(1+\delta|t|/j),\qquad
                        \delta^{-2n-1}\le e^{3j}
$$
和 (4)，余下时间积分及锥截面只付 $C\delta^{-3}$。故 $f$ 的 $j$ 次角导数至多 $C\delta^{-3}(Cj/\delta)^j$。所有高于 $N$ 的项的绝对和至多
$$
                  C N\delta^{-3}(C/D)^j .
$$
先固定 $D$ 足够大，再固定 $B$ 足够大，这项小于 (3) 的任意指定小常数倍。

用[零处的圆盘公式](../thermal/propagate.md#回到零频率)，(3) 迫使 $e^{C N}\lambda_P\ge c''_A\delta^{39}$。按[正交多项式的系数界](capacity.md#从多项式到质量分布)展开一般多项式，根距零至少 $4\mu_0^2$，遂得 (1)。

**匹配时的读法。** 若另一列模型的分离真磁通二点在统一长度及振幅下与这样的 XY 极限相同，它的有限质量测度也必须经相应换算满足 (1)，任何局部接触项均不可改变此要求。仅有另一侧每个固定理论的[正容量结论](capacity.md#结论)，在改模型参数后常数可能发散，不足以推出匹配所需的一致界。
