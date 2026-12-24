# 全温区的能量方差与横向单点估计量

取[开链分段](visit.md)的三维单位球面铁磁，固定 $3\le N<\infty$，$\beta$ 在任意正紧区间 $J$，齐次场 $hX$，$0<h\le1$。记 $U=\sum_{i\sim j}s_i\cdot s_j$，无向边计一次，$V=L^3$ 为偶周期立方体体积。本页为研究推导，待复核。

## 结论

对任意 $0<\gamma<1/23$，

$$
        \boxed{\quad
          \limsup_{L\to\infty} V^{-1}\operatorname{Var}_\mu U
                         \le C_{N,J,\gamma}h^{-1+\gamma}.
               \quad}                                                \tag{1}
$$

这里不要求零场磁化下界。原单元的[高斯长度变量法 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#结论)已在全温区给出更强的 $Ch^{-2/3}$，相应的零场能量温度指数为 $1/5$，[零磁化点的变温指数](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md#结论)为 $3/314$。在[有序紧集内部](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md)已有常数上界。此处记录另一种证明，其中单轴近邻估计也用于[可见边减弱](bond.md#减弱可见坐标的边强)。

核心是从单轴横向投影的条件密度恢复每点星形能量的均值。只需次数对数增长的多项式，且在 $[-1,1]$ 上只损失次数的固定幂。横向投影始终留出两根隐轴。

## 加上相距一步的读数

记 $Y$ 为一根未用的横轴。令 $P$ 为实奇多项式，$Q$ 为实偶多项式。以 $B\ge1$ 控制两者在 $[-1,1]$ 上到二阶的范数。取

$$
      F_i=\beta P(Y_i)\sum_{j\sim i}Y_j-Q(Y_i).
$$

则对 $0<\gamma_0<1/23$，

$$
  \limsup_L\frac hV \operatorname{Var}\sum_i F_i
                         \le C_{\gamma_0} B^2 h^{\gamma_0}.            \tag{2}
$$

给出对[访问分段证明](visit.md)的改动。把 $\sum F_i$ 除以 $B$，其对 $Y_i$ 的偏导是 $Y_u$ 乘有界系数的有限和，$u=i$ 或 $u\sim i$。系数只读 $Y$ 的绝对值，因奇多项式除以自变量后有界。于是分部后短链、段内起伏和小 $m_i$ 三项不变。在该文 (7) 中，$Y_iY_j$ 现在换成 $Y_uY_v$，$v=j$ 或 $v\sim j$，仍能先给定绝对值用符号正性放宽。证明其右端改成 $C\sqrt n\log^C(2n)$ 即可。

照该文先得到 $Y_u,Y_v,Z_i,Z_j$ 的四标签配对权，$Z$ 路的长度在 $[1,2n]$。若 $u\ne i$，加一份 $ui$ 的 $Y$ 色副本，原标签 $Y_u$ 在其配对中的位置交给新半边，在 $i$ 将另一端配给新标签 $Y_i$。对 $v,j$ 同样操作。新副本用最后的标号，次序固定，因而即使两次用了同一条格边也可还原，$Z$ 路不变。若这些点和它们的入射副本总数至多为 $K$，新旧权的比至少为 $c(1+K)^{-C}$，只计至多两个边阶乘、至多四个点分母及固定边强。其余图的总权至多 $C e^{-K}$，因为增大相关的全部边强和场为原来的 $e$ 倍，放宽路径限制后所得有界自旋四点的分子除以旧配分至多为常数。这里点度数包含场腿。固定 $i$ 后只有 $O((1+n)^3)$ 个可能的 $j$，取 $K=C_0\log(2+n)$ 即可。再用该文 (7) 得所需界。

最后仍用 $\tau=h^{1/23}$ 和 $n=\lceil\tau^{-10}\rceil$，并吸收对数得 (2)。

## 单点恢复

给定点 $i$ 外部，令

$$
    H=h e_X+\beta\sum_{j\sim i}s_j,\qquad
    a=H\cdot e_Y,\qquad E_i=s_i\cdot H .
$$

单点条件权为 $e^{H\cdot s}$，配分记为 $\Phi(H)$。$Y_i=y$ 的先验密度为 $w(y)=c_N(1-y^2)^{(N-3)/2}$。写

$$
  g_H(y)=e^{a y}\int_{S^{N-2}}
       e^{\sqrt{1-y^2}(H-ae_Y)\cdot u}\,d\sigma(u).
$$

$u$ 位于 $Y$ 的正交补。由球面对称，积分中根号只以偶次出现，所以 $g_H$ 关于 $y,H$ 为整函数，在任何固定复紧集上一致有界。对 $y$ 微分得

$$
  \int E_i e^{H\cdot s}\,d\sigma(s)
    =\int_{-1}^1 w(y)
          \frac{a g_H(y)-(1-y^2)g_H'(y)}y\,dy .
$$

零点的分子为零。令

$$
  L_1(p)=\int w(y)\frac{p(y)-p(0)}y\,dy,\qquad
  L_2(p)=\int w(y)(1-y^2)\frac{p'(y)-p'(0)}y\,dy .
$$

于是右边为 $aL_1(g_H)-L_2(g_H)$，多减的一次奇函数积分为零。对每个整数 $k\ge1$，在 $L^2(w)$ 中的次数至多 $k$ 多项式空间取 $L_1,L_2$ 的 Riesz 代表 $P_k,Q_k$，分别为奇和偶。它们的二阶以内一致范数至多 $C(1+k)^{C_N}$。确实 Markov 导数界给 $\|p'\|_\infty\le k^2\|p\|_\infty$，从最大模点出发可取长度 $c/k^2$ 的区间使 $|p|$ 至少为最大模的一半。该区间的 $w$ 质量至少为 $c_N k^{-(N-1)}$，故一致范数由二范数乘次数的固定幂控制。再用一次和二次导数界估 $L_1,L_2$，利用代表的二范数等于泛函范数，即得所述界。

用这两个代表定义 $F_i$。对任意固定复球 $|H|\le A$，

$$
  G_k(H):=\int (E_i-F_i)e^{H\cdot s}\,d\sigma(s),
       \qquad |G_k(H)|\le C_A 2^{-k}.                              \tag{3}
$$

上式中 $F_i=a P_k(y)-Q_k(y)$。用 $g_H$ 关于 $y$ 的 $k$ 阶 Taylor 多项式时误差恰为零。在 $|y|\le4$ 上作 Cauchy 估计，二阶以内余项在 $[-1,1]$ 至多为 $C_A(1+k)^2 4^{-k}$，吸收代表的多项式费用即得 (3)。

## 删点以保留整函数

令 $R_i=G_k(H)/\Phi(H)$，为 $E_i-F_i$ 的单点条件均值，$|R_i|\le C2^{-k}$。下证对有限周期盒

$$
            \operatorname{Var}\sum_i R_i
                       \le C 4^{-k} V M_L/h,                         \tag{4}
$$

其中 $M_L=\mu X_0$。要点是把单点分母先消掉，避免假设 $1/\Phi$ 在任意大复球上解析。

若 $i,j$ 不相邻且不同，删去这两个点的图律记为 $\mu_-$，写 $G_i=G_k(H_i)$、$\Phi_i=\Phi(H_i)$，其中 $H_i$ 为上述局部场。则

$$
 \operatorname{Cov}(R_i,R_j)
   =\frac{\mu_-[(G_i-\mu(R_i)\Phi_i)(G_j-\mu(R_j)\Phi_j)]}
          {\mu_-(\Phi_i\Phi_j)}.
$$

分母至少一。记 $B_i=G_i-\mu(R_i)\Phi_i$，则 $\mu_-(B_i\Phi_j)=0$，$\mu_-(B_j\Phi_i)=0$。故分子是 $\operatorname{Cov}_-(B_i,B_j)$ 加 $\mu_-(B_i)\mu_-(B_j)$，后一项可用 $|\mu_-B_j|\le C2^{-k}$ 及 $|\mu_-B_i|\le |\operatorname{Cov}_-(B_i,\Phi_j)|$ 控制。

以下细述两窗整函数估计。若两个函数分别只读两个星形邻域的自旋，且是各自局部场 $H_i,H_j$ 的整函数，在足够大的固定复球上一致上界为 $b_1,b_2$，则

$$
    |\operatorname{Cov}_-(F_1,F_2)|
       \le C b_1 b_2\sum_{x\sim i,\,y\sim j} K_-(x,y),
                    \qquad K_-(x,y)=\mu_-(Y_xY_y).                  \tag{5}
$$

在 $N=3$，按[二态矩阵 (1)](../../../ising-to-o-n/work/os/vector/qubit.md#结论)，两个坐标单项式总次数为 $l$ 时，协方差上界为 $C^l$ 乘两窗横向核之和，重复位置也允许。多元 Cauchy 展开，球半径取到足以支付 $C^l$ 及将局部场换成近邻和的费用即可。

在 $N\ge4$，先考虑两窗都只用 $X,Y$ 两个分量的单项式。此时[仿射单点权 (1)](../../../ising-to-o-n/work/os/vector/energy.md#仿射单点权)的证明给同样的 $C^l$ 界。为核对次数依赖，每个坐标写成 $2(1+s^a/2)-2$，总系数绝对和至多 $4^l$。所有正因子在 $[1/2,3/2]$ 间，使用前缀乘积时任一密度比至多 $3^l$，不读剩余一根横轴的符号。对正乘积的对数交叉比逐项相加只多 $l^2$，换回协方差可用两个正数之差至多为较大者乘对数差的绝对值，故全部费用仍是 $C^l$。

为从两轴传至整函数，先对每个次数 $d$ 的局部场单项式分别极化成 $(v\cdot H)^d$ 的线性组合，$|v|\le1$，系数绝对和至多 $d^d/d!\le e^d$。这是对每个因子取独立正负号，令 $v$ 为带号单位轴的平均，再乘所有符号之积取平均的公式。每个这样的幂只使用 $X$ 和一根横轴。若两窗所用的横轴不同，将第二根从 $Y$ 沿大圆 $Y_t$ 转到所需方向，切向单位轴记为 $Z_t$。对已展开成坐标单项式的第二窗微分，至多产生 $l$ 个读数，每个在第二窗恰有一个 $Z_t$ 因子，其余是 $Y_t$ 或 $X$，均值为零。第一窗把 $Y$ 写成 $Y_t,Z_t$ 的线性组合，费用至多 $2^l$。给定除 $Z_t$ 外的分量，其符号是零场铁磁 Ising。含第二窗的一枚 $Z_t$ 时，符号乘积的条件均值至多为该枚连到第一窗某个 $Z_t$ 的概率之和，因在符号随机簇上每簇标签数必须为偶。乘回绝对值时，保留这一对的振幅即可。于是每个乘积受两窗 $K_-$ 之和乘 $l$ 控制，这对标签重复也成立。沿长度至多 $\pi$ 的角度积分，连同两轴的起点界，全部费用至多 $C^l$。同样用足够大球的 Cauchy 展开即证 (5)。

删点核 $K_-(x,y)\le C K(x,y)$，其中 $K$ 是未删点的横向核。把删点看成孤立点，给定除 $Y$ 外的投影，恢复边后符号二点由 Ising 增边性只增，投影边缘的密度比在两个固定正常数之间即可。故 (3)、(5) 给出远点的协方差上界 $C4^{-k}\sum_{x\sim i,y\sim j} K(x,y)$。固定距离内直接用 $|R_i|$，再用 $\sum_y K(x,y)=M_L/h$ 及单点二阶矩一致离零，得 (4)。

## 汇总与跨温度的推论

$E_i-F_i-R_i$ 给定本点以外时均值为零，故不相邻的两个此类读数不相关，方差和至多 $C(1+k)^{C_N}V$。再用 $\sum E_i=2\beta U+hT_\Sigma$，其中 $T_\Sigma=\sum X_i$，$V^{-1}\operatorname{Var}T_\Sigma\le M_L/h$。于是对 $\gamma<\gamma_0<1/23$，(2)、(4) 给出

$$
    \limsup_L\frac hV\operatorname{Var}U
       \le C_{\gamma_0} (1+k)^{C_N} h^{\gamma_0}+ C4^{-k}.
$$

取 $k=\lceil\log_2(2/h)\rceil$ 即证 (1)。

令 $u_\beta(h)$ 为正场每点的 $U$ 均值，$h=0$ 用任一平移不变零场态。仍记 $a_\beta(h)=1-N\nu_{\beta,h}Y_0^2$。由本页和[横向平方方差](visit.md#结论)，在固定正场作温度积分、在固定温度作场积分，得对 $v=u,a$ 均有

$$
 \begin{aligned}
  |v_{\beta'}(h)-v_\beta(h)|&\le C_\gamma |\beta'-\beta| h^{-1+\gamma},\\
  |v_\beta(h)-v_\beta(0)|&\le C_\gamma h^{\gamma/2}\sqrt{M_\beta(h)}.
 \end{aligned}                                                       \tag{6}
$$

首行对温度协方差用 Cauchy，次行用纵向方差及 $M$ 的场单调性，实际积分和极限次序见[端点幂变换](edge.md#先在有限周期图作幂变换)。所需固定正场的粗界可用[能量协方差 (4)](../../../ising-to-o-n/work/os/vector/energy.md#热力学支撑函数)。因此

$$
       \boxed{\qquad
           u_\beta(0),a_\beta(0)\in C^\eta(J)
                        \quad\text{对每个 }0<\eta<1/45.
       \qquad}                                                       \tag{7}
$$

这是取 $h=|\beta'-\beta|^{1/(1-\gamma/2)}$ 后让 $\gamma$ 逼近 $1/23$，所得指数 $\gamma/(2-\gamma)$ 逼近 $1/45$。特别地，零场体压强在任何正紧区间为 $C^{1,\eta}$，用[温度导数的识别](../../../ising-to-o-n/work/continuity/sphere.md)。

若 $m_\beta=0$，还可把[端点变温指数](edge.md#结论)稍加提高。对 $\Delta=|\beta'-\beta|\le1$，$0<h\le1$，有

$$
      M_{\beta'}(h)^4\le a_{\beta'}(h)
         \le C_\gamma(\Delta h^{-1+\gamma}+h^{4\gamma/7}).
$$

第二项用 (6) 的次行和[零磁化状态方程](edge.md#结论)的 $M_\beta(h)\le C h^{1/161}$，因 $\gamma/2+1/322\ge4\gamma/7$。当 $\Delta>0$ 时取 $h=\Delta^{1/(1-3\gamma/7)}$。故

$$
      \boxed{\qquad
         m_\beta=0\quad\Longrightarrow\quad
          m_{\beta'}\le C_\zeta |\beta'-\beta|^\zeta
                             \quad(0<\zeta<1/158).
      \qquad}
$$

上述温度估计允许经过任何零点，但没有得到单侧的热导数下界。
