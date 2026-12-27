# 齐次外场下全部净端点方差的上斜率

**原格推导，待复核。** 三维临界最近邻自由 XY，使用[全尺度单位及正场](../operator/field.md#全尺度单位)。不假定全格距收敛 W。写 $g_R=a_R^2$，$H_R=(R^3a_R)^{-1}$，取 $R$ 足够大，$h/H_R$ 在任意固定正紧区间内。$M=M(h)$ 是磁化，$K_h(x,y)=E_h[\sin\theta_x\sin\theta_y]$。用[两号端点](../operator/cloud.md#格点上的精确过程)的净计数 $Q(f)$，$f$ 为有限支撑的实表。取场导数时固定测试和空间单位。

## 结论

令 $\partial=h\,d/dh$，
$$
   T_h(f)=\operatorname{Var}_h Q(f)
             =\tfrac12 h^2\sum_{x,y} K_h(x,y)(f_x-f_y)^2.
$$
存在 $c>0$，与支撑大小和表形状无关，使
$$
      \boxed{\qquad 0\le\partial T_h(f)\le(2-c)T_h(f).\qquad}      \tag{1}
$$
每格胞内可把场按任意概率拆成不同标签，对不同标签使用不同测试。相应地，(1) 包含每枚端点独立在格胞内均匀取点、有界紧支可测 $f$ 的情形。对任意一个磁聚点的连续正场净计数，按同一固定物理单位也有 (1)。

在不拆标签的格图上还有逐频率比较。设
$$
    \mu_h(z)=R^3 h^2 K_h(0,z),\qquad
    F_h(\xi)=\sum_z \mu_h(z)\cos(\xi\cdot z),\qquad
    V_h(\xi)=F_h(0)-F_h(\xi).
$$
则对 $\xi\in[-\pi,\pi]^3$，
$$
 \boxed{\quad
          (2-\partial)V_h(\xi)
             \ \asymp\ V_h(\xi)
             \ \asymp\ \min(1,R^2|\xi|^2).
       \quad}                                                      \tag{2}
$$
这给出全范围内横向协方差所成的二次型对齐次剂量的严格响应。左端的正下界不能解释成每一对点的逐项相对下界。

## 零频率的损失

由[正场 Ward 恒等式](../../lee/response.md#正场与分离源)及[正场导数](../operator/field.md#零动量与二阶矩)，
$$
 \begin{aligned}
     F_h(0)&=R^3 h M\asymp1,\\
     (2-\partial)F_h(0)
        &=R^3 h(M-hM')
          = R^3 h^2\sum_z \big[M^2-E_h(z_0 z_z)\big]\ge c_0>0 .    \tag{3}
 \end{aligned}
$$
这里 $z_x=e^{\mathrm i\theta_x}$，求和指标 $z$ 表位移。第二行用
$K_h(0,z)-\operatorname{Cov}_h(\cos\theta_0,\cos\theta_z)=M^2-E_h(z_0 z_z)$。每项非负。在 $|z|\le\delta R$，由[近处同号上界 (11)](../relative/contact.md#未加脉冲的实际源表线性无关)选固定小 $\delta$ 得 $E_h(z_0 z_z)\le M^2/2$。在整个剂量紧段上同样成立，因为[局部比较 (8)](../operator/envelope.md#一次局部下界)只需 $M\asymp a_R$、同点二荷 $\lesssim b_R$ 及全尺度的严格荷比下降。只求和这部分即得 (3)。

## 频率和剂量的统一界

取 $p<3/2$ 如[横核上盖 (4)](sparse.md#一个真实场下的协方差界)，则
$$
       0\le\mu_h(z)\le C R^{-3}
           \left[1+\left(\frac R{1+|z|}\right)^p\right] e^{-c|z|/R}.
                                                                    \tag{4}
$$
取剂量紧段稍扩大，上界仍成立。由横核半正定，$F_h(\xi)\ge0$。选 $|\xi_1|$ 为三坐标中最大的一项，以第一坐标为时间。对 $m\ge0$，
$$
        U_m=\sum_{w\in\mathbb Z^2}\mu_h(m,w)\cos(\xi_\perp\cdot w)
$$
非负非增。确实，把一层的正弦自旋乘平面波截在大方块中，取相隔 $m$ 层的共轭配对，除以方块的格点数，再取极限。每次配对由[非负自伴的层转移](integer.md#格层上的磁窗)给出非负非增数列，取极限由 (4)。同一上盖给 $U_0\le C/R$。故对时间频率的余弦和作一次分部求和，结合 (3) 得
$$
                   0\le F_h(\xi)\le C/(1+R|\xi|).                   \tag{5}
$$

对数剂量的二阶导数也一致有界。先取有限图、有限支撑 $f$，由[相位 Hessian 的全阶估计 (6)](acute.md#固定个外权导数)有
$$
             |\partial^j T_h(f)|\le C^{j+1} j!\,T_h(f).
$$
对数剂量方向是所有正类取 $1$、负类取 $-1$，振幅为二。固定 $h,R$ 送自由穷竭时，由实轴收敛和此估计给出的共同小圆盘，导数也收敛。对 $\exp(\mathrm i\xi\cdot x)$ 截在大立方体，分别取实部与虚部的方差再相加，乘 $R^3$ 并除以格点数。实轴极限为 $V_h(\xi)$，由 (3) 一致有界，因而全部导数界保持。$F_h(0)$ 的相同界由[单点谱表示](../../lee/response.md#单点谱表示)给出。于是 $\partial^2 F_h(\xi)$ 在稍大的实剂量段上一致有界。

对数剂量轴上，一个非负函数具有一致的二阶导数上界及一致的值上界时，在内段有 $|F'|\lesssim\sqrt F$。沿导数反方向取长度为小常数乘 $\sqrt F$ 作 Taylor 估计即可，零点用非负性。故
$$
        |(2-\partial)F_h(\xi)|\le C(1+R|\xi|)^{-1/2}.              \tag{6}
$$
这一论证不要求对绝对值求和下的 $\partial K_h$ 预先假定逐点指数界。

## 从大频率回到任意频率

(3)、(6) 给 $R|\xi|\ge A$ 时 $(2-\partial)V_h(\xi)\ge c_0/2$，$A$ 充分大固定。由横向核随场下降，对 $\tau>0$，
$$
       \mu_h(z)-e^{-2\tau}\mu_{h e^\tau}(z)\ge0.
$$
对任意整数 $k\ge1$，乘 $1-\cos(k\xi\cdot z)\le k^2(1-\cos(\xi\cdot z))$ 后求和，除以 $\tau$ 送零，得到
$$
       0\le (2-\partial)V_h(k\xi)
                     \le k^2(2-\partial)V_h(\xi).
$$
当 $0<R|\xi|<A$ 时取 $k=\lceil A/(R|\xi|)\rceil$，则 $k|\xi|\le 2A/R<\pi$。这给出 (2) 中最左项所需下界，零频率两边均零。由 (4)，
$V_h(\xi)\lesssim\min(1,R^2|\xi|^2)$。最后[整数流的增边导数 (4)](../../continuity/cumulant.md#增边导数)给有限图 $\partial T_h(f)\ge0$，传到全格再传到平面波即有 $\partial V_h(\xi)\ge0$，证完 (2)。对 $f$ 作 Fourier 展开得 (1)。

## 拆分和连续极限

若有格胞内标签，将其平均测试记为 $\bar f_x$，方差记为 $v_x$。由 $T_h$ 的表达式及 Ward 等式，
$$
              T_h(f)=T_h(\bar f)+hM\sum_x v_x .                   \tag{7}
$$
同格胞的两枚标签也按独立取样。第二项逐项使用 (3) 及 $M'\ge0$ 即得 (1)。

令连续剂量 $t$ 在正实紧段，取 $h=t H_R$。沿任一收敛的零场磁子列，[局部全变差与带指数计数权的收敛](../operator/cloud.md#局部全变差)给每个固定 $t$ 上的 $T_h(f)$ 极限。上文统一导数界给全部实轴导数的收敛，故 (1) 保持，$\partial$ 换作 $t\,d/dt$。沿各尺度自然单位取紧段再用比较，原格上 (1) 可取同一 $c$ 适用于一切充分小的 $h$。确实 $H_R\to0$，且相邻尺度之比有界。因而连续极限亦可用同一 $c$ 对全部 $t>0$ 成立。
