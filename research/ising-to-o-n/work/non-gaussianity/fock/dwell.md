# 三分量在同一座胞的一访和实际时间

**研究推导，待复核。** 接[同层窗中心化](cyclecenter.md#结论)。三维最近邻零场三分量单位球面，偶周期磁化率端点及原温度的偶周期热力学极限。采用[移动边界的时间估计](../frame/stay.md#结论)中 $s,D_s,m_s=s^3b_s,R=2^n,A,\Pi,q$ 的读法。仍要求
$$
       B_s\lesssim b_s,\qquad
       g_r\lesssim (s/r)^{1+\delta}g_s\quad(r\ge s),\qquad
          3/2<\rho<2,\qquad (\sqrt5-1)/4<\delta<1 .
$$
不用 W。

## 结论

任给 $m,\theta>0,\ p\ge1$，有充分大的固定 $A$ 和固定尺度下界，使除去 $\Pi$ 质量 $O_m(R^{-m})$ 后，至多 $\theta n$ 个所选二进尺度失效。在每个有效尺度，统一对真实读取中所有满足 $q=1$ 于 $x_1>-As$ 的时刻、所有 $x\in D=D_s$ 及任意非负弱端 $P$ 有
$$
  \boxed{\begin{aligned}
      \langle z_x^2\bar z_{\mathbf1_D}^2\rangle_q
                                &\gtrsim s^6 g_s b_s,\\
      \int T_x\,d\mu^q_{P,\mathbf1_D}
                                &\gtrsim m_s V_q(P,x),\\
      \int (T_D/m_s)^p\,d\mu^q_{P,\mathbf1_D}
                                &\lesssim_p V_q(P,\mathbf1_D),\\
      \mu^q_{P,\mathbf1_D}\{c\le T_D/m_s\le C\}
                                &\ge c\,V_q(P,\mathbf1_D).
           \end{aligned}}                                           \tag{1}
$$
这里 $P$ 可以是任意活动点，常数不以其响应有正底为条件。这将所引页的四分量时间结论在上述范围转给三分量。终窗仍是本地窗。

## 从有限宽的同层窗回到真点

对每一 $x$ 用朝 $D$ 内的[八分体](../larger/octant.md#只向一侧选盒)选取满足[同层窗 (1)](smear.md#把一根真腿放在固定宽的窗中)的 $f$，只有固定有限个模板，离 $x$ 所在层有固定比例间隙。沿用该页的 $J=J(0)$，截去 $|n|>L$ 的项得 $J_L$。置 $H=\pi[z_J^2\bar z_f^2]\asymp c_s$，测
$$
                    F_L=\Re(z_{J_L}^2\bar z_f^2)/H .
$$
给定第一平面振幅后，条件角矩非负且关于这些振幅递增。实际时刻检测下偏差时把此平面放在被动块，以余下单轴读取旧桥。

按[中心化算子 (1)](cyclecenter.md#结论)和[同层窗尾 (4)](smear.md#两枚同号腿的分离费用)，在间隙 $As$ 留出一半以后，$F_L-1$ 在振幅端点间的算子界至多 $o_A(1)+C/L$。固定 $L$ 再取足够大的 $s$，截断模板完全在中央 $O(s)$ 带内，按[单侧选择平移](../frame/grid.md#从固定插入到看过一侧再选平移)同时选 $x$，只多一个固定倍数。因而先取 $L$ 后取 $A$，可将[整胞低偏差证明](../frame/grid.md#在原图中选一处低响应)的系数压到任意小。主动块为一维的停止和去项使用[一轴版本](../larger/wall.md#把二维块留给测试)，故在所述例外代价下，全部允许的 $x$、时刻都有 $\langle F_L\rangle_q\ge1/2$。这个论证已在带内算子中保留了减一项，不必将截断窗再按自身的均值规范。

对同层 $|u-x|,|v-x|\le L$，
$$
           \langle z_u z_v\bar z_f^2\rangle_q
                   =8\langle X_u Y_v X_f Y_f\rangle_q
                   \le C_L\langle z_x^2\bar z_f^2\rangle_q .
$$
等号由实配对表，$X,Y$ 均未乘 $\sqrt2$。两个 $f$ 腿的允许连接给两份等重项，每对内积为二。上界将前两枚实标签沿同层格步移到 $x$，每步只用[移动实标签](../twoplane/current.md#移动单个实标签)。该层未扣时间，所用边强不变，其余相邻边有固定上界。截断窗的系数总和至多一，故
$$
       \langle z_x^2\bar z_f^2\rangle_q\gtrsim_L a_s c_s\asymp b_s .
$$
$f$ 受 $C\mathbf1_D/(s^3\sqrt{a_s})$ 支配，由非负性得到 (1) 第一行。

最后由[整胞普通上界 (4)](hinge.md#弱端加权的一访)及[一访矩阵](../traceaxis/active.md#一访的矩阵)，
$$
        4 V_q(x,\mathbf1_D)\int T_x\,d\mu^q_{P,\mathbf1_D}
                \ge V_q(P,x)\langle z_x^2\bar z_{\mathbf1_D}^2\rangle_q .
$$
这给第二行。第三行已由[三分量的高矩](../frame/stay.md#结论)得到。以 $p\vee2$ 一起处理，前两阶分别截去小时间及大时间即得末行。各批例外比例取原预算的固定分数，所有结论在同一有效尺度上成立。
