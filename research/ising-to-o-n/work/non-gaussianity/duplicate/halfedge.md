# 合并图上每点的两组半边和

**研究推导，待复核。** 接[相邻边的正分部](incidence.md)。在它的边标记 $\lambda^\sigma_{e\tau}$ 中，任意逐点一次的 $U$ 测试都能在离散的合并图及半边选择上计算。每个点只需两组半边和的绝对值及合并半度。这里的变换适用于[每点一位](../reconnect/bit.md)，高阶测试不收阶数费用。

## 一枚位的真实信号

用[半边选择](incidence.md#半边选择与逐点独立积分)中的记号，固定离散数据。对一个点省略位置下标。两块的半边数分别为 $p_\tau+q_\tau$，选 $\eta=0$ 的数为 $p_\tau$，选 $\eta=1$ 的数为 $q_\tau$，外腿也计入。写
$$
       M=\tfrac12\sum_\tau(p_\tau+q_\tau),\qquad
       a=|p_+-q_+|,\quad b=|p_--q_-|,\quad
       u=(a-b)/2,\quad v=(a+b)/2.
$$
这里 $a,b$ 是整数，与振幅无关。每点每块半边总数为偶数，否则对角积分中的对应角加 $\pi$ 就得零。故 $u,v$ 均为整数且 $|u|\le v\le M$。

在每点每块允许同时翻转其全部半边 $\eta$，角积分若在该处选了外腿，还将同块各外腿的正余弦选择对换。给定离散数据关于这些翻转的轨道，以下各点独立。令 $\xi,\zeta$ 先独立，在 $(-1,1)$ 上的密度分别正比于
$$
 \begin{aligned}
   &(1+\xi)^{(M+u-1)/2}(1-\xi)^{(M-u-1)/2},\\
   &(1+\zeta)^{(M+v-1)/2}(1-\zeta)^{(M-v-1)/2}.
 \end{aligned}
$$
以 $\mathbb E_0$ 表这两份 Beta 变量的原始平均，置 $W=|\xi^2-\zeta^2|$。则
$$
  \boxed{\quad
    U\ \text{的条件律是按 }W\text{ 加权后的 }2\xi\zeta,\qquad
    m(M,a,b)=\frac{2\mathbb E_0[\xi\zeta W]}{\mathbb E_0 W}.
    \quad}                                                         \tag{1}
$$
特别，$\lambda^\sigma_{e\tau}$ 推到离散轨道后记作 $\Lambda^\sigma_{e\tau}$。对任何逐点一次的实多项式 $r$，
$$
        \lambda^\sigma_{e\tau}(r(U))
                        =\Lambda^\sigma_{e\tau}(r(m)).               \tag{2}
$$
$U,m$ 在此式中是各位置组成的表。允许让系数依赖离散轨道。边标记改为 $\lambda^\sigma_i$ 同理。

证明先看单点单块翻转。它保持排序号的奇偶条件。将这一块单份实角积分中的本点角加 $\pi/2$，正好互换所有关联边的正余弦，包括指定取差的边，及本点外腿的正余弦。可能多出一个总符号，平方以后不变。故轨道内只有各点的半径因子变化，各点可以分开求和。重叠的翻转结果按群元素计数，与按轨道等权求和只差同一稳定子大小。

用[单点积分](incidence.md#在标记点积分)的坐标 $t,s$，其中 $s$ 表该页的第二角，$0<s<\min(t,\pi/2-t)$。取代表使 $p_\pm\ge q_\pm$。局部半径幂为
$$
        (\cos t)^{M+u}(\sin t)^{M-u}
        (\cos s)^{M+v}(\sin s)^{M-v}.
$$
只翻负块使 $(u,v)$ 互换，两块同时翻使 $(u,v)$ 同时变号。令 $\xi=\cos(2t),\zeta=\cos(2s)$，初始区域 $\zeta>|\xi|$，Jacobian 给常数倍的 $W$ 及两个反正弦密度。交换 $\xi,\zeta$ 或同时反号都不动 $U=2\xi\zeta$。四个区域正好拼满正方形，得 (1)。余下用独立性即得 (2)。

## 信号的大小

有绝对常数给出
$$
       \operatorname{sgn}m=\operatorname{sgn}(a^2-b^2),\qquad
       |m|\asymp \frac{|a^2-b^2|}{(M+1)^2}.                        \tag{3}
$$
具体，给定 $|\xi|,|\zeta|$ 后两号独立，$W$ 与两号无关。对整数 $k\ge0$ 写
$$
         F_k(r)=r\tanh(k\operatorname{arctanh}r).
$$
于是 $\xi$ 给定绝对值后的均值为 $\operatorname{sgn}(u)F_{|u|}(|\xi|)$，$\zeta$ 的为 $F_v(|\zeta|)$，立即得到符号。

核对一致常数。设 $X$ 是参数 $k=|u|$ 或 $v$ 对应的单个变量，必要时先反号，置 $\ell=M+1$。在加权以前
$$
       \mathbb E_0 X=k/\ell,\qquad
       s_k^2=\mathbb E_0 X^2=
               (k/\ell)^2+\frac{1-(k/\ell)^2}{\ell+1}.
$$
以下只看 $k\ge1$。用到
$$
       \|X\|_4\lesssim s_k,\qquad
       \|W\|_2\lesssim\mathbb E_0 W .                               \tag{4}
$$
确实 $X$ 是 $2M+2$ 维均匀单位向量的前 $M+k+1$ 个坐标平方和减其余坐标平方和。把向量换为独立标准高斯，$X$ 乘半径平方后为二次多项式，$\xi^2-\zeta^2$ 乘两个半径各自的四次方后是至多八次多项式。固定次数高斯多项式的四范数至多常数倍二范数，由展开为 Wick 齐次项后，平方中每个收缩的张量范数至多两因子范数之积，收缩项数和系数只由次数决定。径向与方向独立，去掉半径后仍有同一比较，再插值给 (4)。

由 $F_k(r)\le\min(r,kr^2)$，在 $k\le\sqrt\ell$ 用第二项，否则用第一项，得 $\|F_k(|X|)\|_2\lesssim k/\ell$。两点独立再用 (4) 和 Cauchy 得 (3) 上界。

对任意小的固定 $\epsilon>0$，存在 $c_\epsilon>0$ 使
$\Pr_0(|X|<c_\epsilon s_k)\le\epsilon$，对全部 $k,M$ 一致。事实上在 $k\ge K\sqrt\ell$ 时用方差公式和 Chebyshev，取足够大 $K$。其余情形 $s_k\lesssim_K\ell^{-1/2}$。上述密度在 $[-1/2,1/2]$ 上至多 $C\sqrt\ell$，因为其对数在 $[-3/4,3/4]$ 上二阶导绝对值至多 $C\ell$，从任一点沿对数一阶导数非负的方向积分 $1/(4\sqrt\ell)$ 即得。由此选取 $c_\epsilon$。两变量都满足下界的事件在 $W$ 加权后仍至少有一半质量，只须按 (4) 选小 $\epsilon$。在此事件上用 $F_k(r)\gtrsim\min(r,kr^2)$，得 $F_k(|X|)\gtrsim_\epsilon k/\ell$。这给出 (3) 下界。

因此还可用两次抽取半边来模拟足够弱的位。在每点的 $2M$ 根半边中另加两枚空位，独立等概有放回地抽两次。若均在同一实块 $\tau$，读出 $\tau(-1)^{\eta_1+\eta_2}$，否则读零。其均值恰为 $(a^2-b^2)/(2M+2)^2$。由 (3) 乘一个依赖 $M,a,b$ 的有界非负数，再乘足够小的固定 $\delta$，以此为均值抽一枚符号，就与读取 $\delta U$ 的一位具有相同的条件律。零均值时直接用公平位。

## 两端都要判对同一条边

取两枚同窗非负磁腿，$\mu_\sigma[1]=1$。设所有被测位置 $i\in I$ 都在外腿支撑外，权 $w_i\ge0$，$Y_0\sum_i w_i^2\le1$，$h_i=\nu_i^\sigma(1)$，$\sum_iw_i h_i\lesssim1$。度数及边强一致有界。对各点独立以 $p=T/Y_0\le1$ 保留，给定真实 $U$ 时以 $\delta U_i$ 为保留位的均值，取足够小的固定 $\delta>0$。取只依赖预定次序中 $i$ 以前的报告及独立随机数的判别，令 $r_i$ 为判正的条件概率，$e_i^+=1-r_i,\ e_i^-=r_i$。它们逐点一次且不读 $i$。

写 $\Lambda^\sigma_e=\sum_\tau\Lambda^\sigma_{e\tau}$。则有
$$
 \boxed{\begin{aligned}
     E&=\sum_{i,\sigma}w_i\nu_i^\sigma(e_i^\sigma(U)),\\
     \sum_{i,\sigma}w_i\sum_{e\ni i}
                   \Lambda^\sigma_e(e_i^\sigma(m))
       &\lesssim E(1+\log_+(1/E))^2 .
 \end{aligned}}                                                      \tag{5}
$$
零时按极限理解。由[相邻边 (2)](incidence.md#两种标记和两类边)，在 $M_i\le K$ 时换回顶点标记只付 $C(K+4)^2$。其余按[同页 (5)](incidence.md#忘掉分面后的共同边缘)至多付 $C e^{-K}\sum_i w_i h_i$。每条关联边在顶点占一半。取 $K=1+\log_+(1/E)$，用 (2) 得证。特别两个端点都有正权时，两个检验使用的是**同一份** $\Lambda^\sigma_e$，可在同一批位上判别。

举例，取[四分量一位试验](../reconnect/bit.md#固定的删失试验)，第一块信号 $q_i=a_i-1/2$，$U_i$ 为该页 $q_i^+$ 的 $2\sqrt2$ 倍。两标记相同，因为那里 $F,G$ 含块维数二而这里 $D_i=2q_i$。在该页方差有界的条件下，可取
$E\lesssim_\delta\sqrt{D/T+T}$，$D$ 此处为磁四阶亏损。三维最近邻零场在偶周期磁化率端点先取热力学极限，若在其[可积二荷纪录](../reconnect/expansion.md)上 $D\to0$，可先取 $D/T\to0,\ T\to0$，$Y_0\asymp R^3 b_R^2$。各固定尺度均可在充分大的有限周期图采用 (5)，再按给定次序取极限。这样不必先定义无限合并图上的角积分。

## 离散运输判据

按边取任意正耦合 $\pi_e$，两边缘分别受 $\Lambda_e^+,\Lambda_e^-$ 支配。可要求两侧的无色合并表 $\Gamma$ 完全相同，且取全质量，因为[相邻边 (4)](incidence.md#忘掉分面后的共同边缘)给两份完全相同的过边次数加权边缘。记 $m,\widetilde m$ 为两侧的离散信号，$w_i$ 在 $I$ 外置零。则
$$
 \begin{aligned}
    \sum_{e=ij}(w_i+w_j)\|\pi_e\|
       &\lesssim E(1+\log_+(1/E))^2\\
       &\quad+\sqrt{T/Y_0}\sum_{e=ij}(w_i+w_j)
                      \int\|m-\widetilde m\|_{\ell^2(I)}\,d\pi_e .
 \end{aligned}                                                       \tag{6}
$$
确实在两侧给定离散数据后，观测律是独立删失位。其相对熵至多 $C_\delta p\sum_j(m_j-\widetilde m_j)^2$，故任一端的选择概率差不超过该界平方根。两份错误概率之和补到一再用 (5) 即得。

若 $\sum_i w_i h_i$ 有正下界，取全质量时 (6) 左侧亦有正下界。因而在误差趋零时，即使只保留固定正加权质量，离散信号间的加权平均欧氏距离也至少是 $c\sqrt{Y_0/T}$。具体地，只有两块半边净数绝对值不相等的位置才有非零信号，两张表上 $M,a,b$ 一致的位置亦无需付费。这里给出了原判别在一张共同无色表上的必要条件，尚未构造费用为 $O(\sqrt{Y_0})$ 的半边耦合。
