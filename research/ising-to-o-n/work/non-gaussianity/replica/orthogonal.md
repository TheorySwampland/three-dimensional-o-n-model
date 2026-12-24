# 小一访下的独立性及高斯窗的混合响应

**研究推导，待复核。** 取任意有限零场铁磁 XY 图，实际平方半径 $a_i\ge0$ 可以不等。可把它用作[逐层删圈](packet.md)里的一张确定角图。设
$$
     z_i=\sqrt{a_i}\,e^{\mathrm i\theta_i},\qquad
     X_i=\sqrt2\Re z_i,\qquad Y_i=\sqrt2\Im z_i,
     \qquad C=\sum_i v_i\Re z_i^2 .
$$
$v,f,F$ 逐点非负，允许随图改变。置 $V(f,F)=\langle X_fX_F\rangle$，
$$
     B(f,F)=\langle C X_f X_F\rangle
         =\tfrac12\sum_i v_i\langle z_i^2\bar z_f\bar z_F\rangle
         =\int w\,d\mu^a_{f,F},\qquad w=\sum_i v_i T_i .
$$
首等式后的化简用旋转对称性，末式是[实际时间的一访](../traceaxis/active.md#普通链的绝对时间)。例如可取 $v=\mathbf1_D/m$。

## 结论

在一列这样的图上，假设
$$
       V(f,f)+V(F,F)+\langle C^2\rangle\le K,\qquad B(f,f)\to0 .
                                                                    \tag{1}
$$
则 $(C,X_f)$ 的任意联合弱极限中两者独立。若再有
$$
                3V(f,f)^2-\langle X_f^4\rangle\to0 ,
$$
则
$$
                  \boxed{\qquad B(f,F)\longrightarrow0 .\qquad}     \tag{2}
$$
这里只用 $C$ 的二阶矩上界，不需要 $F$ 的四阶亏损小。附加的高斯条件指在所用的角图上成立。在球面原图有 W 时，不能直接将这一条件用于任选的角图及依图选择的 $f$。

## 振幅和任意斜率有界的测试

令 $r_i=(\Re z_i)^2$，则 $C=\sum_i v_i(2r_i-a_i)$。给定 $r$，两个实色分别是无场 Ising。由[两块振幅的格条件](../../os/vector/cluster.md#振幅单调差与正链权)，$r$ 有 FKG，且 $\langle X_f^{2k}\mid r\rangle$ 逐点递增。对 Lipschitz 函数 $\phi$，两个函数 $\operatorname{Lip}(\phi) C\pm\phi(C)$ 都递增。因此对 $k\ge1$，
$$
 \begin{aligned}
   |\operatorname{Cov}(X_f^{2k},\phi(C))|
       &\le \operatorname{Lip}(\phi)\langle C X_f^{2k}\rangle\\
       &=\operatorname{Lip}(\phi)\binom{2k}{2}
           \int w\langle X_f^{2k-2}\rangle_{a-T}\,d\mu^a_{f,f}\\
       &\le \operatorname{Lip}(\phi)\binom{2k}{2}
                 (2k-3)!!\,V(f,f)^{k-1} B(f,f).
 \end{aligned}                                                       \tag{3}
$$
约定 $(-1)!!=1$。中间的[张量切口](../tensor/cut.md#原格点恒等式)只用一枚张量。选出它所在的磁端对，积分掉整条被选桥，余下磁端在扣掉该桥时间的图上取矩。末步用角度 Ginibre 给出的随半径单调性和[单窗矩上界](../amplitude/tilt.md#一根外腿的高阶相对估计)。奇阶的协方差按对称性恒为零。对有界 Lipschitz 测试及任意固定实 $u$，可将 (3) 直接求和用于 $e^{uX_f}$，右侧成为
$$
                \tfrac12\operatorname{Lip}(\phi) u^2
                    e^{u^2 V(f,f)/2} B(f,f).
$$
由一致的磁指数矩界，取弱极限即得所述独立性。

## 混合桥的时间不会丢到大值

写 $\psi_L(t)=\operatorname{sgn}(t)(|t|-L)_+$。在 $f,F$ 桥上将路径指定给第一实色。由[共同染色](../traceaxis/color.md#一份公共的底层测度)，$C$ 在原图与余图的差恰为 $w$。余图读数 $U$ 的律关于零对称，于是
$$
      \langle X_f X_F\psi_L(C)\rangle
          =\int\mathbb E_{a-T}
                        \frac{\psi_L(w+U)+\psi_L(w-U)}2\,d\mu^a_{f,F}
          \ \ge\int(w-L)_+\,d\mu^a_{f,F}.
                                                                    \tag{4}
$$
确实被积函数非负，又有 $\psi_L(t)\ge t-L$。左侧至多
$$
      \langle C^2\rangle^{1/2}
      \langle X_f^4X_F^4\rangle^{1/4}\Pr(|C|>L)^{1/4}
                         \le C_K L^{-1/2}.
$$
故 $w$ 对这些未归一混合桥一致可积。这里没有要求两窗之间的协方差有正下界。

## 整条桥以后的实场

记 $Z_a(u)=\langle e^{uX_f}\rangle_a$，取 $u>0$ 固定。在一枚张量所在的普通桥上，若一个端点为 $F$，另一端有一枚 $f$，其余全是 $f$。若两个端点全是 $f$，余图多出一枚 $F$。因而
$$
 \begin{aligned}
 \langle C X_F e^{uX_f}\rangle_a
     ={}&u\int w Z_{a-T}(u)\,d\mu^a_{f,F}\\
       &+\tfrac12 u^2\int w
               \langle X_F e^{uX_f}\rangle_{a-T}\,d\mu^a_{f,f}.
 \end{aligned}                                                       \tag{5}
$$
每项按实场幂展开即可，也可直接按上一节的染色。两项非负。第二项是 $O_{K,u}(B(f,f))$。

若沿子列 $V(f,f)\to0$，直接对 $\langle C X_fX_F\rangle$ 用 Cauchy 和磁四阶上界即可。余下可取 $V(f,f)$ 有固定正底。在 (2) 的附加条件下，
$$
    \int[Z_a(u)-Z_{a-T}(u)]\,d\mu^a_{f,F}
       =V(f,F)Z_a(u)-u^{-1}\langle X_F e^{uX_f}\rangle_a
           \longrightarrow0 .                                     \tag{6}
$$
等号只须选出 $F$ 所在的普通桥。极限由[任意弱腿的交错估计 (1)](../amplitude/tilt.md#一根外腿的高阶相对估计)逐阶使用，再用高斯级数支配得到。若 $V(f,F)=0$，相应桥质量为零。被积差非负且有一致常数上界，因 XY 的每个同轴偶矩在减小半径后不增。故由 (4)，在 (6) 左边乘入 $w$ 仍趋零。用 $\mathbb E_u$ 表示实场 $u X_f$ 的归一倾斜，由 (5) 可知
$$
                 \mathbb E_u[C X_F]=u B(f,F)+o_{K,u}(1).
                                                                    \tag{7}
$$

## 让实场任意大

取 $(C,X_f,X_F)$ 和 $B(f,F)$ 的共同收敛子列。在极限律上仍用 $\mathbb E_u$ 表示同一倾斜。对每个固定 $u$，(7) 左边也收敛到极限中的读数，因 $\langle C^2\rangle\le K$ 且磁窗有一致的各阶指数矩，故乘积一致可积。由独立性，极限律满足
$$
                    \mathbb E_u C=0,\qquad\mathbb E_u C^2\le K.
$$
另有 $\operatorname{Var}_u(X_F)\le K$，先在每个有限图由[留一轴的实场协方差支配](../../continuity/real-wick.md#被标记的一条路)得上界 $\mathbb E_u Y_F^2$。给定 $r$，加实场的配分比随 $r$ 递增，$Y_F^2$ 的条件均值递减，故由 FKG 此上界至多 $V(F,F)$。磁矩可直接取极限。于是 (7) 给出
$$
                     u\lim B(f,F)\le K .
$$
对任意正整数 $u$ 都成立，得到 (2)。
