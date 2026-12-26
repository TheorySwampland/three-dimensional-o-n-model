# 同组双接触消失分支的内尺度两条二次型

**研究推导，待复核。** 在[三次幂二分](dichotomy.md)的三维自由 XY 极限上，取其第二个分支。以下另假设所有选择的同组剩余标量 $r_\alpha$ 均为零。等价地，所有 $d_\alpha$ 均为零，由[双中心标量界 (2)](pivot.md#接触与三种标量)可见。此处 $d_\alpha$ 读同组双接触，不是原四阶亏损。下文没有排除这一分支，也没有把它作为格点已知输入。

## 结论

取任何 $h\downarrow0$ 的列，使
$$
    G_h(x)=G(hx)/a_h\lesssim |x|^{-\rho'},\qquad
                   0<|x|\le1,\qquad 31/20<\rho'<2 .
$$
这样的列存在；例如在 $0<l\le h_0$ 上最大化 $l^{\rho'}a_l$，再送 $h_0\to0$。取子列使 $G_h\to J$ 在分离紧区上一致收敛，且
$$
   a_h^{-3}\mathcal A(f_h,g_h;l_h,m_h)\longrightarrow C(f,g;l,m)
$$
局部弱收敛。前一紧性由径向正质量混合，后一紧性由[小相反势的三次幂](sign.md#结论)及逐项正性。两点的行一范数也收敛。记
$$
                M(g,k)=\tfrac12(gJk+kJg).
$$
存在单一常数 $c>0$，对任意非负连续紧支 $g,k$ 及实连续紧支 $f$，同时有
$$
 \boxed{\begin{aligned}
           C(f,g;f,k)&\ge c\int M(g,k)(Jf)^2,\\
           C(g,k;f,f)&\le 2c\int f(Jf)(Jg)(Jk).
 \end{aligned}}                                                     \tag{1}
$$
这里第一式是对交叉的两位置作二次型，第二式对同组的两位置作二次型。$f$ 不需非负。

## 所有外层标量和单腿接触相同

由[混合两列 (1)](dichotomy.md#混合两列)，任意 $\alpha,\beta$ 有 $c_\alpha\le c_\beta$，故全为同一个 $c>0$。由该文证明中的双中心压缩取 $u=v$，现有
$$
            [b_\beta(F)+T_\alpha(F)]^2\le c V_\beta(F,F)             \tag{2}
$$
对任意实窗。取 $P$ 是 $\beta$ 所用的许多归一同心窗的平均，以 $P+tF$ 代入。按[各半径的迭代次序](oneleg.md#两个近点继续合并)再送个数到无穷，有
$$
 V_\beta(P,P)\to c,\quad V_\beta(P,F)\to T_\beta(F),\quad
 b_\beta(P)\to0,\quad T_\alpha(P)\to c .
$$
因此 (2) 两边关于 $t$ 的一次项相同，$T_\beta=b_\beta+T_\alpha$。取 $\alpha=\beta$ 得 $b_\beta=0$，所有 $T_\beta$ 同为 $T$。

固定一份内层的 $V$，记 $B$ 为同组接触。对任意固定宽窗，
$$
 \begin{aligned}
     a_h^{-1} B(f_h,F)&\to0,& a_h^{-2} B(f_h,g_h)&\to0,\\
     a_h^{-1} V(f_h,F)&-(Jf)(0) T(F)\to0,&
     a_h^{-2} V(f_h,g_h)&\to c(Jf)(0)(Jg)(0).
 \end{aligned}                                                       \tag{3}
$$
第三式由[单腿接触](oneleg.md#单腿与两处接触)，第四式由[同倍率秩一](rank.md#跨组接触再按同一倍率缩小必为秩一)。第一式因所有选择都给 $b=0$，可将固定窗的绝对值支配在一枚自相关核的倍数下。第二式用 $B$ 仍有小相反势，故对非负大窗 $F$ 及 $p_h$ 为 $f_h,g_h$ 的共同上包络，
$B(p_h,p_h)\lesssim a_h B(p_h,F)$，同[小窗的一根腿](opposite.md#小窗的一根腿)。以上收敛对固定紧盒上一致紧的连续窗族一致，因各归一化的正测度局部有界。还用到 $a_h^{-1} T(f_h)\to c(Jf)(0)$，$D_B(f_h)+D_V(f_h)=o(a_h)$。

## 交叉二次型

在[双中心式 (3)](pivot.md#两个中心)取根位置 $x,y$ 以 $g_h(x)k_h(y)$ 平均，取实窗 $f_h/a_h$。令 $u=(Jf)(x/h)$，$v=(Jf)(y/h)$。容许取这两个连续系数，因为该式对每对有理常数同时是测度非负，再以分片近似即可。整体除以 $a_h$。由 (3)，例如含 $uV_x$ 的项在极限为
$$
                  -c\iint g(x)k(y) (Jf)(x)^2 J(y-x)\,dx\,dy .
$$
含 $u^2 T_x/2$ 的项正好抵消其一半。所有涉及 $B,b,D_B,D_V$ 项均趋零。$v$ 项同理，得到 (1) 第一式。

## 三位置同时缩小

下文用外窗 $P$，取许多同心窗的平均，仍归一到 $(GP)(0)=1$。对每个给定的有限个连续紧支窗，允许再取 $h$ 子列，在 $h$ 先趋零、随后 $P$ 的各半径依次趋零、最后平均个数趋于无穷的次序下，
$$
 \begin{aligned}
   a_h^{-1}\mathcal A(P,g_h;P,k_h)&\longrightarrow c J(g,k),\\
   a_h^{-1}\mathcal A(g_h,k_h;P,P)&\longrightarrow0,\qquad
   T(P)\longrightarrow c .
 \end{aligned}                                                       \tag{4}
$$
确实先对 $g=k$ 为光滑非负概率窗使用相应接触 $V_\beta,B$，再用极化和正包络。每个 $V_\beta(P,P)$ 都有同一个迭代极限 $c$，因为其单腿接触 $T$ 相同；对 $B$ 则是零。对角的同层项一致有界且占比趋零。一般连续窗也可先取其自身的跨组接触，证明与光滑情形相同，或用可数稠密试验和正包络作对角选择。这里所需的统一包络只须在固定的一个大窗上同样应用 (4)。

再用双中心式，仍按 $g_h(x)k_h(y)$ 平均，但取 $u=v=1$ 及测试 $P+t f_h/a_h$，$t$ 为任意实数。除以 $a_h$ 后是非负二次式。常数项按 (3)、(4) 趋于
$$
               [c-2c+c]J(g,k)=0 .
$$
二次项有界，故线性项趋零。严格地，可在每个半径个数下先取各所需上极限，使用线性系数的平方至多四倍常数项与二次项的乘积，再送个数趋向无穷。由 (3)，得到
$$
 \begin{aligned}
   a_h^{-2}\big[\mathcal A(f_h,g_h;k_h,P)
                   +\mathcal A(f_h,k_h;g_h,P)\big]
      \longrightarrow
          c\int (Jf)[g(Jk)+k(Jg)] .
 \end{aligned}
$$
交换 $f,g,k$ 解开三个和，得
$$
             a_h^{-2}\mathcal A(g_h,k_h;f_h,P)
                        \longrightarrow c\int f(Jg)(Jk).           \tag{5}
$$
先用三枚非负窗，任意实窗再线性展开。用一组共同正包络重复上述计算，容许其中的固定窗换为在 $h$ 的极限下一致收敛的同支撑窗。

## 同组二次型

对 $|s|$ 固定且足够小，在第二组使用[小相反势](signed.md) $s f_h/a_h$。其夹心算子半径由 $\sup G|f_h|/a_h\lesssim_f1$ 控制。两枚外窗都取 $P$，第一组取 $g_h,k_h$。在 $h$ 坐标下，把变换后两窗写为
$$
      P+a_h^{-1}(u_{+,h})_h,\qquad P-a_h^{-1}(u_{-,h})_h ,
$$
其中 $(u_{\pm,h})_h$ 表物理尺度的缩窗。直接由逆方程，
$$
 u_{\pm,h}=(1\mp s f J_h)^{-1}
                 [s f(\cdot)(GP)(h\cdot)]\to
             u_\pm=(1\mp s f J)^{-1}s f ,
              \qquad J_h=G_h
$$
在紧支撑上一致收敛。先取 $h$ 极限时 $P$ 固定，故右端不再含 $P$。对正性不等式除以 $a_h$，按 (4)、(5) 的次序取极限，得到
$$
          C(g,k;u_+,u_-)\le c\int (u_+-u_-)(Jg)(Jk).
$$
对每个固定 $s$ 可以取所需的进一步子列，左边的内尺度极限 $C$ 及右边的 $c,J$ 均保持不变。最后除以 $s^2$，令 $s\to0$，即得 (1) 第二式。
