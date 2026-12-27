# 四次单列读数提高所有高维的角方差下界，八分量也有严格反向 Hessian

**研究推导，待复核。** 接[无条件逐层下界](hierarchy.md)、[确定矩阵的大参数极限](value.md)和[从方差推回真实 Hessian](strict.md)。本页改动可见列上的标量测试，磁场耦合仍是同样的非负均场窗。

## 结论

真实分量数 $N\ge5$，$z$ 为一根可见列，$\mathcal D$ 为它与第二根实轴的共同转动导数，约定 $\mathcal D s_i^1=s_i^2$。写
$$
     \Gamma(F)=E(\mathcal D F)^2,\qquad
     h=(N-4)/2,\qquad
     e_*=4h,\quad c_*=\frac{N/2-2h+2h^2}{h}.
$$
对任意固定 $b\in\mathbb R$，令 $\rho=4b-h$。在任意有限零场铁磁图和可见列的整体偶多项式 $F(z)$ 上，
$$
  \boxed{\quad
   \sup_{\deg F\le4}\frac{\operatorname{Var}F}{\Gamma(F)}
      \ \ge\ \frac{N/2+\rho+\rho^2/2+2b^2 c_*^2}
                       {\rho^2+4b^2 c_* e_*} .
      \quad}                                                       \tag{1}
$$
图可取与[逐层均场反例](hierarchy.md)相同的层次图，参数 $T$ 任意充分大。$b=0$ 恰为二次读数的大参数最佳迭代极限 $1/2+8/(N-4)^2$。右端在 $b=0$ 的导数是 $4(1+4/h)/h^2>0$，所以对每个维数都可严格提高。这里没有声称右端超过**所有有限图**上二次读数的上确界。

特别在 $N=8$，取 $b=1/20$，$e_*=8,c_*=4$，得
$$
                  \sup_{\deg F\le4}
                     \frac{\operatorname{Var}F}{\Gamma(F)}
                              \ \ge\ \frac{195}{178}>1 .
