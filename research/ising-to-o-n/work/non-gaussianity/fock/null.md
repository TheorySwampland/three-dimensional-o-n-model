# 任意首根下在一个磁槽上取值

**研究推导，待复核。** 取[当前图的全色有号报告](entire.md)的三维零场最近邻球面、任意固定有限整数 $N\ge3$、偶周期磁化率端点 $\beta_*$ 原温度周期热力学极限、W 和 $3/2<\rho<2$ 宽二荷纪录。仍在真首达处读当前表 $q$，镜像窗 $h=\theta w$，固定内盒 $D\Subset H$ 含 $h$ 的支撑。本页不假设首根消失。

## 结论

沿用[首达当前图上的张量](lock.md#结论)的 $U,A,a,l,b$，$b^\top l=1$。取全部实轴。对任意固定 $k\ge3$，有
$$
     \boxed{\qquad
       \sup_{\|d\|\le1}
        \left\|
          \left\langle{:}U^{\otimes k}{:}_A\right\rangle_q
                            (d,\cdot,\ldots,\cdot)
        \right\|_{\rm HS}\longrightarrow0
                              \quad\text{依概率}.
               \qquad}                                              \tag{1}
$$
$d$ 是格点与颜色上的任意实列，可在看见报告后选择。其余 $k-1$ 个槽都保留平方和。二阶要先减去 $a\,ll^\top$ 乘颜色单位阵，已有[整张二点式 (1)](spike.md#结论)。在 $a$ 不小时，(1) 和[留两根空轴](lock.md)没有覆盖的向量仍可能具有不小的全张量二阶范数。

## 活动端的零方向

如[确定性报告列](lock.md#归一外腿的一行)所述取候选违例列，先使全部所需的常数有界。使用[全色有号报告](entire.md#全色有号报告)的 $\Gamma,B,H,Z,m,C,z,Y,W_Y,E(w),P_z$ 和 $P_k^0,P_k$。以下的概率只取辅助高斯 $z$。原先的 $P_2^0\to0$ 由[整张二点差](spike.md#结论)换成
$$
        \big\|P_2^0+a M_0^\top J M_0\big\|_{\rm HS}\to0,\qquad
     M_0(v)_c=l^\top v^c,\qquad J=\operatorname{diag}(1,-1,\ldots,-1).
                                                                    \tag{2}
$$
第一根轴为虚纵轴 $e$。记 $M=M_0 H$。若 $v$ 逐点在[正锥](entire.md#切到两条锥方向)内，则 $M(v)$ 在颜色正锥内。事实上 $H$ 的时间块为 $(I-s A_{ee})^{-1}$，空间块为 $(I+s A_{ee})^{-1}$，前者逐元支配后者的绝对值。$l$ 逐元非负。

对任意固定颜色锥向量 $\zeta$，令 $F^c=X_y^c/V(y,h)$，其中 $y$ 仍是真首达位置。改用
$$
       D_z^\zeta(w)=
          \left\langle
          \left(\mathrm i\zeta_e F^e-\sum_{c\perp e}\zeta_c F^c\right)
                                      W_Y E(w)\right\rangle_q .
$$
于是 $P_z-\lambda D_z^\zeta$ 在去掉共同的无零因子后仍沿正锥具有实稳定性。因为在活动点取的是同一锥上的一次截取，见[两条锥方向 (6)](entire.md#切到两条锥方向)。$F^c$ 的全部初始张量均有[外腿消去 (2)–(3)](lock.md#归一外腿的一行)，只须交换活动轴，桥和当前表不变。因此有[全色有号报告 (4)–(5)](entire.md#全色有号报告)中的同一 Hermite 估计，$D_z^\zeta$ 在每个固定复球中、含任意固定次导数，依概率一致逼近
$$
       \xi_\zeta+L_\zeta(w),\qquad
       \xi_\zeta=\zeta^\top J M_0 B^\top z,\qquad
                     L_\zeta(w)=\zeta^\top J M(w).
$$

## 固定两个槽的二次项

对任一固定数量的欧氏范数有界的方向，允许按 $z$ 选取，$P_z$ 在这些方向的共同聚点都是至多二次的多项式。这里沿用[两条锥方向的商](entire.md#切到两条锥方向)，仅在此步用 $\zeta=e$。具体地，将每个方向拆成两条锥方向的差，将 $b_0=b\otimes e$ 也放进表。只需看所有方向系数严格为正的开集。因 $L_e(b_0)\ge1$，沿该集每个方向的商分母均有严格正斜率，故极限中总次数至多二。这一步只用 (2) 的有界性。可如所引证明在任意正概率的违例列上保持整函数的局部上界。

特别对任意有界确定性列 $d,d'$，由第三方向可选，有
$$
                          \|P_3(d,d',\cdot)\|\to0
                                     \quad\text{于 }L^2(z).
$$
先按概率使用三次项为零，再由[四阶矩界 (5)](entire.md#全色有号报告)取二阶范数。由 Hermite 微分，$P_2(d,d')$ 的高斯梯度是 $B H^{-1}P_3(d,d',\cdot)$。故用高斯 Poincaré、(2) 和 $E_z P_2=H^{\otimes2} P_2^0$ 得
$$
               P_2(d,d')+a\, M(d)^\top J M(d')
                                 \longrightarrow0
                                     \quad\text{于 }L^2(z).         \tag{3}
$$

## 令二次型取等

固定一根 $\zeta=e\pm e_j$，$j$ 为横向颜色。对任何实列 $u$，在 $ru$ 处沿 $b_0$ 取 Rayleigh 式，
$$
       P_z(ru)\,\partial_{b_0}D_z^\zeta(ru)
                   -D_z^\zeta(ru)\,\partial_{b_0}P_z(ru)\ge0 .
$$
这是实稳定式的对数导数判别，亦可令 $P_z/D_z^\zeta$ 沿 $b_0$ 进入上半平面后在实基点取一次虚部。零分母由连续性处理，如沿该线恒零则相应的式子也为零。

由于 $u$ 可以自选，在前节的任何联合极限中，其所限制到的二次型
$$
                  \mathcal Q(u,u)=
                 L_\zeta(b_0)P_2(u,u)
                              -2 L_\zeta(u)P_2(b_0,u)             \tag{4}
$$
必为非负型。事实上取上式关于 $r$ 的最高二次系数并乘二即可，此处只在极限取系数。

取一枚有界确定性 $d$ 使 $M(d)=\zeta$ 或 $M(d)=0$。这两种情形都有 $L_\zeta(d)=0$，并且由 (3)，$P_2(d,d)\to0$。故在 (4) 中 $\mathcal Q(d,d)$ 取零。对任意可选的有界列 $u$，极限中交叉项也为零。于是
$$
              \big\|L_\zeta(b_0)P_2 d-P_2(b_0,d)L_\zeta^\top\big\|
                             \longrightarrow0
                                      \quad\text{于 }L^2(z).       \tag{5}
$$
若范数在概率下不趋零，取 $u$ 为该向量的单位方向，连同 $b_0,d$ 一起取极限便矛盾。再由四阶矩界传递。因为 $L_\zeta(b_0)\ge1$，用 (3) 对 $b_0,d$ 得到
$$
                  \|(P_2+a M^\top J M)d\|\to0
                                   \quad\text{于 }L^2(z).
$$
这已适用于任意有界确定性列 $d$。确实 $H^{-1}(b\otimes\zeta)$ 有像 $\zeta$ 且一致有界，有限个 $e\pm e_j$ 张成颜色空间。先减去相应列的有界线性组合，就余下 $\ker M$ 中的列。

最后在[Hermite 等式 (4)](entire.md#全色有号报告)取 $k-2$ 阶系数。$a M^\top J M$ 与 $z$ 无关，故
$$
       \|(H\otimes B^{\otimes(k-2)})
                    P_k^0(H^\top d,\cdot,\ldots,\cdot)\|_{\rm HS}\to0 .
$$
$H,B$ 的逆一致有界。候选违例的格点测试可随确定性前缀列选定，在取 $z$ 以前仍为确定，遂得 (1)。
