# 在物理质量方向上比较真实细面磁通

**研究推导，待复核。** 在[规则立方格的周期质量模型](../lattice/physical.md)上证明逐细面线积分的比较，允许局部质量表、实际质量导数、重合外荷、任意固定阶和实特征函数。方法是先用[原积分中的复平移](shift.md)，再估计片上留下的复位移。所有估计沿原来同一列使用。

## 比较式

用[复平移](shift.md#块内投影)的 $H,h,t,P,Q,u,w,\phi$，记
$$
        K_R(H,H')=c\langle Ph,Ph'\rangle .
$$
这是直接由自由块几何算出的双线性型，不含 $\tau$ 或标量的参数。所有块面读数 $\eta,B,\mathcal M$ 及[实质量表](mass.md#约定) $\tau_\bullet$ 也如该处。$q$ 为各单极的粗荷表。取
$$
 \begin{aligned}
     b_p(H)&=h_p+\phi_x(i)-\phi_y(j),
                   &&p=(i,j),\ i\in x,\ j\in y,\ x\ne y,\\
     \pi_{e,p}&=\frac{r_{\tau_e}(\xi_p)^2}
                    {\sum_{p'\mapsto e}r_{\tau_e}(\xi_{p'})^2},
                   &&p\mapsto e=(x,y),\\
     \bar b_e(H)&=\sum_{p\mapsto e}\pi_{e,p} b_p(H).
 \end{aligned}                                                       \tag{1}
$$
$\phi_x$ 的常数用块中心取零，$r_\tau(\xi)$ 为[半空间剖面 (6)](../lattice/patch.md#从离散梯度到半空间剖面)。在整张界面，包括棱边附近，用同一切向余类规定 (1)。在全格自由 XY 每条键 $e$ 上使用强度 $\beta_e=\beta(\tau_e)$，把它写成各有强度 $\beta_e\pi_{e,p}$ 的平行余弦键。其整数流为 $l_p$，$N_e=\sum_{p\mapsto e}l_p$。约束只用 $\partial N=q$，归一为零荷配分。记此积分为 $[q;\cdot]_{\parallel}$。

**定理。** 对上述任意固定数据，有某个 $b>0$ 使
$$
\boxed{\begin{aligned}
 &e^{K_R(H,H)/2}
  \left\langle\mathcal M B(A)e^{i\langle\eta,A\rangle+i\langle h,X\rangle}
                                \right\rangle_{\tau_\bullet}\\
 &\hspace{8mm}=
   [q;B(N)e^{i\langle\eta,N\rangle+i\sum_{p\ {\rm 跨块}}b_p(H)l_p}]_\parallel
                                  +O(e^{-bR}) .
\end{aligned}}                                                       \tag{2}
$$
可以在两边同时作固定阶的 $t$ 微分及[紧盒质量表的方向微分](mass.md#定理)，误差仍为 $O(e^{-b'R})$，允许重新选择 $b'>0$。各 $\tau_e$ 的导数会同时作用于 $\pi_{e,p}$ 和 $\beta_e$。对每个 $R$ 先取允许环面的任意热力学聚点。估计在包含比较盒的有限环面上已经成立。

若 $H_1,\ldots,H_s$ 的支撑互离，每个只在零求一次导数，(2) 给**无需减除的真实磁通**，
$$
  \boxed{\begin{aligned}
    &\left\langle\mathcal M B(A)e^{i\langle\eta,A\rangle}
                           \prod_{i=1}^s\langle h_i,X\rangle\right\rangle\\
    &\qquad =
      [q;B(N)e^{i\langle\eta,N\rangle}
                   \prod_{i=1}^s\langle\bar b(H_i),N\rangle]_{\rm XY}
                                       +O(e^{-b'R}).
  \end{aligned}}                                                       \tag{3}
$$
事实上两个不同的窗不在同一块出现，故 $K_R$ 的交叉项精确为零。给定每条边两种方向的箭头总数，平行键的标号独立按 $\pi_{e,\cdot}$ 分配。每个界面最终只碰一窗，条件期望即得 (3)。该恒等式也可随实质量参数微分。对同一窗，反向由 (2) 在真空得
$$
        \operatorname{Var}\langle h,X\rangle
          =K_R(H,H)+[0;(\textstyle\sum b_p(H)l_p)^2]_\parallel
                                         +O(e^{-b'R}).
$$
当 $dH$ 非零时第一项与 $ck/R$ 同阶，趋于无穷。相位补偿式 (2) 不把补偿后的有限格距函数预设为特征函数。

## 先用有界的实相位

先对左端使用[复平移 (4)](shift.md#原格积分的复平移)，把 $h$ 换成 $h-u$，外面还留 $\exp(c\|w\|^2/2)$，它及任意固定阶 $t$ 导数一致有界。在 $Q_{L+1}$ 删去抑制链的跳跃交叉项并从 Maxwell 中去掉表面角，把 $(X,A)$ 换成新磁通与穿面整数和，得到中间式。此步对实质量及实 $t$ 的误差为 $O(\exp[-c_0\exp(3R)])$，允许任意固定阶的 $t$ 导数。确实，此时只剩实相位，$h-u$ 的 $\ell^1$ 范数至多为 $k$ 的固定幂。实际与去角磁通之差仅为表面角的旋度。按[真实质量比较的第一层](mass.md#实轴比较的两层误差)，总变差、表面角的二阶矩及原始磁通的高斯支配足以支付这些代价。任意固定阶质量微分也成立，先用[半径中心矩](mass.md#原正测度的粗导数界)给前后各阶 $k^{C_p}$ 粗界，再用第一层的单边差商。这里不能在原积分的 $e^{K_R/2}$ 尚未消去时调用总变差。

固定跨块整数和细点外荷 $Q_{\rm ext}$ 后，块 $x$ 的内部净流出是 $p_x=Q_{{\rm ext},x}-\sum_{p\sim x}\ell_{x,p}\delta_{i_{x,p}}$，$\ell_{x,p}$ 按该块流出取号。按[块内高斯求和](../lattice/plaquette.md#块内积分)，梯度部分给 $-i\langle\phi_x,p_x\rangle$，合并跨块正好给
$$
             i\sum b_p(H)l_p-i\sum_x\langle\phi_x,Q_{{\rm ext},x}\rangle .
                                                                    \tag{4}
$$
第二项及其方向导数至多 $C/(\sqrt k R)$，因为中央取样云半径不超过 $\sqrt k$，由[梯度上界 (1)](shift.md#块内投影)即可。其余无散部分只剩 $w$。在该块，除以无源无位移的内部配分后，原来乘子 $\mathcal R_x(v_x)$ 改为
$$
   e^{-c\|w_x\|^2/2}\mathcal R_x(v_x+i y_x),
     \qquad
      v_x=-E DG p_x/\sqrt c,\qquad y_x=\sqrt c\,E w_x .              \tag{5}
$$
这是标准高斯特征函数的平移公式，对片权的每一个 Fourier 项分别成立，或直接用高斯密度卷积。$E$ 是选择片坐标的映射。$w$ 属 $P$ 的像，故高斯协方差 $cP$ 确实给上式。所有 (5) 的显式高斯项精确消掉刚保留的外因子。并且
$$
          \sum_x\|y_x\|_2
             \le C R^{3/2}\sqrt c\,\|w\|_2
             \le C R\sqrt c/d=O(e^{-b_0 R}),                        \tag{6}
$$
因为 $d\asymp e^{R/4}$。

## 许多片的小复位移

给一块省去下标。对实参数、实 $v,y$，片位置协方差 $\Gamma$ 有一致正下界，片乘积非负。将卷积写成均值 $v+i y$ 的高斯密度，直接取模得
$$
        |\mathcal R(v+i y)|
            \le e^{\langle y,\Gamma^{-1}y\rangle/2}\mathcal R(v)
            \le e^{C\|y\|_2^2}.                                     \tag{7}
$$
在其它块尚未比较时，保留第一个上界中的 $\mathcal R(v)$ 很重要。沿任一单位实向量在 $v+i y$ 附近取固定半径的复盘，(7) 及 Cauchy 给每阶方向导数的一致界，只需 $\|y\|_2\le1$。

还需要对片质量表的任一方向 $s$，在实紧集内有
$$
         |\partial_s^p\mathcal R(v+i y)|
                \le C_p(1+\|v\|_2^2)^p,\qquad \|y\|_2\le r_*           \tag{8}
$$
及同样的任意固定阶单位位移导数界，$r_*>0$ 固定充分小。[弱相关高斯引理](analytic.md#移位小的片和任意移位的片)中 (1) 的证明对小条带内复位移原样成立。小位移片处本来就允许复数，大位移只用单片在条带中的统一上界，因此在固定复质量盘有 $\exp(C(1+\|v\|_2^2))$ 界。盘的实直径上由 (7) 有固定常数界。按[半盘调和测度估计](analytic.md#由实轴取回多项式)再作 Cauchy 即得 (8)。在稍小位移条带内沿固定个实方向再作 Cauchy 即得混合估计。每一方向可先归一到二范数一。由 (8) 和[单孔范数 (4)](../lattice/patch.md#穿流标签的分离)，
$$
   \left|\partial_s^p\big(\mathcal R_x(v_x+i y_x)-\mathcal R_x(v_x)\big)\right|
                    \le C_p(1+T_x)^{2p}\|y_x\|_2,                  \tag{9}
$$
其中 $T_x=\sum_{p\sim x}|l_p|$，常数允许依赖单极数。对 $t$ 取正阶导数时，把右端 $\|y_x\|_2$ 换成各测试的该范数之和即可。

## 恢复余弦标签

将 (5) 中的复位移逐块换回实位移，用乘积差逐项求和。对选中的一块用 (9)，其它未微分块均保留 (7) 第一项。额外因子相乘至多 $\exp(C\sum_x\|y_x\|_2^2)$。在质量和 $t$ 的固定阶混合导数中，至多再删固定个被微分块的乘子，按 (8) 支付其穿流次数的固定幂。每删一块的真空代价为常数，由删后次数矩和 $\mathcal R_x(v_x)\ge e^{-C T_x^2}$ 的真空下界。按[自能平均及次数矩估计](mass.md#去掉片真空以后的细导数界)，包括分母微分，每项代价至多为 $R$ 的固定幂。$t$ 作用在 (4) 第一项时，$\sup_p|b_p(H)|\le C/R$，至多按 $O(R^3)$ 块求穿流次数。用 (6) 可吸收全部这些幂。去掉 (4) 第二项的费用同理至多为 $C_p R^{C_p}/\sqrt k$。

余下的插入只看穿面整数及其标签。固定实表参数下，[逐角余弦比较](../lattice/physical.md#证明)及[保留平行标签的总变差估计](space.md#局部概率核)给 (2) 右端。实质量表的情形使用[各面各自的温度替换](mass.md#实轴比较的两层误差)，只在比较盒内部改变。Riemann 和的最后调整正对应 (1) 的 $\pi$。固定阶 $t$ 导数所付穿流次数的多项式，可以用前后任意固定高阶矩和总变差插值吸收。

最后对这段误差取质量导数。调整后、尚未替换余弦的实乘子满足 (8)，故各阶代价至多是 $R$ 的固定幂。右端在角表示的每条平行强度及任意固定阶质量导数为 $O(k^{-2})$，此由半空间剖面的光滑性和紧集正下界得到。每个界面求和仍为常数。对实标签相位用零荷配分取模控制，混合多项式用相位导数，故同样只有 $R$ 的固定幂。用[第二层差商](mass.md#用小单边差分收回原导数)即可。这证明全部所述导数的 (2)。