$$
用[严格反向的证明](strict.md#证明)，取多项式 $\psi$ 使 $L\psi$ 逼近中心化 $F$。可在有限图上实现
$$
          E Q_z(A,A)-E W_z(A,A)>c\|L\psi\|_2^2,\qquad
          A(z)=\nabla^2\psi(z),\quad 0<c<17/178 .
$$
次数至多四的是 $F$，未限制 $\psi$ 的次数。还可按[三维诱导子图模拟](../folded/model.md)先传递 (1) 的严格下界，再选取 $\psi$。因为传递时自旋用线性组合替代，$\mathcal D$ 与替代相容，各有限次矩均收敛。

## 一步升图中连同转角导数取极限

在固定有限图上取非零非负磁窗 $Z$，$k=E Z_1^2,\ \Delta=k^2-E Z_1^4/3$。对任一中心化光滑偶读数 $F(z)$ 记
$$
     a_F=\frac{E F Z_2^2}{\sqrt\Delta},\qquad
     j_F=\frac{E F Z_1^2}{\sqrt\Delta},\qquad
     c_F=E F^2,\quad e_F=\Gamma(F) .
$$
以 $T>0$ 作[真实临界窗提升](observer.md#一步后的条件负四阶)，$M$ 份副本，磁窗 $Z'$。令
$$
   X_M=Z'_1,\qquad
   U_F=M^{-1/2}\sum_{i=1}^M F(z^{(i)})-(j_F-a_F)X_M^2
                                 -\text{该式的均值}.
$$
下文 $\langle B\rangle_0$ 表 $B$ 减去新图均值。用[集体极限](mean.md#取许多独立副本再作小的全连接)的缩放版
$$
             Y\in\mathbb R^N,\qquad d\mu_Y\propto
                      e^{-T|Y|^2-|Y|^4/2}\,dY,\qquad t=|Y|^2 .
$$
当 $M\to\infty$，对任何有限批旧读数 $F$，有以下联合的全阶矩极限，
$$
       Z'\to Y,\qquad
       U_F\to G_F+a_F(t-E t),\qquad
                 \mathcal D U_F\to B_F .                           \tag{2}
$$
$G,B,Y$ 三组相互独立，前两组中心高斯，分别按旧读数的协方差和旧转角导数的协方差取值。

证明在完整高斯辅助场 $H$ 下，每份读数的均值为
$$
      E_H F=\frac{\sqrt\Delta}2\big(a_F|H|^2+
                                 (j_F-a_F)H_1^2\big)+O(|H|^4).
$$
对 $E_H F$ 的 $H$ 作第一、二轴转角导数，等于 $E_H\mathcal D F$，因为图的零场律共同转动不变。因此后者为
$\sqrt\Delta(j_F-a_F)H_1 H_2+O(|H|^4)$。用 $Y_M=\Delta^{1/4}M^{1/4}H/\sqrt2$，$Z'$ 在任意固定阶均值下逼近 $Y_M$。故 $U_F$ 的集体项消去 $H_1^2$ 的贡献，转角导数中又消去整个二阶均值。中心化和的条件中心极限定理给其余两组高斯，二者协方差为零，因为在零场旧图上，$\mathcal D F$ 关于第二轴反号为奇，任一旧读数为偶。有限旧图上的导数有界，高斯辅助场的全阶矩控制及中心化独立和的矩展开给联合各阶矩的收敛。

## 二次辅助读数和四次主读数

记 $\epsilon=T^{-1}$，$ds=\epsilon^2$。始终保留一份二次辅助读数 $D$ 和一份至多四次的主读数 $F$。对下一张图取
$$
  \begin{aligned}
       D'&=(1-\tfrac h2 ds)U_D-2h\langle X_M^2\rangle_0,\\
       F'&=U_F+\rho\langle X_M^2\rangle_0+
                                      b\epsilon\langle U_D^2\rangle_0 .
  \end{aligned}                                                    \tag{3}
$$
特别，辅助读数没有递归取平方。因此任意多次迭代后，主读数仍至多四次。

先在一步的 $M\to\infty$ 极限计算。对右端任一旧读数 $B$，
$$
  \begin{aligned}
      a_{U_B}&=(1-\tfrac h2 ds+o(ds))a_B,\\
      c_{U_B}&=c_B+(N/2) a_B^2 ds+o(ds),\qquad e_{U_B}=e_B,\\
      a_{\langle X_M^2\rangle_0}&=-\epsilon^2/2+o(ds),\\
      c_{\langle X_M^2\rangle_0}&=ds/2+o(ds),\qquad
          e_{\langle X_M^2\rangle_0}=ds+o(ds),\\
      \operatorname{Cov}(U_B,X_M^2)&=a_B ds/2+o(ds),\qquad
             E[(\mathcal D U_B)(\mathcal D X_M^2)]=0 .
  \end{aligned}                                                    \tag{4}
$$
第一行用 $a_{U_B}=a_B\operatorname{Var}(t)/(N\sqrt{\delta_N(T)})$ 及[大参数展开 (4)](hierarchy.md#大-t-时的系数)。$X_M^2$ 对异轴磁平方的归一化协方差正是 $-\sqrt{\delta_N(T)}$。二次谐波能量为 $4 E Y_1^2 Y_2^2$。

关键在新增项，
$$
   \begin{aligned}
     a_{\langle U_D^2\rangle_0}
        &=a_D^2\frac{E(t-E t)^3}{N\sqrt{\delta_N(T)}}
                          =2a_D^2\epsilon+o(\epsilon),\\
     c_{\langle U_D^2\rangle_0}&=2 c_D^2+o(1),\qquad
            e_{\langle U_D^2\rangle_0}=4 c_D e_D+o(1) .
   \end{aligned}                                                   \tag{5}
$$
因为按 Gamma 形状 $N/2$，$E(t-Et)^3=N\epsilon^3+O(\epsilon^5)$。$U_D^2$ 与 $U_F$ 的协方差为 $a_D^2 a_F E(t-Et)^3$，与 $X_M^2$ 的协方差为 $a_D^2 E(t-Et)^3/N$。而转角导数的两项混合协方差恰为零。与 $\mathcal D U_F$ 相乘时用 (2) 的 $E U_D=0$，与 $\mathcal D X_M^2$ 相乘时用 $E B_D=0$。不需要假设辅助读数与主读数本来正交。

## 连续极限及长段比值

由 (3)–(5)，先对每步取 $M\to\infty$ 的迭代极限，在 $T\to\infty$、步数乘 $ds$ 趋于有限 $s$ 时，六个量从零起步满足
$$
 \begin{aligned}
   \dot a_D&=-h a_D+h,\\
   \dot c_D&=-h c_D+(N/2)a_D^2-2h a_D+2h^2,\qquad
             \dot e_D=-h e_D+4h^2,\\
   \dot a_F&=-\tfrac h2 a_F-\rho/2+2b a_D^2,\\
   \dot c_F&=(N/2)a_F^2+\rho a_F+\rho^2/2+2b^2 c_D^2,\qquad
             \dot e_F=\rho^2+4b^2 c_D e_D .
 \end{aligned}                                                     \tag{6}
$$
这是普通 Euler 极限。确切地，经过一次 (2) 后，六个输出的矩都有只读六个输入及 $T$ 的连续式，由上面的交叉项计算可见。每步小余项在六个输入的有界集上一致。右端局部 Lipschitz 且解在任意有限段有界，离散 Gronwall 到首次离开解的固定邻域前即可排除离开，得整个有限段收敛。对固定 $T$ 和有限步数，迭代极限按连续性可由真正的有限图逼近，每步只需要旧图上固定的两个测试与它们的磁窗参数。

现在将连续段长度 $s$ 送到无穷。前面三式给
$$
                  a_D\to1,\qquad c_D\to c_*,\qquad e_D\to e_* .
$$
第四式因 $\rho=4b-h$ 给 $a_F\to1$。最后两式的导数分别趋于 (1) 的分子和分母，分母严格正，故得到 (1)。
