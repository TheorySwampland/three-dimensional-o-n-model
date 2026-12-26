# 三腿核的转置乘积与三臂的小值集合

**研究推导，待复核。** 在[平移单腿判别式](shift.md)中，逐点优化平移量只需三腿核与其转置的乘积。下面在极点尺度给出这个乘积的一致总量界，并将三臂系数过小的点对归约到同一行集合估计。只用任意有限分量的磁源稳定性。

## 平移量可随点对选取

保留前文 $V,D,B,C,K,l,W$ 的记号。对任何固定的实正交背景，[平移单腿 (1)](shift.md#只平移两处各一根腿)给
$$
 \begin{aligned}
    \sqrt{K_{ij}D_{ij}}
       &\le \sqrt{2l_{ij}V_{ij}}+2\sqrt{B_{i|j} B_{j|i}},\\
    K_{ij}\sqrt{C_{i|j} C_{j|i}}
       &\le 4 l_{ij}\sqrt{B_{i|j}B_{j|i}} .
 \end{aligned}                                                       \tag{1}
$$
第一行先保留分母的 $4c_ic_jD_{ij}$，令 $c_i B_{i|j}=c_j B_{j|i}$，再取 $c_ic_j=l_{ij}/(2V_{ij})$。第二行只平移 $i$ 的一根腿，令 $2c_iB_{i|j}=l_{ij}$，即得 $K_{ij}C_{i|j}\le4l_{ij} B_{i|j}$。交换 $i,j$ 取几何平均。各零值用极限处理。

## 两个方向导数

从零场有限图出发，用[两种荷源](../continuation/decay/one.md#两种荷源独立变化)
$$
 Z(p,q)=\left\langle e^{z_p+\bar z_q}\right\rangle_0,\qquad
      \gamma_j(p,q)=\partial_{q_j}^2 Z(p,q)/Z(p,q).
$$
旧场旋转到第一轴。设 $u>0$，$\lambda=u/\sqrt2$，在 $p=q=\lambda f$ 计算，下标 $p_g,q_g$ 表源方向 $g$ 的偏导。用 $a_i(u)=\sum_k f_k V_{ik}(u)$，$a_i=a_i(0)$。有
$$
 \begin{aligned}
       \gamma_j(p,q)&=\lambda^2 b_j(u),\\
       -\partial_{q_i}\log\gamma_j(p,q)
                    &=\lambda\left(a_i(u)-\frac{C_{i|j}(u)}{b_j(u)}\right),\\
       B_{i|j}(u)&=\frac{\lambda b_j(u)}{2}
                         (\partial_{p_i}-\partial_{q_i})\log\gamma_j(p,q).
 \end{aligned}                                                       \tag{2}
$$
这是按[原场接法](shift.md#用原场的磁根控制系数)将一枚、两枚、三枚标签分别接到旧场。三枚同号时只有 $\lambda^3 C_{i|j}(u)$，一正两负时另有 $2\lambda B_{i|j}(u)$。所有式子可先取严格正窗及正半径连通图。

令
$$
 S_f(g,g)=G(f,g)^2-\tfrac12\langle z_g^2\bar z_f^2\rangle_0,\qquad
         G(g,k)=\langle z_g\bar z_k\rangle_0 .
$$
在 $G(f,f)=1,\ \tau^2=S_f(f,f),\ u^2\tau\le L$ 时，对任意非负 $g$ 有
$$
 \boxed{\begin{aligned}
  0\le-\partial_{q_g}\log\gamma_j
                    &\le 2\lambda\sqrt{S_f(g,g)},\\
  0\le\partial_{p_g}\log\gamma_j
                    &\le C_L\left(
             \frac{B_{g|j}(0)}{\lambda b_j(0)}
                              +\lambda\sqrt{S_f(g,g)}\right).
 \end{aligned}}                                                      \tag{3}
$$
这里 $B_{g|j}=\sum_i g_i B_{i|j}$。

先在[平面荷的稳定多项式逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)上作根比较。沿 $q+r g$ 变化，分母写成正常数乘 $\prod(1+r\lambda_k)$，参数非负降序，固定 $p$。给分子加两枚 $q_j$ 微分，参数变为 $\mu_k$。两次同号微分给
$\lambda_{k+2}\le\mu_k\le\lambda_k$。沿相反的 $p+r g$ 变化，两枚 $q_j$ 微分给 $\mu_{k+2}\le\lambda_k\le\mu_k$。两种都在尾端补零。为说明方向，每加一枚腿，后式除以前式是新增变量的对数导数。沿同组时把 $r$ 上半平面送入下闭半平面，沿异组时送入上闭半平面，后者用[反演另一组变量](../continuation/decay/one.md#两种荷源独立变化)。因此去掉公共根后，相邻根交错，在靠近原点的一端，同组时先遇到极点，异组时先遇到零点。这也可由每一负实极点的留数及比值在零处严格正直接得到。

两种情况下，分母最大根参数的上极限都满足
$$
     \lambda_1\le \sqrt{-\partial_{q_g}^2\log Z}
                  \le\lambda\sqrt{S_f(g,g)}=:H .
$$
第一步用平方和，第二步用[同号三阶导的符号](../continuation/decay/one.md#两种荷源独立变化)，把 $q$ 降到零，另一组同理。于是同组对数导数的绝对值至多 $2H$。异组时对 $r>0$ 逐项相乘，得
$$
     \frac{\gamma_j(p+r g,q)}{\gamma_j(p,q)}
        \ge 1+\frac{r}{1+rH}\partial_{p_g}\log\gamma_j(p,q),
                                                                    \tag{4}
$$
因为各因子是 $1+r(\mu_k-\lambda_k)/(1+r\lambda_k)$。上述不等式已传至逼近极限。

由同组符号，(4) 分子至多 $\gamma_j(p+rg,0)$。这恰是[一访的二次型](../traceaxis/active.md#只需二荷探针的相对方向)，对 $p$ 作切向比较得
$$
 \gamma_j(p+r g,0)\le
           \lambda^2 b_j(0)(1+rM)^2,\qquad
       M=\frac{B_{g|j}(0)}{\lambda b_j(0)} .
$$
这里用了该型至多一个正方向。分母由[同号交错 (2)](shift.md#用原场的磁根控制系数)至少为 $\lambda^2 b_j(0)/(1+L)^2$。取 $r=(H+M)^{-1}$ 即得 (3) 余下的部分，零分母时取极限。

## 原图亏损空间中的列向量

记 $\pi_i=f_i a_i$，只保留 $\pi_i>0$ 的点，写
$$
       S_{ik}=\frac{S_f(\mathbf1_i,\mathbf1_k)}{a_i a_k}
                        =(v_i,v_k),\qquad
       0\le S_{ik}\le1,\qquad
        \sum_{ik}\pi_i\pi_k S_{ik}=\tau^2 .
$$
这里 $\mathbf1_i$ 是第 $i$ 个格点的指标，Gram 表示及符号由[两对的正性](../summable/average.md#两对变量的正性)及荷展开得到。任选 $\beta>0$ 使 $\max_i b_i(0)\le C\beta$，置
$$
     U_{ij}(u)=\frac{B_{i|j}(u)}{a_i\beta},\quad
         A^2=\sup_i\sum_j\pi_j U_{ji}(0)^2 .
$$
则
$$
             \boxed{\quad
             \sum_{ij}\pi_i\pi_j U_{ij}(u)U_{ji}(u)
                                \le C_L(1+A^2).\quad}             \tag{5}
$$
此常数还依赖所取的 $C$。

由 (2)、(3) 及 $b_j(u)\le b_j(0)$，可对每个 $j$ 取范数至多常数的向量 $w_j$，使逐点
$$
            0\le U_{ij}(u)
                   \le C_L U_{ij}(0)+\lambda^2(v_i,w_j).            \tag{6}
$$
确实对任意非负 $h$，将两边乘 $h_i$ 求和后以 $g_i=h_i/a_i$ 用 (3)，右端最后一项可取 $C_L\lambda^2\|\sum_i h_i v_i\|$。因此向量 $(U_{ij}(u)-C_L U_{ij}(0))_i$ 属于 $\lambda^2((v_i,w))_i$ 在 $\|w\|\le C_L$ 的像减去非负正交象限，因分离这一闭凸集的法向量必须非负。

用 (6) 的两个非负右端相乘。两份旧项由 Cauchy 控制于 $C_L A^2$。一份交叉项去掉常数和 $\lambda^2$ 后，模至多为
$$
       C_L\left(\sum_j\pi_j
              \left\|\sum_i\pi_i U_{ji}(0)v_i\right\|^2\right)^{1/2}
                      \le C_L A\tau .
$$
最后一步对 $j$ 用 Cauchy，再用 $S_{ik}$ 逐项非负。两个新项的乘积求和则用
$$
   \sum_{ij}\pi_i\pi_j(v_i,w_j)(v_j,w_i)
        =\operatorname{tr}\left[\left(\sum_i\pi_i v_i w_i^\top\right)^2\right]
        \le \sum_{ij}\pi_i\pi_j S_{ij}(w_i,w_j)\le C_L\tau^2 .
$$
中间不等式由矩阵的 Hilbert–Schmidt 范数。乘回 $\lambda^4$ 仍有界，证得 (5)。这里保留转置配对很重要，(6) 的误差未按每一列分别平方。

## 主窗上的应用

回到[强场主窗](../onset/exception.md#结论)的三维周期磁化率端点、W 和可积纪录，$N\ge4$，$g=g_R,b=b_R$。有 $a_i\asymp\sqrt g,\ \pi_i\asymp R^{-3}$。取 $\beta=b$，$r=(1\vee |i-j|_\infty)\wedge R$。由[二荷带一枚近腿和一枚磁窗](../onset/exception.md#小盒内选一个分母)，
$$
               B_{i|j}(0)\lesssim \sqrt g\, b(R/r)^\rho .
$$
另一个看法是选远端 $k$ 使 $V_{kj}(0)\gtrsim g$，对普通腿 $i,l$，用[转向链](../../large-charge/tensorhardy.md#一个双荷与两个普通端)在 $j$ 以 $k$ 为中间点，再用[近远端三点 (3)](../twoplane/regular.md#结论)。于是 $H_{il}(j)=\langle z_j^2\bar z_i\bar z_l\rangle_0$ 至多是
$$
 C b\left[V_{ij}(0)(R/s)^\rho+V_{lj}(0)(R/r)^\rho\right],
           \qquad s=(1\vee|l-j|_\infty)\wedge R .
$$
对固定倍的大盒求和，利用 $g_r\lesssim g(R/r)^\rho$ 及 $2\rho<3$，得所称估计及 $b_i(0)\lesssim b$。因此 $A$ 一致有界，(5) 给出
$$
        \boxed{\quad \sum_{ij}\pi_i\pi_j B_{i|j}(u)B_{j|i}(u)
                                        \lesssim_L g b^2 .\quad}     \tag{7}
$$

还可将三臂系数小的点对摘去。对任意固定内支小盒 $I$，有 $b_j(0)\gtrsim_I b$ 于 $j\in RI$。在 $j$ 附近取能被主窗覆盖的固定小倍率厚壳，用[两枚普通端的厚壳下界 (2)](../twoplane/regular.md#结论)。此小倍率处仍是可积纪录，只多付固定常数。按[同号交错](shift.md#用原场的磁根控制系数)，$b_j(u)\gtrsim_{L,I}b,\ a_i(u)\gtrsim_L a_i$。取充分小的 $c=c(L,I)>0$，记
$$
              E=\{(i,j)\in(RI)^2:C_{i|j}(u)<c\sqrt g\, b\}.
$$
则
$$
          \boxed{\quad
             \lim_R\sup_{u^2\tau\le L}
                    \sum_{(i,j)\in E}\pi_i\pi_j K_{ij}(u)/b^2
                                                            =0 .
                      \quad}                                       \tag{8}
$$
确实，固定 $j$，对列内任意集合 $T$，由 (2)、(3) 中的第一行得
$$
    c'\pi(T)\le
     \sum_{i\in T} f_i(a_i(u)-C_{i|j}(u)/b_j(u))
                    \le 2\left(\sum_{i,k\in T}\pi_i\pi_k S_{ik}\right)^{1/2}.
$$
零场情况以连续性取限。限制 $T$ 在距离档 $r$ 内，按[异常行的体积](../onset/exception.md#异常行的体积)，得
$\pi(T)\lesssim\tau X_{Cr}/(R^3g)$。不限制距离时，以[横向核上界](../harmonic/strong.md#大矩阵元的行集合)中的零场 $L^q(\pi^{\otimes2})$ 控制的逐行版本，任取 $2<q<3/\rho$，有
$$
       \pi(T)^2\lesssim\tau
               \sum_{i,k\in T}\pi_i\pi_k V_{ik}(0)/(a_i a_k)
                   \lesssim_q\tau\,\pi(T)^{2-1/q} .
$$
末步只用了 $V_{ik}(0)/g\lesssim[R/(1+|i-k|_\infty)]^\rho$。故 $\pi^{\otimes2}(E)\lesssim\tau^q=o(\tau^2)$。这两项正是[异常行求和](../onset/exception.md#异常行的体积)在最后一步用的集合输入，直接代入该页 (2)、(3) 即得 (8)，无需在各点对求单独的带场极限。

由 (1) 第一行和[两臂异常集的排除](../onset/exception.md#结论)，若 $\sum\pi_i\pi_j l_{ij}(u)V_{ij}(u)\lesssim g b^2$，则 (7) 已足以得到横向二荷积分有界。若 $l_{ij}(u)^2/b^4$ 一致可积，还可由 (1) 第二行、(7)、(8) 及 Cauchy 得 $K_{ij}(u)/b^2$ 在每个内支小盒上一致可积。本页没有得到 $l_{ij}(u)$ 的平方尾。
