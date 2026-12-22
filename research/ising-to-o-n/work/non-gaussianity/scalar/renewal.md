# 留侧桥的一次与两次有序更新时间

**研究推导，待复核。** 取[指数时长](lifetime.md)的 W、牛顿核、可积纪录与 $N\ge3$。半空间 $D$ 是纵场一侧，$U$ 是对侧。先热力学和格距，再取 $(t,\epsilon)\to(\infty,0)$。给定任意固定普通桥表 $\Gamma$，末图 $q$，$\simeq$ 表按 $\Pi_\Gamma$ 积分的绝对误差趋零。记 $p=G_Dh$，$a=h/(\alpha p)$，$\mathcal A$ 表整条真实步列严格留在 $D$，$A_v^q$ 表此限制下实际时间付势 $v$ 的桥质量。下文只用两根横色 $Y,Z$，包括两次切口。

## 一个终窗的逐段公式

先用 $m_R$ 定标的原时钟，真实时长记作 $T_0$，$I_s$ 为位置。记 $L_{r,s}(v)$ 为 $r,s$ 间在 $v$ 中的定标占用。取非负光滑内窗 $g,\phi$。若 $b,c$ 为固定非负光滑函数，设 $v=ab,\ w=ac$。则
$$
 \boxed{\quad
     \int_{\mathcal A}d\mu^q_{g,h(1+c)}
        \int_0^{T_0} e^{-L_{0,s}(v)-L_{s,T_0}(w)}
                            \phi(I_s)\,ds
             \simeq \alpha A_v^q(g,p\phi)
       \quad}                                                       \tag{1}
$$
只要 $\phi$ 支于 $\{h>0\}$ 内的紧集，或满足 $\phi=a\phi_0$ 且 $\phi_0$ 光滑。两个内势可以独立选择。

为写第二式，取与 $\phi$ 同类的 $\psi$，另设 $g=h(1+b)$。则
$$
 \boxed{\begin{aligned}
   &\int_{\mathcal A}d\mu^q_{h(1+b),h(1+b)}
       \int_{0<s<u<T_0}e^{-L_{0,s}(v)-L_{s,u}(w)-L_{u,T_0}(v)}
                               \phi(I_s)\psi(I_u)\,ds\,du\\
   &\hspace{35mm} \simeq \alpha^2 A_w^q(p\phi,p\psi).
 \end{aligned}}                                                     \tag{2}
$$
两枚切口有指定次序。这里前后两外段仍要用同一份势。

## 一次切换的有限势计算

