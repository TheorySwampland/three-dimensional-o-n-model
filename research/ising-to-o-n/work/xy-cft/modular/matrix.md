# 一侧有限输出时的原格互信息极限

**研究推导，待复核。** 在自由 XY 的真空上采用[真磁局域强实现](../action/compact.md#与磁词及模形式的衔接)的磁场极限及全部前提。以下适用于该文的非高斯双向复返列，不增加带权压强假设。为处理[两臂接触](contact.md)的负项，只在其中一侧对大因子做一次有限矩阵读数。这样可以用[互信息二次式](../action/information.md#相对熵二次式)，在上下界中都不需要两片的联合核分解，允许平面支撑相接或倾斜。

## 有限读数

沿上述格距列任取自由超滤，将磁空间 $\mathcal H$ 等距放入整面空间的 Hilbert 超积，真空 $\Omega$ 由各个格距的真空 $\Omega_n$ 表示。记 $b(Y)$ 为 $[Y_n]$ 压回磁空间的算子。两片原格有限因子 $A_n,B_n$ 互不相交，这里的有限指格点集，算子代数允许无限维。记 $\mathcal A$ 为磁空间上的冯诺依曼代数，要求其中的酉和伴随都能在 $A_n$ 内同时强实现。强实现指有限磁向量表上的强逼近，可用一致有界收缩。设有磁空间上的两份代数 $\mathcal B^-,\mathcal B^+$ 满足

* $\mathcal B^-$ 的酉和伴随都能在 $B_n$ 内同时强实现。
* 所有 $B_n$ 上收缩列的 $b(Y)$ 均落在 $\mathcal B^+$ 内。
* $\mathcal B^+,\mathcal B^-$ 分别同 $\mathcal A$ 对易。

给定保单位完全正映射 $\Phi:M_d\to\mathcal A$，读数和任一对易代数 $\mathcal B$ 的互信息记为
$$
 I(\Phi:\mathcal B)
    =D(\rho\Vert \rho_1\otimes\omega|_{\mathcal B}),\qquad
 \rho(e_{ij}\otimes Y)=
       \langle\Omega,\Phi(e_{ij})Y\Omega\rangle .
$$
$\omega$ 是磁真空态。这里 $\rho$ 正规且为态，由完全正性、对易和第一侧有限维可知。格点上的 $I_n$ 用相同约定。

则 $\Phi$ 有保单位完全正实现 $\Phi_n:M_d\to A_n$，矩阵单位的像及其伴随强实现目标的像。对任一这样的实现，
$$
 \boxed{\qquad
 I(\Phi:\mathcal B^-)
       \ \le\ \lim_{\mathscr U} I_n(\Phi_n:B_n)
       \ \le\ I(\Phi:\mathcal B^+) \ \le\ 2\log d .
 \qquad}                                                          \tag{1}
$$
上界的假设仍可放宽到所有单次压缩都在 $\mathcal B^+$，不要求它们在极限中组成一个乘法表示。

## 同时实现所有矩阵单位

把正矩阵 $[\Phi(e_{ij})]$ 的平方根记作 $C$。用代数中酉的有限线性组合表示其每个元素。由假设可取矩阵 $C_n\in M_d(A_n)$，范数一致有界，每项及其伴随强实现 $C$ 中相应项。磁空间可分，有限表按稠密列对角选取即可。有限积也有强实现，因为每一项在极限上保持磁空间。令
$$
 D_n=C_n^* C_n,\qquad T_n=\sum_i(D_n)_{ii},\qquad
 F_n=\min(1,T_n^{-1/2})
$$
零处函数值取一。由一致多项式逼近，$T_n,F_n$ 在磁空间上都强实现单位。取
$$
 \Phi_n(e_{ij})=F_n(D_n)_{ij}F_n+
                      d^{-1}\delta_{ij}(1-F_n T_n F_n).
$$
此矩阵为正且对角和为一，故给出所需的映射。若需先在一个旋转后的物理区域实现读数，只须对其酉共轭作上述构造。

## 单个乘积参考

对磁代数及格点代数都令 $\mu=\operatorname{tr}_d\otimes\rho_2$，其中 $\operatorname{tr}_d$ 为归一化矩阵迹。则
$$
              \rho\le d^2\mu,\qquad
          I=D(\rho\Vert\mu)-\log d+S(\rho_1).
                                                                    \tag{2}
$$
第一式可先把矩阵侧分成对角块。任一正测试 $Z$ 满足 $Z\le d\,\operatorname{diag} Z$，由块矩阵 Cauchy 得到。每一份对角泛函 $\rho(e_{ii}\otimes\cdot)$ 又不超过 $\rho_2$。第二式为乘积参考的相对熵分解，只在第一因子更换密度。也可先把 $\rho_1$ 换成 $(1-\lambda)\rho_1+\lambda\,1/d$，在相对模算子中第二个态的左作用只乘第一因子的正可逆矩阵，与原来的相对模算子强对易，取对数后再令 $\lambda\downarrow0$。零特征值用支撑投影或 $0\log0=0$ 处理。由支配得 $D(\rho\Vert\mu)\le 2\log d$。矩阵边缘按范数收敛，故只需比较 (2) 的相对熵。

用[二次式 (3)、(4)](../action/information.md#相对熵二次式)的 $Q_u(\rho,\mu)$。在给定 $u>0$ 后，近极大算子的范数可限于 $d/(2\sqrt u)$。对任一一致有界的格点联合测试 $Z_n=[Y_{n,ij}]$ 置
$$
                   Z^\circ=[b(Y_{ij})]\in M_d(\mathcal B^+).
$$
由 $\Phi_n(e_{ij})^*\Omega_n$ 的强实现，每一项 $\langle\Omega_n,\Phi_n(e_{ij})Y_{n,ij}\Omega_n\rangle$ 都有相应的磁矩阵元极限。故
$$
 \lim_{\mathscr U}\rho_n(Z_n)=\rho^+(Z^\circ),\qquad
 \lim_{\mathscr U}\mu_n(Z_n)=\mu^+(Z^\circ).
$$
同一公式用于 $Z_n Z_n^*, Z_n^*Z_n$，两者压缩都不小于先压缩再相乘的值。因二次项前有负号，故
$$
          \lim_{\mathscr U}Q_u(\rho_n,\mu_n)
                        \le Q_u(\rho^+,\mu^+).
$$
下界对任一 $M_d(\mathcal B^-)$ 内测试，将有限个矩阵元写成酉的线性组合并强实现。此时乘积也收敛，得到反向下界。正轴紧区间上二次式上确界为有界凸函数，故等度连续。积分时用 $(1+u)^{-1}\le Q_u\le\min(1,d^2/u)$ 统一控制两端尾部，得到 (1)。

用 (1) 时可以直接取 $\mathcal B^+$ 为 $\mathcal A$ 的对易代数，因为两片原格因子对易，$\mathcal A$ 的酉和伴随有强实现。若在 $B_n$ 的余部还有别的强实现，可把它再缩小。这条结论没有断言两侧都不限制输出维数时的信息收敛。
