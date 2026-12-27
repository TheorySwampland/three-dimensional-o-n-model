# 同带的各枚标记各选内尺度

**研究推导，待复核。** 本页用[窄带矩](../frame/stack.md#几何及单位)的三维三分量、偶周期磁化率端点与原温度周期热力学极限，沿用 $a_d,B_d,c_d$ 及 $s$ 处的两种增长。取 $3/2<\rho<3$，$0<\delta<1$。不要求 W。

## 短带内不等大的偶极

同带至多 $k$ 枚真二荷，各位置在 $Q_{Cs}$ 中，到两端空出 $\lambda s$。记
$$
     d_x=\max\big(1,\lfloor\min(\sigma s,\min_{y\ne x}|x-y|_\infty/100)\rfloor\big),
     \quad a_x=a_{d_x},\qquad c_x=c_{d_x}.
$$
最近距用标签，重合时距离零。$\sigma>0$ 可依赖固定几何及 $k$ 充分小。每个因子 $F_x$ 为 $z_x^2$ 或共轭，则[整层算子](slant.md#反射正空间)满足
$$
              \|J(\prod F_x)\|\le C_k\prod_x a_x c_x .              \tag{1}
$$

说明[小簇的带内估计 (2)](../frame/stack.md#一条带上只有一小簇)的修改。固定间隙，交替反射共轭，格距 $s$ 有界时用上确界。对 $d_x$ 落在固定底档的点，改用两枚普通真腿并付常数，允许这些普通腿在同点，每一条接到它们的普通边在本胞只须常数。其它点用 $I_x=\delta_x/\sqrt{a_x}$，近窗 $F$ 取半径 $d_x/16$ 的常数窗，高度 $1/(d_x^3\sqrt{a_x})$。底档普通腿的尺度看作一。$p_x(F)=V(x,F)\asymp\sqrt{a_x}$，窗自配有固定正底。各不同真点的窗互相分离。用
$$
             W_{ii}=1,\qquad W_{ij}=(A|i-j|)^{-1-\epsilon},
                    \quad 0<\epsilon<\delta ,
$$
先定充分大的 $A$ 再取 $\sigma$ 小。下列界常数与 $A$ 无关。

* 普通边在同胞由窗方差或距离上界付常数；异胞距 $D\gtrsim_\lambda s|i-j|$ 时付 $C W_{ij}$，因为 $a_s/a_x\lesssim d_x/s$。
* 一处真重复 $x$ 与一枚本地近窗 $F$，再有一枚任意普通腿 $P$，包括其它点的真腿或近窗，满足
  $$
        H_x(F,P):=\pi z_x^2\bar z_F\bar z_P
                           \lesssim a_x c_x W_{ij} .
  $$
  两枚都在本地用[内窗界 (3)](../replica/collar.md#不在内尺度要求纪录)，$c_x=1$ 用普通配对。对距 $D\gtrsim d_x$ 的未定标点 $y$ 有
  $$
             H_x(F,y)\lesssim_\eta
                c_x \sqrt{a_x}\,(D/d_x)^\eta a_D .                 \tag{2}
  $$
  事实上 $t\ge d_x$ 时
  $\max_{u\le t}(u/t)^{3-\eta}b_u\lesssim c_x(t/d_x)^\eta a_t$。
  对 $u\le d_x$ 的贡献用 $B_{d_x}$ 及 $X_t\ge X_{d_x}$；若 $c_x=1$ 直接用普通配对证明 (2)。对更大的最大点 $u$ 用[荷比比较](../twoplane/regular.md#结论)，因为该点为 $3-\eta$ 纪录，而它在 $d_x$ 处的包络至多 $B_{d_x}$。于是[从近窗沿半径换端 (3)–(4)](../larger/axial.md#沿半径逐步换一枚普通腿)从 $d_x$ 起给 (2)，第一步只须 $V(x,F)\asymp\sqrt{a_x}$ 及内窗界。取 $3-\eta>\rho$。对 $y$ 处普通腿除以 $\sqrt{a_y}$ 后的附加价为
  $$
         (D/d_x)^\eta a_D/\sqrt{a_x a_y}.
  $$
  同胞用 $a_D/a_x\lesssim d_x/D$；异胞用 $a_D/a_s\lesssim_\lambda |i-j|^{-1-\delta}$ 及两端 $a_s/a_x\lesssim d_x/s$。选 $4\eta<\min(1,\delta-\epsilon)$ 即可。窗内位置项同价。以 $F$ 作中间腿用[一访换端](../traceaxis/active.md#换端时的两项)，两枚任意伙伴的价即为 $C a_x c_x W_{ia}W_{ib}$，$a,b$ 为伙伴胞号。
* 两处真重复 $x,y$ 的互距为 $D$。给两处分别取上述本地窗 $F,G$，则
  $$
      K(x-y)\lesssim a_x c_x a_y c_y W_{ij}^2,\qquad
      \pi[z_x^2\bar z_y^2\bar z_F z_G]\lesssim a_x c_x a_y c_y W_{ij}.
  $$
  头一式用 (2) 前的包络分别付两端。第二式用[两次换端 (5)](../frame/dipole.md#从内窗传给大胞以外的腿)。为明确异径，除以 $p_x(F)p_y(G)$ 后目标上界取
  $C c_x c_y(D/d_x)^\eta(D/d_y)^\eta a_D$。把 $F$ 换成 $U_D$ 时，[根式 (5)](../larger/axial.md#两个净一荷同时换端)的两个误差平方，一项由 (2) 及近窗换至 $U_D$ 的一访价给出，另一项至多 $C K(x-y)/a_D$，因 $V(G,U_D)\lesssim p_y(G)$，$V(G,F)\lesssim p_y(G)p_x(F)/a_D$。换 $G$ 一样，两窗都是 $D$ 级时用[内窗 (2)](../replica/collar.md#不在内尺度要求纪录)，其包络取 $3-\eta$，分别按两端付费，$c_x=1$ 或 $c_y=1$ 的一端也可用该包络 $\lesssim_\eta (D/d_x)^\eta a_D$。换回单位后余下的距离价由上条同样吸收。再将 $F,G$ 换成其它伙伴，用[两个伙伴可以另选](../larger/axial.md#两个伙伴可以另选)，便是原两伙伴式中的 $c_d^2$ 改为 $c_x c_y$。

因此[实轴剥取](sector.md#指定一组或两组伙伴)和[普通断口先行](pursuit.md#每次只剥当前的一条普通边)逐字适用，每处重复固定除以自己的 $c_x$。同胞的两重复从只含两份本地偶极起步，以上述第二式作初值，再用[逐对添加 (3)](sector.md#远处只用固定的两个方向)补回本胞和其它胞，不需同胞全部标签同一尺度。底档的两枚普通真腿在随机方向式中只作可选腿。于是按[补窗及随机方向](orbit.md#证明)和原短带谱根证明得到 (1)。两端有固定多项式时，固定 $s$ 后仍按[端部的额外腿](../frame/thin.md#两端允许任意固定磁腿)处理。

## 可积的碰撞

另设 $1<\rho_0<3/2$，$b_l\lesssim(s/l)^{\rho_0}b_s$ 于 $l\le s$。则按各位置分别除以 $s^3 b_s$ 求和，(1) 的右端至多常数。事实上 $a_x c_x\le B_{d_x}\lesssim(s/d_x)^{\rho_0} b_s$。对每个标记选一条指向以外标记的边或常数项，边价 $(s/(1+|x-y|))^{\rho_0}$。先求入度零的点，余下每个圈用核的二阶范数，因 $2\rho_0<3$ 可积。

因此在[窄带矩 (1)](../frame/stack.md#几何及单位)里，每条带允许任意固定个真二荷，**不需彼此分离**。确实对每个尺度的固定幂，在角均值内用 Ginibre 合并各份，全部位置权补成常数窗，按上节逐带取算子范数。普通腿另用各自的普通带。允许有界份模板的和，取模类和 Hölder 如原文。特别一座磁盒可以先分成有固定底远离零高度的单个带；下文只用这种带。
