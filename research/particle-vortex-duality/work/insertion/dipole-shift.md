# 小磁源长波下的点荷偶极项

**研究推导，待复核。** 采用[齐次 Higgs 的稳定段和单位磁通](weak-field.md)，固定紧物理盒内的一张中性整数表 $q=\sum_i d_i\delta_{y_i}$，总变差有固定上界。$E_q$ 指[实际点荷概率](../current/unique.md#结论)，已经用同一表的无源值归一。总和
$P_q=\sum_i d_i y_i$ 用物理坐标，因中性而不依赖原点。各点可依赖格距，允许合并。$F$ 为实光滑紧支向量窗，$F_L=F(\cdot/L)$。

## 结论

存在 $H_1>0$，对每个 $|s|d_\infty(F)<H_1$，
$$
 \boxed{\quad
  \log E_q e^{sJ(F_L)}
          =\tfrac12s^2\chi L\int|\operatorname{curl}F|^2
                  -s F(0)\cdot P_q+O_{s,F,q}(L^{-1}).
       \quad}                                                       \tag{1}
$$
对固定质量及参数下的所有上述表一致，且在剂量开区间的紧子集上一致。$H_1$ 可取[真空内区](weak-field.md#结论)的一份固定小比例。离散层上可先把第一项换成 $\frac12s^2\operatorname{Var}_0 J_N(F_L)$，$P_q$ 用实际格点位置，余项同阶并对充分细层一致；此处格点测试用线平均。特别两份实矩母函数之比有非零极限 $\exp(-sF(0)\cdot P_q)$，任意固定的局部荷数不改变长度阶代价。这里没有把 $L^{-1}$ 阶的带荷位置修正也当成真空四阶系数。

## 一侧源与荷的分离

固定任一坐标轴作时间。全部外荷在一张过格点的平面的一侧并离它有固定物理余地，整张表中性。记 $v_q$ 为它在无偏反射空间中的向量，除以 $z_q$。在每个格距上可取侧内有限串，故 $v_q$ 属于中性真空空间，$\langle\Omega,v_q\rangle=1$。其范数一致有界，
$$
                 \|v_q\|^2=z(q-\theta_* q)/z(q)^2\le C .
$$
由[紧盒两面比较](../guard/plate.md#负质量与逐站夹逼)即可。镜像和原表有固定间距，Coulomb 交叉项及[行列式的分组余量](../lattice/fusion.md#分组的合并律)均有界，表内自能及合并奇性全部消去。此处只需从固定紧盒之外选平面，六个方向各可选一张。

设实磁通读数 $A$ 在另一侧距平面至少 $r$，$\Theta$ 是轴向量反射。由[中性转移谱隙](../diagonal/local.md#结论)，对任意 $\ell\le r$ 取一段空传播，
$$
 \left|\frac{E_q e^A}{E_0 e^A}-1\right|
    \le C e^{-m\ell}
         \frac{(E_0 e^{A+\Theta_\ell A})^{1/2}}{E_0 e^A}.
                                                                    \tag{2}
$$
$\Theta_\ell$ 的平面向测试移了 $\ell$，格点舍入只付常数，$m>0$ 按物理时间计。该式是对 $v_q-\Omega$ 和移近后的指数向量用反射 Cauchy。有限格的实指数可由截断及全指数矩使用。

## 六个方向

以 $G=sF+\nabla\phi$ 取代 $sF$，先按 $d_\infty$ 取 $\phi$，再减去 $G(0)\cdot x$ 乘一枚固定光滑截断的梯度，使新 $G(0)=0$，上确界至多放大固定倍数。取球面的六块光滑单位分解，各支在
$\{\sigma x_i>c|x|\}$，$i=0,1,2$，$\sigma=\pm1$，其中 $c>0$ 固定。用 $R=C_*\log L$，取光滑径向截断 $\zeta_R$ 在半径 $R$ 外为零，半径 $R/2$ 内为一。拆
$$
          G(\cdot/L)=B+\sum_{\nu=1}^6 A_\nu,
      \qquad B=\zeta_R G(\cdot/L).
$$
$A_\nu$ 为剩余部分乘对应角截断。本节在期望中把窗与它的真实磁通读数用同一字母。各 $A_\nu$ 的幅度有共同界，支撑半径 $O_G(L)$，距对应平面至少 $c'R$。有
$$
      |\nabla A_\nu|\le C_G/L,\qquad
      |\nabla^2 A_\nu(x)|\le C_G/[L(1+|x|)] .
                                                                    \tag{3}
$$
此处使用 $|G(x/L)|\le C_G|x|/L$。对每个 $\nu$ 选 $\ell$ 为 $c'R/3$ 取整，$A_\nu+\Theta_\ell A_\nu$ 支撑互离，反射部分满足平移镜像的 (3)。

若 $H_1$ 足够小，$A=\pm 7 A_\nu$ 及其反射和满足[固定剂量估计 (2)](weak-field.md#结论)中
$$
       0\le \log E_0 e^A-\tfrac12\operatorname{Var}_0 A
                    \le C_G/L,\qquad
             \operatorname{Var}_0 A\le C_G L.                      \tag{4}
$$
说明对变窗的适用性。末层表仍有 $\omega\le C_G/L,v\le C_G L^3$。在[法向阶梯的原函数](weak-field.md#由粗面逼近细面模去一个梯度)中，以相应实际导数代替原来的缩放导数。余项逐点至多为固定邻域内二阶导数上确界的常数倍，平方积分或同一格和由 (3) 仍为 $O_G(1/L)$。其余只用末层多项式界和次高斯尾。由剩余空距和同一中性隙，
$$
        |\operatorname{Cov}_0(A,\Theta_\ell A)|
               \le C_G e^{-m c'R/2}L .
$$
事实上可把 $A$ 向平面移动至留一固定空距，再用反射向量范数不超过普通 $L^2$ 范数。故 (2) 右侧的比值由 (4) 一致有界。预取 $C_*$ 足够大后得到
$$
          \log E_q e^{\pm 7 A_\nu}
                =\tfrac{49}2\operatorname{Var}_0 A_\nu
                                           +O_G(1/L).
                                                                    \tag{5}
$$

## 凸性合并和中心小盒

记 $D_q(U)=\log E_q e^U-E_q U-\tfrac12\operatorname{Var}_0 U$。由[实倾斜 Hessian](../current/gram.md#同一正型的三个读法)，它非负且凸，即使带荷分布不对称也如此。对 (5) 两个符号分别应用，得
$$
               |E_q A_\nu|+ D_q(7A_\nu)\le C_G/L .
$$
对中心项 $B$ 在固定半径球及其外的二进环壳分开。在固定球内由[紧支实源界](../guard/source.md#结论)有任意 $p\ge1$ 的 $p$ 阶范数至多 $C_G\sqrt p/L$。半径 $r$ 的外环壳再按六个方向拆，每份都与荷盒隔开 $c''r$，固定球取足够大即可。幅度至多 $C_G r/L$，真空二阶范数至多 $C_G r^{5/2}/L$，故由中性隙、反射 Cauchy 及 $v_q$ 的范数，带荷均值至多 $C_G e^{-c'''r}r^{5/2}/L$。估计绝对矩时不用隙，反射向量范数以真空 $2p$ 阶矩控制，得带荷 $p$ 阶范数至多 $C_G\sqrt p\,r^{5/2}/L$。求和，
$$
       |E_q B|\le C_G/L,\qquad
       \|B\|_{L^p(E_q)}\le C_G\sqrt p\,R^{5/2}/L .
$$
中心化后展开指数即给 $D_q(7B)\le C_G R^5/L^2$。由七项凸性与线性均值的相加得到
$$
       \log E_q e^{J_N(G(\cdot/L))}
                =\tfrac12\operatorname{Var}_0 J_N(G(\cdot/L))
                          +O_G(L^{-1}).
$$

最后将两次梯度合并，记 $G=sF+\nabla\psi$。由[真实 Ward 公式](../current/puncture.md#结论)，
$$
 J_N(G(\cdot/L))=sJ_N(F_L)-L\sum_i d_i\psi(y_i/L)
                 =sJ_N(F_L)+sF(0)\cdot P_q+O(L^{-1})
$$
若 $\nabla\psi(0)=-sF(0)$。因此恢复 $sJ_N(F_L)$ 时常数为 $-sF(0)\cdot P_q$。真空方差不受梯度改变。逐个 $L$ 去格距，用[真空二阶展开](weak-field.md#连续系数)即得结论。