暂不限制留侧，用 $V,W$ 表任意两份非负光滑紧支势。以下 $F_V^q$ 为全图付势，$\mu^q$ 始终含原来的纵场。令 $\mathcal E_{V,W}^q$ 是对 $Y,Z$ 轴分别加 $V,W$ 的[双轴删圈平均](damped.md#负轴)，并读物理自旋。令
$$
          H_Z(W)=t^{-1}D_{XZ}(W)-\alpha Z_{p_\epsilon W}.
$$
由[负轴平方相消 (1)](damped.md#负轴)与 Cauchy，
$$
                 \mathcal E_{V,W}^q[Y_gD_{YZ}(\phi)H_Z(W)]\simeq0 .
                                                                    \tag{3}
$$
第一因子的平方界在展开 $Y_g^2D_{YZ}(\phi)^2$ 后放开衰减，用正的横向磁矩即可。含原表时放开普通端配对，用固定正大窗；所需普通路和被动圈的固定次时间均按[绝对矩界](damped.md#绝对矩的半径)控制。额外表上的绝对值由对每个 $q$ 的 Cauchy 及积分上的第二次 Cauchy 给出。

(3) 中有 $D_{XZ}$ 的项，从 $g$ 起先沿 $Y$ 到 $\phi$，再沿 $Z$ 到 $W$，最后沿 $X$ 接纵源。末段无势。沿真实路径积分第二个时刻时用
$$
          \int_s^{T_0} W(I_u)e^{-L_{s,u}(W)}du
                                     =1-e^{-L_{s,T_0}(W)} .
$$
把另一项移回，得到
$$
 \begin{aligned}
     &\int d\mu^q_{g,f_\epsilon+\alpha p_\epsilon W}
        \int e^{-L_{0,s}(V)-L_{s,T_0}(W)}\phi(I_s)\,ds\\
      &\hspace{25mm}\simeq
        \int d\mu^q_{g,f_\epsilon}
                        \int e^{-L_{0,s}(V)}\phi(I_s)\,ds
                    \simeq\alpha F_V^q(g,p_\epsilon\phi).          \tag{4}
 \end{aligned}
$$
最后一个比较直接用 $\mathcal E_{V,0}^q[Y_g H_Y(\phi)]\simeq0$，同样由负轴平方相消。拼接停留时采用[实际切口的全部切法](../polar/batch.md)，同址的两枚标记仍按两个有序时刻计。

## 两次切换只用两根横色

考察
$$
    \mathcal E_{V,W}^q
          [Y_gD_{YZ}(\phi)D_{YZ}(\psi)H_Y(V)]\simeq0 .               \tag{5}
$$
Cauchy 的第一因子平方仍是正的横向配对上界。两枚换色标签之间必有一条 $Z$ 路。四根 $Y$ 腿有三种配对。若 $g$ 直接接到 $H_Y$，两枚换色标签另成一枚带两次时间的圈。固定此圈及其两段，余下的量就是进一步扣量以后的 $\mathcal E_{V,0}[Y_gH_Y(V)]$，其积分绝对误差趋零。确实可用[带被动圈的相消](damped.md#负轴)：把两枚不同标记放大到共同大窗，保留给定圈的有界筛选，包括各段的衰减。固定该圈后，余下 $Z$ 轴衰减不作用在 $Y_gH_Y$ 上。如此使用一次 Cauchy 即可，不要求这枚圈自身的质量趋零。

其余两种配对把两枚标记全放在主路上，对应 $\phi,\psi$ 的两种次序。沿 $H_Y$ 中最后一枚 $V$ 的时刻用上述望远镜恒等式，得到
$$
 \begin{aligned}
 &\sum_{\phi,\psi\ {\rm 两序}}
       \int d\mu^q_{g,f_\epsilon+\alpha p_\epsilon V}
        \int_{s<u} e^{-L_{0,s}(V)-L_{s,u}(W)-L_{u,T_0}(V)}
                                 \phi(I_s)\psi(I_u)\,ds\,du\\
 &\quad\simeq
   \alpha\sum_{\phi,\psi\ {\rm 两序}}
       \int d\mu^q_{g,p_\epsilon\psi}
           \int e^{-L_{0,s}(V)-L_{s,T_0}(W)}\phi(I_s)\,ds .          \tag{6}
 \end{aligned}
$$
这里把后段不付势、末窗为 $f_\epsilon$ 的两切口积分换成右端时，逐序用 (3)，其中 $H_Z(W)$ 改成 $H_Z(\psi)$，该标签的测试与受势轴的势无需相同。此处两根 $Y$ 腿、两根 $Z$ 腿，均只有一种配对。

## 去掉对侧的时间

在 (4)、(6) 中令 $V=v+u_*$，$W=w+u_*$，$u_*\ge0$ 支于 $U$，最后沿递增大势取限。左侧含 $f_\epsilon$ 的终窗都按[扫掠电荷 (2)](sweep.md#将负电荷放在面附近)替换，主项分别为 $h(1+c),h(1+b)$。面层误差按[末点锥 (3)](cone.md#末点趋向边界)压低，因为对侧势**贯穿整条路**。误差还要乘一、二次紧区时间，可在整桥及给定表的联合正测度上用 Cauchy。时间平方界对面层窗一致，由[绝对矩界](damped.md#绝对矩的半径)同样的端窗能量控制。体窗误差 $a_\epsilon$ 的 $L^1$ 范数趋零且绝对值有统一能量上包络，故也由 Cauchy 处理。各 $p_\epsilon$ 在当前紧集可换成 $p$。

剩余各项的桥都有一枚端窗受 $h$ 控制，因为 $p\phi,p\psi$ 受控。故[明定终窗的真触面低尾](sweep.md#从时间到格步)允许把递增的对侧势换为严格留侧，附加的紧区时间同样用高矩截尾。先得到 (1)，再在 (6) 右端反读后用 (1)，得两项皆为 $\alpha^2 A_w^q(p\phi,p\psi)$。左端两项因端窗相同且前后势相同，按反读也相等，故得到 (2)。

## 指数时钟上的含义

令 $T=\nu(1)$，$\nu=aL$，用 $r$ 表由 $a$ 计时的时刻，$J_r$ 表该时刻的位置。只在 $dr$ 意义下使用，不要求给没有花费此时间的区间选定连续补线。取 $b=\lambda,\ c=\rho$ 常数，$\phi=a\phi_0,\ \psi=a\psi_0$。则
$$
 \begin{aligned}
    \int_{\mathcal A}d\mu^q_{gh}\int_0^T
       e^{-\lambda r-\rho(T-r)}\phi_0(J_r)\,dr
                       &\simeq\frac{ A_{\lambda a}^q(g,h\phi_0)}{1+\rho},\\
    \int_{\mathcal A}d\mu^q_{hh}\int_{r<s}
       e^{-\lambda r-\rho(s-r)-\lambda(T-s)}
                       \phi_0(J_r)\psi_0(J_s)\,dr\,ds
                       &\simeq\frac{ A_{\rho a}^q(h\phi_0,h\psi_0)}
                                           {(1+\lambda)^2}.
 \end{aligned}                                                       \tag{7}
$$
于是一次切口后余下的 $a$ 时长为单位指数分布，与起点、切口位置和切口以前的 $a$ 时长独立。这是按一枚真实时间标记取的测度，先在任何共同聚点用两变量 Laplace 唯一性；未在路径的每个停时作条件化。两切口时，外段总时长为两份独立单位指数之和，与中段时长及两处切点独立。以 $C(h,h)$ 归一后，任一切口处位置的边缘是 $h(x)p(x)dx/C(h,h)$。当 $a$ 在一个开集外恒零时，这些结论只针对 $a$ 所见的时钟。
