# 二次振幅读数的方差与沿无色圈两弧的误差

**研究推导，待复核。** 对[旋转行和的能量](metric.md)，在二次测试上可把二阶范数的缺口写成一项无色圈和的方差减四个显式非负量。三维牛顿平台上只用一组确定的正半定局部核便能迫使缺口严格为正。这个检验不需要逼近磁极点，也没有使用振幅格条件。尚未证明所需的无色圈方差上界。

## 有限图的三个误差

用[行和页](metric.md#旋转核及行和)的有限图和 $x_i=h_i r_i$，写 $X_i=x_i-\lambda h_i$，$a=\lambda(1-\lambda),\ \delta=1-2\lambda$。取任意实对称矩阵 $B$、实向量 $l$。研究
$$
              F=X^{\mathsf T}B X+l^{\mathsf T}X,\qquad
             \mathcal E(F)=\mathbb E\sum_i m_i(\partial_i F)^2 .
$$
取[包括零步圈的无色表](../coloring/limit.md#无色表与独立染色)。圈 $\gamma$ 用真实时间 $s$ 参数化，位于 $i(s)$，写 $d\rho_\gamma(s)=h_{i(s)}\,ds$，$T^\gamma$ 是该测度投到位置表的像。故
$$
      \sum_\gamma T^\gamma=h,\qquad
      L_\gamma=\int d\rho_\gamma,\qquad b^\gamma=B T^\gamma,\qquad
      U_{\gamma\tau}=(T^\gamma)^{\mathsf T} B T^\tau,\qquad
               A=\sum_\gamma U_{\gamma\gamma}.
$$
圈任选一致的方向。圈上两个时刻 $s,t$ 给顺向弧 $[s,t]$，写 $T^\gamma_{st}$ 为相应部分位置测度。两时刻的积分中可略去对角。置
$$
 \begin{aligned}
    P&=\sum_\gamma(l^{\mathsf T} T^\gamma+\delta U_{\gamma\gamma})^2,
          &R&=\sum_{\gamma\ne\tau} U_{\gamma\tau}^2,\\
    E_1&=\sum_\gamma L_\gamma^2\,
           \operatorname{Var}_{\rho_\gamma/L_\gamma}
                       (l_{i(s)}+\delta b^\gamma_{i(s)}),\\
    E_2&=\sum_{\gamma\ne\tau} L_\gamma^2\,
           \operatorname{Var}_{\rho_\gamma/L_\gamma}
                                     (b^\tau_{i(s)}),\\
    E_3&=\sum_\gamma\iint
             [B(T^\gamma_{st}-T^\gamma_{ts})]_{i(s)}^2
                                       \,d\rho_\gamma(s)d\rho_\gamma(t).
 \end{aligned}
$$
异圈和按有序对。零质量的项取零。所有无色表的和式均绝对收敛，因为有限图上总质量为 $\sum_i h_i$。有
$$
  \boxed{\begin{aligned}
        \operatorname{Var} F
             &=a^2\operatorname{Var} A+a\,\mathbb E P
                                         +2a^2\mathbb E R,\\
        \mathcal E(F)
             &=a\,\mathbb E(P+E_1+E_3)
                                         +4a^2\mathbb E(R+E_2).
  \end{aligned}}                                                    \tag{1}
$$

每个圈独立染在第一块的概率为 $\lambda$。令 $\xi_\gamma$ 为该指标减 $\lambda$，则 $\xi_\gamma^2=a+\delta\xi_\gamma$。给定圈表，$X$ 可写成 $\sum_\gamma \xi_\gamma T^\gamma$。因此 $F$ 的颜色常数项是 $aA$，一次项系数是 $l^{\mathsf T} T^\gamma+\delta U_{\gamma\gamma}$，两枚互异颜色的系数是 $2U_{\gamma\tau}$。正交分解给 (1) 第一行。

第二行用以下切口公式。在指定的 $\gamma$ 上把 $[s,t]$ 和 $[t,s]$ 两段分别给两个不同块，两种次序等概，其余圈仍独立染。由这种分配得到的中心化振幅写 $X^{\gamma,s,t}$。对任意有界连续实函数表 $g_i$，
$$
       \mathbb E\sum_i m_i g_i(X)
          = a\,\mathbb E\sum_\gamma
                \iint g_{i(s)}(X^{\gamma,s,t})\,
                                    d\rho_\gamma(s)d\rho_\gamma(t).
                                                                    \tag{2}
$$
确实把 $m_i$ 展开成两块各一根指定实轴，得到
$$
       \frac{2}{N}\sum_j\sum_{p\in A,q\in B}
             h_i h_j\,\mathbb E[s_i^p s_i^q s_j^p s_j^q g_i(X)],
$$
其中 $j$ 遍历所有位置。两枚实色各自切开一条从 $i$ 到 $j$ 的路，余下是真空。这正是[一枚指定圈的两弧](../skew/soup.md#带旧圈时的基本读数)，两段均归回各自实轴，故仍可读 $g_i$。核对常数，用 $\sqrt2\,s^p$ 的单位时，两根指定实轴四腿给一枚强度一的带两标记裸圈。本式用实际坐标，除以四。无色表的强度为 $N/2$，再乘 $2de/N$ 后得到 $(2de/N)/(4N/2)=a$。也可先在各实色的平方半径上作 Laplace 变换。两点插入给该色的逆矩阵元，两色独立相乘，再对各点的总半径平方条件化，正是把两段的时间分别归回对应颜色。此证明同样处理 $i=j$、同一停留内的两次切口及零步圈。

给定圈表和切口后，令 $i=i(s)$。在两种弧次序及其余颜色下，
$$
   \mathbb E_{\rm 色}(\partial_i F(X^{\gamma,s,t}))^2
       =(l_i+\delta b_i^\gamma)^2
          +[B(T^\gamma_{st}-T^\gamma_{ts})]_i^2
          +4a\sum_{\tau\ne\gamma}(b_i^\tau)^2.
$$
因为两弧合起来的贡献是 $\delta b_i^\gamma$ 加一份取正负号的两弧之差。代入 (2)，把第一项和最后一项按 $\rho_\gamma/L_\gamma$ 取均值平方与方差，得 (1) 第二行。

[一根轴的共同旋转](../replica/chord.md#结论)已有 (1) 的第一行和较小能量的分解。具体地，$d=1$ 时用该页的记号，取 $H=\operatorname{diag}(h) B\operatorname{diag}(h)$，一次项的系数为 $h_i l_i$。那里将两端的导数相乘，这里在第一端取导数的平方。因此本页的能量还多出 $a\mathbb E(E_1+4aE_2)$，并把 $a\mathbb E\sum_\gamma C_\gamma(H)$ 换成 $a\mathbb E E_3$。后一项也不减，因为交错项等于把 (2) 后的两弧差分别在两端读取再取积的积分，而两端各自的平方积分相同。

## 在牛顿平台上只取多尺度二次型

取三维最近邻、固定有限 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$、W 和[纯牛顿平台](../plateau/selector.md)。先取热力学极限，再沿可积二荷纪录取格距极限。下面只用[纯无迹张量](../frequency/residual.md#等式)的固定光滑测试联合矩。取 $\alpha=1/\sqrt2,\ m_R=R^3 b_R$，$v,u$ 为光滑紧支非负窗，$u\ne0$，$v$ 在 $\operatorname{supp}u$ 的一个邻域上等于一。置 $h_i=v(i/R)/(\alpha m_R)$。零权处可删去或用连续性处理，只在 $v=1$ 的内区使用 $X$ 的导数。记
$$
        D_R=\frac1{\alpha m_R}\sum_i(r_i-\lambda)\delta_{i/R},
    \qquad D=(1-\lambda)\sum_{p\in A} P_p-\lambda\sum_{p\in B}P_p,
                    \qquad P_p=\tfrac12{:}\Phi_p^2{:},
$$
其中 $\Phi_p$ 是独立牛顿场，核 $G(x,y)=|x-y|^{-1}$。$D_R$ 的极限是 $D$。取非负光滑紧支近似单位 $\eta$，置 $C=G(\eta,\eta)$，对充分小的 $s>0$ 令
$$
     F_s=\frac{s}{2C}\int u(y) D_R(\eta_{s,y})^2\,dy
                                -\delta D_R(u),\qquad
     F^{(k)}=\frac1k\sum_{j=1}^k F_{s_0 2^{-j}}.
$$
这里 $s_0$ 取得足够小，使所有内窗都只读 $v=1$ 的区域。$F^{(k)}$ 恰为前节的测试，$l_i=-\delta u(i/R)$，$B$ 为非负、半正定矩阵，在各个尺度上取核
$$
         \frac{s}{2C}\int u(y)\eta_{s,y}(x)\eta_{s,y}(z)\,dy
                          \qquad(x=i/R,\ z=j/R)
$$
再对 $k$ 个尺度平均。则
$$
    \boxed{\begin{aligned}
        \lim_{k\to\infty}\lim_R\operatorname{Var} F^{(k)}
             &=a^2\operatorname{Var}\sum_p P_p(u)>0,\\
        \limsup_R\mathcal E(F^{(k)})&\le C_{u,v,\eta,N}/k .
    \end{aligned}}                                                  \tag{3}
$$
第一行用[局部平方](../coloring/square.md#高斯局部平方的误差)。固定尺度取格距极限后，再送 $s\to0$，中心化第一项在二阶均方中趋于将 $D$ 中每个系数平方得到的 Wick 平方和。减 $\delta D$ 后每个系数都等于 $a$。取算术平均不变。

## 两次梯度与跨块标记

证明 (3) 的能量界。令
$$
       k_s(x,z)=\frac{s}C\int u(y)\eta_{s,y}(x)\eta_{s,y}(z)\,dy,
             \qquad p_s(x)=D(k_s(x,\cdot))-\delta u(x).
$$
固定尺度时用 $D_R$ 代替 $D$ 就是 $\partial_i F_s$ 在 $x=i/R$ 处的值。固定两根不同块的轴 $p,q$，写 $Q=\Phi_p\Phi_q$，用高斯乘积的分布意义。展开 (2) 左侧的 $m_i$ 并改用纯张量的磁极限，
$$
       \lim_R\mathbb E\sum_i m_i\partial_i F_s\partial_i F_t
          =\frac{de}{2N}\int v(x)v(y)
                    \,\mathbb E[Q(x) Q(y) p_s(x)p_t(x)]\,dx\,dy .
                                                                    \tag{4}
$$
实际跨轴张量 $s_i^p s_i^q/(\alpha m_R)$ 求和后对应 $Q/2$，故有该常数。对固定 $s,t$，可先对定义 $k_s,k_t$ 的两个位置积分作有限和。所有方向均是固定紧支的光滑测试，对各中心一致的矩上界可用各阶非负矩展开取单个大窗为包络。具体地，跨轴读数用逐轴绝对值后符号的非负偶矩，$D_R$ 可按分块把对角差写成两根正交轴的乘积之和，再用相同估计。平移差也可用导数的一致包络。因此可先用联合矩极限，再放开积分。

写 $c=1-\lambda$，另取位置 $z,w$，以下 $G_{xy}=G(x,y)$。按 Wick 公式，
$$
 \begin{aligned}
       \mathbb E[Q(x)Q(y)]&=G_{xy}^2,\\
       \mathbb E[Q(x)Q(y)D(z)]&=\delta G_{xy}G_{xz}G_{zy},\\
       \mathbb E[Q(x)Q(y)D(z)D(w)]
          &=\tfrac12 Na\,G_{xy}^2 G_{zw}^2\\
          &\quad +(c^2+\lambda^2)G_{xy}G_{zw}
                                      (G_{xz}G_{wy}+G_{xw}G_{zy})\\
          &\quad -2a\,G_{xz}G_{zy}G_{xw}G_{wy}.
 \end{aligned}                                                       \tag{5}
$$
最后两行分别来自两枚插入落在同一条色线上和落在不同色线上。各式在所用窗下绝对可积。

设 $0<s\le t\le s_0$。$k_s(x,z)$ 支在 $|x-z|\le C_0 s$，至多 $C_0s^{-2}$，总质量至多 $C_0s$。由换元及 $u$ 光滑，
$$
     \int k_s(x,z)G_{xz}\,dz=u(x)+O(s),\qquad
     \int k_t(x,w)G_{zw}\,dw
                      =u(x)+O(t+s/t) \quad(|z-x|\le C_0s).
$$
第二个误差用 $|\nabla G|\le |\cdot|^{-2}$ 在半径常数倍 $t$ 的球上积分。又
$$
            I(x,z)=\int v(y)G_{xy}G_{zy}\,dy
$$
在固定紧区有界，且每个变量都一致 $1/2$ 阶 Hölder 连续。确实在距离小于两点间距两倍时直接积分核平方，远处用梯度界，得到平移差的二阶范数至多常数乘间距的平方根，再用 Cauchy。

将 (5) 第三式乘 $k_s(x,z)k_t(x,w)$，积分 $z,w$，另按 $v(y)$ 积分 $y$。首行代价为 $O(s/t)$，因为 $\int k_t(x,w)G_{zw}^2\,dw\lesssim t^{-1}$。中间行中先走到 $w$ 的一项也是 $O(s/t)$，因为
$$
        \int k_t(x,w)G_{xw}G_{zw}\,dw\lesssim t^{-1}.
$$
先走到 $z$ 的一项给 $(c^2+\lambda^2) u(x)^2 I(x,x)+O(\sqrt t+s/t)$，末行给 $-2a u(x)^2 I(x,x)+O(\sqrt t)$。总主项因此为 $\delta^2 u(x)^2 I(x,x)$。而在 (5) 第二式积分一枚 $k_s$ 和 $v(y)$ 后，主项为 $\delta u(x) I(x,x)$，误差 $O(\sqrt s)$，用 $t$ 同理。由 $p_s,p_t$ 中的确定线性修正，在 (4) 中所有主项抵消，余下
$$
       \left|\lim_R\mathbb E\sum_i m_i\partial_i F_s\partial_i F_t\right|
                                      \lesssim\sqrt t+s/t .
$$
对 $k^2$ 对二进尺度取平均即得 (3)。

## 对无色表的一个充分条件

用 (3) 中的同一列确定 $B$，不再读颜色，取 $d=1$，此时固定 $N\ge3$ 保证 $\delta>0$。有
$$
 \boxed{\quad
    \lim_{k\to\infty}\limsup_R
       \left|\operatorname{Var} A-\frac N2
                \int u(x)u(y)G_{xy}^2\,dx\,dy\right|=0,\qquad
       \limsup_R\mathbb E[P+R+E_1+E_2+E_3]\lesssim k^{-1}.
       \quad}                                                       \tag{6}
$$
这是 (1) 与 (3) 的直接后果。因 $\sum_\gamma T^\gamma=h$ 确定，$A$ 也可以改为 $\sum_\gamma[U_{\gamma\gamma}-\sum_i u(i/R)T_i^\gamma]$，不改变方差。这时 $P$ 正是每个方括号的平方和乘 $\delta^2$，与[单圈方差比](../plateau/variance.md#结论)相关。另有四个非负量同时很小。例如
$$
 \limsup_R\mathbb E \sum_\gamma
        \int d\rho_\gamma(s)d\rho_\gamma(t)
           \left( [B T^\gamma_{st}]_{i(s)}
                               -\frac{u(i(s)/R)}2\right)^2
                  \ \lesssim\ k^{-1}.                               \tag{7}
$$
事实上 $2 T^\gamma_{st}=T^\gamma+(T^\gamma_{st}-T^\gamma_{ts})$。第一份总占用给 $(P+E_1)/\delta^2$，第二份给 $E_3$，故 (7) 成立。对另一弧同样。这是给定标记位置以后取的平方误差。在每对时刻的另一枚圈上，$\sum_{\tau\ne\gamma}[B T^\tau]_{i(s)}^2$ 在相同的积分下也只有 $O(k^{-1})$，因为总和恰为 $R+E_2$。

因此若能在这些无色表上证明
$$
       \operatorname{Var} A
          \le C_k\,\mathbb E(P+R+E_1+E_2+E_3)+o_R(1),
                  \qquad C_k=o(k),
$$
就能排除该平台。等价地，就球面振幅的二次测试 $F^{(k)}$ 而言，任何 $\operatorname{Var}F^{(k)}\le C_k\mathcal E(F^{(k)})+o_R(1)$、$C_k=o(k)$ 的估计都够。目前缺少从单圈、异圈及两段弧的误差控制无色圈和整体方差的方法。
