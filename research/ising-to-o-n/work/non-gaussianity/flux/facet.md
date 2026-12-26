# 外圈预测过大时分面的读数

**研究推导，待复核。** 取[逐表预测](slide.md)的三维零场模型、$\beta_*$ 的偶周期热力学极限和二荷纪录，$N=3,4$。本页不假定环带平移。若该页 (1) 有坏列，则在最小坏阶可以取一列归一化振幅多项式。它在近圈的预测矩有界，在远圈不消失，但所有分面乘积测试都看不见它。若分开几张面以后联合测试仍能看见它，则有一张面与内移一张整面的信息至少按坏比值的固定正幂增长。

以下允许测试直接读真自旋。分面时各面有空带，需要另行处理真正闭合的外圈。

## 坏列与分面

沿用该页 $M(l)=b_R(R/l)^{\rho_1}$，$1<\rho<\rho_1<3/2$，以及 $A_T,L_T,d$。取最小的 $k$ 使该页 (1) 对某个固定偶数 $p\ge2$ 没有统一上界。令
$$
    \Phi=\max\left\{1,\
         \sup_{|T|=k,\ 16d\le u\le R}
             \frac{\|\mathbb E[A_T\mid\mathcal F_u]\|_p}{M(u)L_T}\right\}.
$$
在 $\Phi\to\infty$ 的纪录上选取得至少一半的 $T,u$，首点平移到零，写
$$
                   Z=\frac{A_T}{\Phi M(u)L_T}.
