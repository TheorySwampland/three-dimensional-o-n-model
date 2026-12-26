# 绕孔奇偶下的完整半径记录和一个局部有向窗口

研究推导，待复核。三维最近邻零场 XY。对[厚方环](../secondaxis/annulus.md)，在典型切面附近同时读取所有桥的半径路径，仍几乎看不出真空整数流的绕孔奇偶。另可在未读区给出一处固定窗口内两向的全部 Taylor 次数。后者是实际方向读数，证明用到[局部路由](routing.md)。[连续削弱比例报告](../secondaxis/probe.md)已有一种相位真空的嵌套耦合，这里用的是整份半径记录。

## 完整半径

有限无自环图，$a\le J_e\le B$，$a>0$，实相位表 $A$ 任意。沿用[真空代价](../secondaxis/price.md#线长与局部改动)
$$
   H_J(A)=\log Z_J(0)-\log Z_J(A),\qquad
   \Delta_e=\partial_{J_e}H_J(A)\ge0,\qquad
   D=Z_J(A)/Z_J(0).
$$
每条边给真实平面桥的完整半径，时长 $1/J_e$，终点按该边相位转动。令 $\tau_e$ 为沿桥积分半径负二次幂，$u_e=e^{-\tau_e/2}$。以 $P,Q$ 记普通、带相位两图投影到半径上的概率律。有一份同时耦合使
$$
      \boxed{\qquad
        u_e^Q\le u_e^P,\qquad
        \Pr(r_e^Q\ne r_e^P)\le C_B J_e\Delta_e .
         \qquad}                                                     \tag{1}
$$
$r_e$ 代表整根桥的半径路径。只对 $u_e$ 断言逐样本次序。

由[先读角时间](../xy/cable.md#先读角时间)，固定全体 $u$ 后记
$$
       Z_u(A)=\sum_{\partial n=0}\prod_e u_e^{n_e^2}
                                          e^{\mathrm i A\cdot n},
       \qquad D_u=Z_u(A)/Z_u(0) .
$$
相位指数在乘积之外取一次。$Z_u(A)$ 是正热核的角积分，故 $0<D_u\le1$，且 $dQ/dP=D_u/D$。相对独立单边先验 $\rho$，$P$ 的密度正比于 $Z_u(0)$，由[角时间的格条件](../xy/cable.md#整数高斯流的两个平方公式)满足 FKG 格条件。$D_u$ 随每个 $u_e$ 递减。事实上取两份无相位整数高斯流 $n,m$，则
$$
      \partial_{\log u_e}D_u
         =\mathbb E[(n_e^2-m_e^2)e^{\mathrm i A\cdot n}]\le0 .
$$
给定 $\sigma=n+m,\xi=n-m$ 逐键相同的奇偶表，两列独立同律且关于原点对称。上式成为条件均值 $\mathbb E[\sigma_e e^{\mathrm i A\cdot\sigma/2}\mid\text{奇偶表}]$ 的平方再平均，该条件均值纯虚。

由[逐个坐标的有序耦合](cable.md#不用强度下界的同时耦合)反向使用，可使 $u^Q\le u^P$，每键不同的概率至多是 $C_B$ 乘 $P,Q$ 下单边先验分位数均值之差。具体地，在已读 $P$ 记录高于已读 $Q$ 记录时，余表两律的 $Q/P$ 密度比仍递减，由格条件及 $D_u$ 递减可知。取下一边，条件密度比也递减。$P$ 的条件边缘至少为 $e^{-B}$ 倍单边先验，故两边缘的全变差由先验分位数的条件均值差支付。按序最大有序耦合，最后给定相同时钟时用相同半径路径即可。

为估均值差，单边密度比随 $u_e$ 递减，在 $u_e=0$ 的极限为 $D_{\rm del}/D$，这里仅删 $e$。后者至多 $1+C_B J_e\Delta_e$，由[单边相位积分](../secondaxis/probe.md#逐键揭示)即得。因此该单边的总变差也不超过 $C_B J_e\Delta_e$，给出 (1)。

## 同时读取一处完整有向窗口

现在取 $A$ 逐键为 $0,\pi$。在普通真空有向 Taylor 流上，令 $n$ 是其净流，$X=e^{\mathrm i A\cdot n}=\pm1$。给定它以后的桥时钟相互独立，单键先验乘 $u_e^{n_e^2}$ 后各自归一，再按时钟取半径路径。这样 $P$ 就是半径边缘，而且相位图半径律 $Q$ 恰是按 $X/D$ 对此联合律改权再只保留半径。由[单边时钟的 Fourier 矩](../xy/cable.md#先读角时间)直接得到。下面的联合带号测度还可以包含实际箭头。

指定 $o+Q_{l_0}$ 内任意一组键 $T$，选择一条同盒的真键 $e$。给定 $0<\eta<1$，存在仅依赖 $l_0,a,B,\eta$ 的固定整数 $L>l_0$。要求 $o+Q_{L+2}$ 是图内的完整格盒，所有内部作用都是普通最近邻形式，且相位在盒内为梯度模 $2\pi$。可读键集 $S$ 上的全部半径，$S$ 中没有与 $o+Q_{L+1}$ 相接的边。同时读 $T$ 上所有两向 Taylor 次数，合称 $\mathcal R$。有
$$
 \boxed{\quad
   \mathbb E\left|\frac{\mathbb E[X\mid\mathcal R]}D-1\right|
        \le C_\eta\left(\Delta_e^{1-\eta}
                             +\sum_{f\in S} J_f\Delta_f\right).
       \quad}                                                        \tag{2}
$$
固定次数时的条件特征函数可以有负号。若 $D<1$，左右奇偶条件下 $\mathcal R$ 的总变差恰为 (2) 左侧乘 $D/(1-D^2)$，由写出两个条件密度即得。

先只给出 $S$ 上记录 $u$，其余边是普通指数核。此时 $\Delta_e(u)$ 表未读真键在该混合图上的两种真空均值差。于是
$$
                \mathbb E_{Q_S}\Delta_e(u)\le\Delta_e .              \tag{3}
$$
确实普通图的该键余弦均值随已读 $u$ 递增，可由[混合图的单调性](../xy/cable.md#任意未读部分与正向相对熵)得到。$P_S$ 支配 $Q_S$，条件平均后给出 (3)。

在内盒把相位规整为零。在这一混合图上，对任意支于 $o+Q_{l_0}$ 的中性荷 $d$，
$$
             0\le \langle C_d\rangle_{0,u}
                      -\langle C_d\rangle_{A,u}
                           \le C_\eta\Delta_e(u)^{1-\eta}.          \tag{4}
$$
说明 (4) 的平方展开。把两角写为 $\alpha+\gamma,\alpha-\gamma$，第二份带相位，再将 $\gamma$ 反号。每条普通键的双角作用展开为两份相同的 $\cos(\nabla_f\alpha+A_f/2)$ 幂的乘积，按[相位 Rayleigh 比较](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)。每条时钟键的双角核为
$$
 \sum_{s=0,1}K_s(\nabla_f\alpha+A_f/2)
                          K_s(\nabla_f\gamma+A_f/2),\qquad
      K_s(t)=\sum_{k\equiv s\bmod2} u_f^{k^2/2}e^{\mathrm i k t}.
$$
这是对和差净数按奇偶分组，$K_s$ 为实函数。于是插入 $C_d$ 的两图均值差给出以 $\sin(d\cdot\alpha)$ 标记的平方和。插入 $e$ 的差则将该正弦改为 $\sin\nabla_e\alpha$。所有内盒键均未读且相位为零。

逐项固定外层数据时，[普通图上的局部路由](packet.md#普通图上的任意局部中性读数)照用。内表由 $S_d$ 乘余弦幂组成，外表不再有源 $S_q$，因而穿出内盒的各键重数就是所需的外度上界。所有未读键相位为零的要求只用于局部盒，外部因子共同保留。使用[半径及次数截断](routing.md#选择半径及求和)时，高次数部分固定局部表再把外部平方求和，仍得两个物理角图的正核，因每根时钟键对应的热核为正。删去局部普通键改变每个配分至多固定倍数，与时钟无关。所以同一截断给出 (4)，常数对全部 $u$ 一致。

给定 $S$ 后，$T$ 上的指定有向次数 $b=(b_f^\pm)$ 在两种归一测度中的质量恰为
$$
 \left(\prod_{f\in T,\pm}\frac{(J_f/2)^{b_f^\pm}}{b_f^\pm!}\right)
  \left\langle \cos(\partial b\cdot\theta)
                     \exp\left(-\sum_{f\in T}J_f\cos\nabla_f\theta\right)
                                                      \right\rangle .
$$
带相位归一测度是按 $X$ 乘后再以其当前均值归一的带号测度。上式利用了相位已规整为零，且其它相位仍只取 $0,\pi$。括号内插入只含中性余弦，Fourier 绝对系数和至多 $e^{B|T|}$。由 (4) 对所有 $b$ 求绝对差之和，至多 $C_\eta\Delta_e(u)^{1-\eta}$。最后对 $Q_S$ 积分，用 (3) 和 Jensen，再由 (1) 支付 $P_S,Q_S$ 的总变差即得 (2)。

## 厚方环的典型切口

取[厚方环](../secondaxis/annulus.md#结论和输入)中的 $V_r$，厚度比例固定。$A$ 在切口上为 $\pi$，其它处为零。可取某个 $\kappa>0$，对 $0\le J_e=\beta\le\beta_c$，
$$
                   H_J(A)\le C r^{1-\kappa}.                        \tag{5}
$$
确实把 $A$ 换成平面辐角增量的一半，闭路上两者相差 $2\pi$ 的整数倍。在全格把对应向量场光滑截断到离孔中心及无穷远均有固定比例余量的区域，再沿边积分得到延拓 $A'$。可取 $|A'_e|\le C/r$，相邻格点同向边之差至多 $C/r^2$，支撑在 $O(r)$ 盒中。由[相位曲率及全格电流谱](../secondaxis/price.md#线长与局部改动)，
$$
 H_J(A)\le C\int |k|^\kappa|\widehat{A'}(k)|^2\,dk
   \le C\|A'\|_2^{2-\kappa}\|\nabla A'\|_2^\kappa\le C r^{1-\kappa}.
$$
中间用离散梯度记号，取 $0<\kappa<1$ 小到谱上界适用。

取 $0<a_0<\beta_c$，$\beta\in[a_0,\beta_c]$。令 $S_t$ 为所有中点第二坐标距 $t$ 不超过 $r^\gamma$ 的键，$t$ 在 $[-r/2,r/2]$ 中的整数上均匀，$0\le\gamma<\kappa$。因此每一给定键的入选率至多 $C r^{\gamma-1}$，由 (5)
$$
  \int_{a_0}^{\beta_c}\mathbb E_t\sum_{f\in S_t}J_f\Delta_f
                    \,d\log\beta\le C r^{\gamma-\kappa}.
$$
在几乎每个上述温度，沿二进 $r$ 充分大时，(2) 只读 $S_t$ 半径的左侧对 $t$ 平均至多 $C_\beta r^{-(\kappa-\gamma)/2}$。也可以再在距 $S_t$ 足够远的内部格点中均匀选一个固定大小的完整有向窗口，结论不变。对有 $\Pr(X=-1)\ge c$ 的[厚环尺度](../secondaxis/annulus.md#结论和输入)，两种奇偶条件下的报告律总变差也趋零。

更精细地，对每条距盒壁至少 $L+2$ 的内部键 $e$ 只读其固定大小的有向窗口 $T_e$，不读半径。由 (2)、(5) 及 Hölder，若 $3\eta<\kappa$，则
$$
    \int_{a_0}^{\beta_c}\mathbb E_t
       \sum_{e\in S_t:\,\text{内部}}
       \mathbb E\left|\frac{\mathbb E[X\mid b|_{T_e}]}D-1\right|
          \,d\log\beta
                       \le C r^{\gamma-\kappa+3\eta}.
$$
每个期望单独计算。这是沿切口的局部记录之和，未将它识别成同时给出整层有向记录后的偏差。事实上整层方向能直接读出 $X$。

## 直接删去读窗的加强

对于有向次数，另有[给定子图外净数的相位模界](../secondaxis/common.md#任意子图上的同一规范类)的直接用法。它不需要局部平坦，次数的费用为线性。保留 (4) 作为不删掉角图时对任意局部中性 Fourier 项的同一条指定键控制。

在任意有限图上，仍取 $A$ 逐键为 $0,\pi$。任意两组键 $S,T$，可同时读 $S$ 上的全部半径及 $T$ 上的两向次数，记所得记录为 $\mathcal R$。若 $|T|\le m$，则
$$
 \boxed{\quad
       \mathbb E\left|\frac{\mathbb E[X\mid\mathcal R]}D-1\right|
         \le C_B\sum_{f\in S}J_f\Delta_f
                 +C_{B,m}\sum_{f\in T}J_f\Delta_f .
       \quad}                                                       \tag{6}
$$
$T$ 中的键不必相邻。更一般地，$S$ 可先确定，$T$ 可在 $S$ 外根据 $S$ 的半径选择，每份至多 $m$ 条。这时把右侧末项的求和区域换成所有允许选择的键的并集。

先令 $S,T$ 不交。在给定 $S$ 上的半径后，写 $D^u$ 为条件混合图的相位比，$D^u_{-T}$ 为再删除 $T$ 后的相位比。设 $b$ 为所给 $T$ 上全部箭头数，$X_T$ 为它们的相位。给定 $b$ 后，删图上的余净流必须具有相应固定散度 $q=-\partial b$。于是
$$
     |\mathbb E[X\mid u,b]|
       =\left|X_T\,\mathbb E_{-T,q,u}e^{\mathrm i A\cdot n}\right|
                                  \le D^u_{-T}.
$$
混合图上的模界仍用双角平方，在上文热核展开中以 $q$ 代替 $d$，并可先加梯度使有源特征值为非负实数。每个相容的 $q$ 在各连通分量净和均为零。因而
$$
  \mathbb E\left[\left|\frac{\mathbb E[X\mid u,b]}{D^u}-1\right|
                          \,\middle|\,u\right]
       \le 2\left(D^u_{-T}/D^u-1\right)
       \le C_{B,m}\sum_{f\in T}J_f\Delta_f(u).
$$
第一步用被减一的实数在给定 $u$ 时均值为一，只须估计正部。第二步逐键删除，未归一导数的平方展开关于 $T$ 中所有未读普通强度有非负系数，每个配分的变化至多 $e^{mB}$。故总对数相位损失至多 $e^{2mB}\sum_{f\in T}J_f\Delta_f(u)$，且损失本身不超过 $2mB$。乘 $D^u/D$ 取平均，用 (3) 即得 (6) 的第二项。即使 $T$ 依赖 $u$，也可在应用 (3) 前以非负性放大到所述并集。第一项仍由 (1) 给出。对固定 $S,T$ 有交时，在读到 $T$ 的箭头后可按共同条件核生成 $S\cap T$ 的半径，故先取 $S\setminus T$ 就够。

特别在厚方环典型切口的应用中，可以先读取指定层内每条边的完整半径，在同一层的另一批未读键上，再据此选择至多固定数目的键读出全部有向次数。只需将两批候选都放在同一宽为 $O(r^\gamma)$ 的层内，(5)、(6) 就给出 $t$ 平均的 $O_\beta(r^{-(\kappa-\gamma)/2})$ 界。这里也可以让 $m$ 随 $r$ 以充分小常数乘 $\log r$ 增长，只需在保留幂次时使用上面给出的 $e^{O_B(m)}$ 常数。

## 先给全图半径再读方向

实际上，若比较基准改成已经给出**全图所有半径**，再加读方向不必在窗口周围预留未读区。$A$ 仍取 $0,\pi$，$T$ 是任意预定键集。记 $b_T$ 为这些键的两向次数，$D_{-T}$ 为原指数图删除 $T$ 的相位比。则
$$
 \boxed{\begin{aligned}
     \mathbb E|\mathbb E[X\mid u,b_T]|&\le D_{-T},\\
     \mathbb E|\mathbb E[X\mid u,b_T]-D_u|&\le 2(D_{-T}-D).
 \end{aligned}}                                                     \tag{7}
$$
第一行也适用于任意实相位。$T$ 内允许给出的信息可在看到 $u$ 后选定，只要不超出该组的箭头及独立辅助随机数。这里的 $u$ 可替换为所有半径路径。

给定 $u,b_T$，删图上的余流为有指定散度的整数高斯流。因时钟的单键条件权只依赖净数，给出两向次数并不另改余图。按 (6) 的证明，
$$
           |\mathbb E[X\mid u,b_T]|\le D_{u,-T}.
$$
右侧只看 $T$ 外时钟，且随各坐标不增。普通全图时钟律 $P$ 在这些坐标上随机支配删图的普通时钟律 $P_{-T}$。确实把 $T$ 上的时钟固定为零即得删图，而 $P$ 的格条件使条件律随它们不减。在零处也可用正时钟趋零和边缘积分。故
$$
                \mathbb E_P D_{u,-T}\le
                     \mathbb E_{P_{-T}}D_{u,-T}=D_{-T}.
$$
这给第一行，第二行因条件于 $u$ 时左侧内变量的未中心化均值为 $D_u$，取正部再乘二即可。

于是 (6) 的右侧也可换为
$$
             C_B\sum_{f\in S}J_f\Delta_f+2(D_{-T}/D-1)
$$
并允许任意大小的固定 $T$。若先给全图时钟，再从任意预定候选集 $F$ 选择**一条**键 $e(u)$ 读方向，则有更直接的增量界
$$
       \mathbb E|\mathbb E[X\mid u,b_{e(u)}]-D_u|
               \le 2\sum_{e\in F}(D_{-e}-D)
               \le C_B D\sum_{e\in F}J_e\Delta_e .
$$
第一步是逐样本放大到所有候选单键的绝对偏差之和。

进一步用[随机删图 (1)](../secondaxis/thinning.md#给定有向表)于 (7)。在厚方环正下密度尺度上固定 $\beta_\chi<\beta\le\beta_c$。即使给全图全部半径，再逐键以充分小的固定概率 $q>0$ 独立选取并读两向次数，判别绕孔奇偶的误差概率仍有固定正下界。确实由 (7) 第一行，
$$
      \mathbb E|\mathbb E[X\mid u,T,b_T]|
             \le \mathbb E_T D_{-T}
             \le D_{\beta(1-q)^{C_1}}\le1-c ,
$$
只须 $\beta(1-q)^{C_1}\ge\beta_\chi$。若 $\beta$ 取开温带内几乎每一点，$q=r^{-1+\gamma}$，$0<\gamma<\kappa$，则同一随机删图的积分估计及 (7) 第二行给
$$
        \mathbb E|\mathbb E[X\mid u,T,b_T]-D_u|=o(D).
$$
比较的是在已经读完所有时钟后的新增信息。仅给全图所有时钟时，$D_u>0$ 使最优奇偶判断恒为偶，未在此断言 $D_u/D$ 本身趋于一。
