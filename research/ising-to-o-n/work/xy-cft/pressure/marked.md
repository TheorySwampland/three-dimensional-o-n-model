# 在真实场路标一点后，附近的余图响应有额外融合幂

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零全格距磁场极限](../normalization.md)。取[到任意同向外场](ghost.md)的单位
$$
   g_l=a_l^2=\langle z_0\bar z_{l e_1}\rangle_\infty,\qquad
   b_l^2=\langle z_0^2\bar z_{l e_1}^2\rangle_\infty,\qquad
   d_l=b_l/g_l,\qquad \Gamma_l=l^3 b_l .
$$
有限图在原格上只允许逐边减弱。$Q_N$ 外有任意非负第一轴场 $h$，令
$$
       W=W_{\lfloor N/8\rfloor},\qquad 1\le s\le N/1000,\qquad
       W\le\epsilon_0 a_s,\qquad x\in Q_{\lfloor N/40\rfloor}.
$$
$\epsilon_0$ 是充分小的固定常数。不要求 $Q_N$ 内保留完整的边。

在[真实横向路](../arm/pairing.md#一枚访问点) $\mu_{hh,h}$ 上，令 $T_x$ 为在 $x$ 的绝对时间，$q=1-T$ 为余图的平方振幅。记 $G^q(w,y)=\langle z_w\bar z_y\rangle_{q,h}$，$m^q_w=\langle X_w\rangle_{q,h}$，端点及作用都含实际振幅。取
$$
        l=1\vee|w-x|_\infty\le s/20,\qquad
        s/4\le |y-x|_\infty\le 2s .
$$
则有
$$
 \boxed{\begin{aligned}
   \int T_x G^q(w,y)\,d\mu_{hh,h}
        &\le C W^2 d_s\,g_s\, d_s/d_l,\\
   \int T_x m^q_w\,d\mu_{hh,h}
        &\le C W^2 d_s\,W\, d_s/d_l .
 \end{aligned}}                                                      \tag{1}
$$

右边的额外因子 $d_s/d_l$ 至多为 $C_\alpha(l/s)^\alpha$，任取 $0<\alpha<D_2-2\Delta$。这两式也适用于任意两组端标签的子测度。$G^q$ 同时上界余图撤场后的复二点、两倍的横向核。若 $\langle z_x^2\rangle_h\gtrsim W^2 d_s$，则按 $T_x$ 标记的概率测度有同一额外幂；若 $x$ 在交换两端的对称面上，按[端点分配 (6)](../arm/pairing.md#两端分配)，此时可只对两端真正的贯穿作归一化。

这里和[近处加入一枚测试桥](../axis/shadow.md)一样，在原路上保留余图测试。对已经标记的场路，可以直接留下真实两臂，所需三荷的额外幂来自一次共同负源比较。

## 保留被选格点

令 $C_h$ 表原图磁矩。先在任意有限图上有
$$
 \begin{aligned}
 \tfrac12\int T_x G^q(w,y)\,d\mu_{hh,h}
            &\le C_h(2x+w-y),\\
 \tfrac12\int T_x m^q_w\,d\mu_{hh,h}
            &= C_h(2x+w).
 \end{aligned}                                                       \tag{2}
$$
用[两枚同点标腿](../arm/pairing.md#一枚访问点)切开 $x$ 处的接合。切开的一次停留分成两次，两个时间之和恰为先前时间，故绝对时间密度也允许继续读同一余图，见[多桥的实际时间 (4)–(5)](../../non-gaussianity/traceaxis/active.md#普通链的绝对时间)。新两腿都当作正复腿，指定各自接到一枚实际纵场腿，每条收缩给一。然后才读剩余的 $w-y$ 或 $w$。未要求 $w,y$ 直接互配。去掉两枚 $x$ 腿必须到场的限制时，第一式只增不减，因为异号互配给二，同号互配为零，其余项非负。第二式只有同号外腿，限制自动满足。取余图读数为一时同理有
$$
              \tfrac12\int T_x\,d\mu_{hh,h}=C_h(2x).
$$

## 三枚正腿的同号比

(2) 右侧按 Ginibre 先补齐普通边。仍保留原纵场，接到一个共同自由点 $\star$，写 $C$ 为增广图的零场复磁矩。只需试一枚负源
$$
       Z_\omega=\frac{z_\star}{W}+\frac{z_y}{g_s},\qquad
       c(S)=\frac1{|S|!}\left\langle
                    \prod_{u\in S} z_u\,\bar Z_\omega^{\,|S|}
                             \right\rangle .
$$
$S$ 是带重数的正标签表。因为 $y$ 远离 $x$ 与 $w$，全格自由二点下界及 Ginibre 给 $c(x)\ge c_0>0$。对大自由盒先取足够大再用。另有
$$
                 c(x,x)\lesssim d_s,\qquad
                 c(x,w)\lesssim d_s/d_l .
$$
第一式只用
$$
   C(2x-2\star)\lesssim W^2d_s,\qquad
   C(2x-\star-y)\lesssim W b_s,\qquad
   C(2x-2y)\lesssim b_s^2 .
$$
这是[六个半空间](../amplitude/face.md)及[内区上界](../amplitude/interior.md)。第二式把各上界除以 $d_l$ 即可。依次由[同号两腿](../amplitude/split.md#结论)、[留一根外腿](holder.md#保留一根外腿的裂腿界)及[局部四腿 (4)](ghost.md#增广图内的输入)得到。距离倍率只作固定倍数放宽，若 $l$ 已与 $s$ 可比，也可直接用普通 Wick 及 $m\le W$。

用[共同负源的同号稳定性](../axis/shift.md#反号源固定后的同号比)，有
$$
           c(x,x,w)\le \frac{c(x,x)c(x,w)}{c(x)}
                       \lesssim d_s^2/d_l .
$$
具体在 $\langle\exp(\sum t_i z_i+\bar Z_\omega)\rangle$ 先微分一次 $t_x$，再在零点对 $t_x,t_w$ 取 Rayleigh 比较。整体角积分使微分的系数恰等于上述 $c(S)$。有关起伏宽度的相同论证见[沿树给同号比](../virial/forest.md#对每条树边使用一次同号比较)。展开 $\bar Z_\omega^3$，分别只留 $2\star+y$ 和 $3\star$，得到
$$
     C_h(2x+w-y)\lesssim W^2 g_s d_s^2/d_l,\qquad
     C_h(2x+w)\lesssim W^3 d_s^2/d_l .
$$
代回 (2) 即证 (1)。

## 一个低损失窗中总共留了多少时间

取 $o$ 使 $Q_{2s}(o)\subset Q_{\lfloor N/40\rfloor}$。令 $B=Q_{2s}(o)$，$f$ 为其均匀概率。以 $G_0$ 表原图撤场的复二点，$G_{q,0}$ 表余图撤场的复二点，写
$$
         Z_B=\frac{G_0(f,f)-G_{q,0}(f,f)}{g_s},\qquad
         D=\sum_{x\in Q_{\lfloor s/4\rfloor}(o)}T_x .
$$
另设 $G_0(i,j)\ge c_* g_s$ 于 $B$。例如在其充分大的固定倍邻域保留完整普通边，则由[留盒探针](../arm/transfer.md#保留软端占据)成立。对 $0<z<1$ 有
$$
 \boxed{\qquad
    \int D\,\mathbf1_{\{Z_B\le z\}}\,d\mu_{hh,h}
      \le C_{c_*,\alpha} (z+s^{-3})^{\alpha/3}
                                      \frac{W^2}{g_s}\Gamma_s.
 \qquad}                                                            \tag{3}
$$
对每个 $x$ 选 $w$ 在 $Q_r(x)$ 均匀，$y$ 在 $s/2\le |y-x|_\infty\le s$ 上均匀，独立。取 $r=\lceil A z^{1/3}s\rceil$，$A$ 充分大。若 $r>s/20$，用总量 $\int T_x d\mu_{hh,h}\le C W^2 d_s$ 即可。其余情形，因 $G_0-G_{q,0}$ 逐项非负，在 $Z_B\le z$ 时两邻域间二点的平均损失至多为 $C(s/r)^3 z g_s$。故 $G^q(w,y)$ 的平均至少为 $c_*g_s/2$。将 (1) 的第一式对两位置平均，再按 $x$ 求和即得 (3)。

(3) 说明若一条实际贯穿在这个窗有至少 $\kappa\Gamma_s$ 的时间，则该窗仍为低损失窗的路质量至多为 $C\kappa^{-1}(z+s^{-3})^{\alpha/3} W^2/g_s$。没有把进入这个窗本身视作已留下二荷单位的时间。