$$
若[外圈一次矩 (1)](appell.md#所需的估计)失败，则一定有这样的 $k$，因为逐表估计本可[逐树求和](slide.md#吸收与位置求和)。

取 $0<\delta<1/8$。用 $n_i$ 表六个带号坐标单位向量，可只用其中几枚。第 $i$ 块 $C_i$ 要求
$$
    x\in C_i\ \Longrightarrow\
      n_i\cdot x\ge u,\qquad
      n_l\cdot x\le (1-\delta)u\quad(l\ne i).
$$
各 $C_i$ 有限，允许任意形状和大小。记 $X_i=s_{C_i}$，各自内移的真平面为
$$
     Y_i=s_{\{x:n_i\cdot x=\lfloor(1-\delta/4)u\rfloor\}} .
$$
用 $\pi_i,\nu_i$ 表 $X_i,Y_i$ 的边缘，$\mathcal I_i=I(X_i:Y_i)$。写
$$
     T_i(m)=\Pr\!\left\{\log\frac{d\mathcal L(X_i,Y_i)}
                                    {d(\pi_i\otimes\nu_i)}(X_i,Y_i)>c_\delta m\right\},
$$
$c_\delta>0$ 固定足够小。有限块的条件密度由 Gibbs 性存在。

有
$$
 \begin{gathered}
     \frac12\le\|\mathbb E[Z\mid\mathcal F_u]\|_p,\qquad
     \|\mathbb E[Z\mid\mathcal F_{\lfloor u/2\rfloor}]\|_p\le C,\\
     \sup_{|f_i|\le1}
       |\mathbb E Z\prod_i f_i(X_i)|\le C\Phi^{-c}.
 \end{gathered}                                                     \tag{1}
$$
另外，任取 $0<\sigma<2/(p\rho_1)$，令 $m=\lfloor\Phi^\sigma\rfloor$，有
$$
 \boxed{\qquad
    \big\|\mathbb E[Z\mid (X_i)_i]\big\|_1
       \le C\Phi^{-c}
           +C\sum_i T_i(m)^{1-1/p}.
      \qquad}                                                       \tag{2}
$$
$c>0$ 可依赖所用参数。因 $T_i(m)\le(\mathcal I_i+1/e)/(c_\delta m)$，若 (2) 左侧有正下界，则 $\max_i \mathcal I_i\gtrsim\Phi^\sigma$。还可取端点 $\sigma=2/(p\rho_1)$，把 $m$ 改成 $\lfloor c_*\Phi^\sigma\rfloor$，$c_*>0$ 可依赖给定的一次矩下界，见末段。更强地，至少一份真实信息密度超过 $c_\delta m$ 的概率有正下界，面可以随尺度不同。这里没有从远圈的 $p$ 阶下界直接推断它的一次矩有下界。

## 短移的平均

最小性允许在[小外圈替换 (3)](slide.md#给每枚近簇换成小外圈)及[平移碰撞估计 (4)](slide.md#平移平均的碰撞)中只用低阶结论。两式本身不使用环带平移。由前式立刻有
$$
                 \Phi\lesssim(u/d)^{\rho_1}.
$$
所以 $d=o(u)$，从定义即得 (1) 首行。写 $U=\mathbb E[Z\mid\mathcal F_{\lfloor u/2\rfloor}]$。

取 $a=\lfloor c_0\delta u\rfloor$，$c_0$ 为下文所用的充分小绝对常数。用 $h\asymp a/m$，于是 $d=o(h)$。对任何确定权 $\lambda$，支在 $Q_a$，$\sum|\lambda|\le C$，$\max|\lambda|\le C h^{-3}$，以及只读 $\bigcup_i C_i$ 的 $|F|\le1$，有
$$
 \left|\sum_y\lambda_y\,\mathbb E[(\tau_y Z) F]\right|
              \le C m^{\rho_1}\Phi^{-2/p}.                         \tag{3}
$$
确实对每个移位用小外圈替换 $A_T$ 为 $B_T$，再用碰撞估计。后者允许这样的权。把绝对权归一到总质量一，不足的质量可用 $Q_a$ 均匀权补足，再并入有界的逐位置系数。其证明最后的行平方积分用 $M(h)$ 归一，在半径 $h$ 内由权高度支付，外面由总质量支付。其余各步只要求平移点都在 $Q_{R/8}$，故得到 $C (u/h)^{\rho_1}\Phi^{-2/p}$。右侧按 $\sigma$ 的选择有严格幂节省。

## 独立移动各面

对 $|F|\le1$，记
$$
  L(y_1,\ldots,y_s)=
   \mathbb E[Z F(\tau_{y_1}X_1,\ldots,\tau_{y_s}X_s)],
                          \qquad y_i\in Q_a ,
$$
$s\le6$ 为面数。所有这些式子里 $Z$ 可换成 $U$，故 $|L|\le C$。固定其余位置，只把 $y_i$ 当作变量。则在整个整数盒 $Q_a$ 上，$L$ 一致逼近一份各坐标次数至多 $m$ 的多项式，误差至多
$$
           C e^{-c m}+C T_i(m)^{1-1/p} .                            \tag{4}
$$
若 $F=\prod f_i,\ |f_i|\le1$，则只需首项。

具体地，用第 $i$ 根带号轴作时间。在 $Y_i$ 内侧取另一张整面 $W_i$，高度为 $\lfloor(1-\delta/2)u\rfloor$。$U$ 及其余各块都在 $W_i$ 的内侧，移动后的 $X_i$ 在同样移动后的 $Y_i$ 外侧。记两个未移平面间距为 $l\asymp\delta u$。由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，从移动后 $Y_i$ 上原编号的函数传回 $W_i$，是
$$
                        U_w T^{l+b},\qquad y_i=(b,w)
$$
的层转移，记号同[短移](facing.md#同指数的短移)，$b$ 为带号法向位移。由该页的联合谱锥，这个转移在 $L^2\to L^2$ 范数中可由次数至多 $m$ 的多项式以 $C e^{-c_1m}$ 精度一致逼近。事实上对 $e^{-lE}$ 后面的 $e^{-bE+\mathrm ik\cdot w}$ 展开到 $m$ 次，$|-bE+\mathrm ik\cdot w|\le C a E$，取 $C a\le l/4$ 即可。$T=0$ 的谱部恒取零。对乘积测试只需从 $X_i$ 先得到 $f_i$ 在 $Y_i$ 上的条件平均，其二阶范数至多一。另一侧 $U$ 乘其余测试也有二阶界，得 (4) 首项。

一般联合测试写出 $X_i$ 给定 $Y_i$ 的密度 $K_i(x,Y_i)$，参考为 $\pi_i(dx)$。在用转移以前，把它截成
$K_i^0=K_i\mathbf1_{\{K_i\le e^{c_\delta m}\}}$。
每一移位的截去部分在实际概率下的质量均为 $T_i(m)$，乘 $|U|$ 后用 Hölder 至多损失 $C T_i(m)^{1-1/p}$。保留部分对每个固定 $x$ 用上述转移逼近，另一侧为 $U$ 乘上第 $i$ 槽固定为 $x$ 的 $F$。误差按 $x$ 平均至多为
$$
 C e^{-c_1m}\int\|K_i^0(x,\cdot)\|_{L^2(\nu_i)}\,d\pi_i(x)
                 \le C e^{-c_1m+c_\delta m/2}.
$$
这是 (4)。截断总在各自一张面上做，不需要相乘几张截断密度。

## 从分变量的近似回到同一次平移

说明如何将 (4) 的误差保持在常数倍。只在区间中央再现多项式，这使所需的网格宽度为 $a/m$。

先设一维多项式 $P$ 次数至多 $n$，在 $[-a,a]$ 的所有格点上模至多一，$n/a$ 充分小。则
$$
 \sup_{|x|\le a/2}|P(x)|\le 2,\qquad
 \sup_{|x|\le a/3}|P'(x)|\le C n/a .
$$
确实用 $n+1$ 枚间距至少 $a/n$ 的格点作 Lagrange 插值，有 $|P|\le e^{C n}$ 于整个连续区间。各基函数的分母至少为 $(a/n)^n j!(n-j)!$，分子至多 $(2a)^n$。对 $|x_0|\le a/2$，将 $P$ 乘以
$(1-(x-x_0)^2/(4a^2))^{C_0 n}$，取整数 $C_0$ 充分大，得到 $Q$。在 $|x|\ge3a/4$ 时 $|Q|\le1$。否则若 $|Q|$ 在内区达到全局最大值，按 Bernstein 多项式导数界，它与最近格点的值相差至多 $C(n/a)\sup|Q|$。故 $|P(x_0)|=|Q(x_0)|\le2$。第二式再用一次 Bernstein。常数多项式直接成立。

对一维格区间上的表 $f$，令 $b=\lfloor a/4\rfloor$，考虑圆上的偶函数 $f([b\cos\theta])$，方括号取最近整数。以 $2\mathcal K_{2m}-\mathcal K_m$ 作卷积，其中 Fejér 核 $\mathcal K_m$ 的乘子为 $(1-|j|/m)_+$。结果按 $b\cos\theta$ 写回，给出次数至多 $2m$ 的代数多项式。把所得算子记为 $P_m$，一致范数至多三，输出区间为 $[-b,b]$。对次数至多 $m$ 的多项式 $f$，上面的中央导数界和该核精确保留前 $m$ 阶给出
$$
       \|P_m f-f\|_{\infty,[-b,b]}
          \le C(m/a)\|f\|_{\infty,[-a,a]\cap\mathbb Z}.
$$
由 (4)，每一坐标上 $P_m-1$ 作用于 $L$ 的一致范数，至多是 (4) 及 $C m/a$ 之和的常数倍。这里 $1$ 指在格点上限到较短的区间。各坐标依次用 $P_m$，用原始 $L$ 上的单次差及其余 $P_m$ 的算子范数望远镜，维数至多十八。得到一份联合多项式，在较小格盒上一致误差为
$$
       C(e^{-cm}+m/a)+C\sum_i T_i(m)^{1-1/p},
$$
乘积测试无末项。限制到对角线 $y_1=\cdots=y_s=y$，各坐标次数至多 $12m$，在 $Q_b$ 上一致有界。

对这份三维多项式，原点值可以 $Q_b$ 上满足 (3) 权要求的线性组合再现，误差 $O(1/m+m/a)$。具体在每一坐标用刚才的算子，输入区间为 $[-b,b]$，次数参数为 $12m$，只在 $\theta=\pi/2$ 读出，卷积只保留 $|\cos\theta'|\le1/2$ 的输入角。删掉的部分因离卷积中心固定距离，核绝对积分至多 $C/m$。剩余输入角处，每枚格点的原像长度至多 $C/b$，核峰至多 $C m$，故每枚权至多 $C m/b$，全表绝对和至多三。逐坐标再现给出所称权及误差。

由此将 $L(0,\ldots,0)$ 换为对角线平均，后者正是 (3)，平移取反号。总上界为
$$
 C\left(m^{\rho_1}\Phi^{-2/p}+m/a+1/m\right)
            +C\sum_i T_i(m)^{1-1/p},
$$
乘积测试无末项。由 $u\gtrsim\Phi^{1/\rho_1}$ 和 $\sigma<2/(p\rho_1)$，得 (1) 和 (2)。信息密度的负部均值至多 $1/e$，故有开头的互信息推论。若一开始已有联合预测一次矩的固定正下界，在端点取 $m=\lfloor c_*\Phi^{2/(p\rho_1)}\rfloor$，令 $c_*$ 充分小仍保证 $m/a$ 足够小、$h\ge C_0d$，且首三项之和小于该下界的一半。于是同样得到信息密度的尾下界。
