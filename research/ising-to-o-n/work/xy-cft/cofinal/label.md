# 在整片外部施加效果的精确一阶式

**研究推导，待复核。** 在[完整物理网](intrinsic.md)上取 $A$ 为开内盘，$B$ 为较大同心闭盘的外部，$D$ 为两者之间的开环。用同一字母指相应代数，$T=AD=A\vee D$。由[去弧和对偶](conditional.md#平面曲线的拼合)及[精确对偶](exact.md)有 $B'=T,\ (AB)'=D$。记 $I=I_\Omega(A:B)<\infty$，$G$ 为[一阶向量](score.md)。本页的效果在 $B$ 中，因此不属于 $AB$ 的共同补片。

## 从两份相同的标签得到余项

令 $Y\in B$ 自伴，$\omega(Y)=0$，$1+Y\ge0$，记 $\xi_Y=\sqrt{1+Y}\,\Omega$，$R_N(Y)$ 为在 $N\subset T$ 上 $\xi_Y$ 的态相对真空的相对熵。则
$$
 \boxed{\quad
      I_{\xi_Y}(A:B)-I
        =\operatorname{Re}\langle G,Y\Omega\rangle
                                  -R_A(Y)-R_T(Y)+R_D(Y).
      \quad}                                                       \tag{1}
$$
尤其余项在 $[-2R_T(Y),0]$ 中。由[四分之一次幂上盖 (1)](filter.md#补片相对熵的对称估计)有 $R_T(Y)\le\|\Delta_T^{-1/4}Y\Omega\|^2$，对只满足 $1+Y\ge0$ 的端点，原证明中从 $u=0$ 向 $u=1$ 仍有 $p_u\ge(1-u)p$，故同样成立。

先取有限次分支 $e_i\in B$，$\sum e_i^*e_i=1$。设 $p_i=\|e_i\Omega\|^2,\ \xi_i=p_i^{-1/2} e_i\Omega$，空项略去。引入两个相同标号的有限矩阵因子 $H,F$，在
$$
                \Psi=\sum_i e_i\Omega\otimes |i\rangle_H
                                        \otimes |i\rangle_F
$$
上计算。对 $N\subset T$ 写 $\chi_N=I_\Psi(N:F)$，即按 $p_i$ 平均的 $N$ 上各个 $\xi_i$ 态相对真空的相对熵。这由 $\Psi$ 在 $NF$ 上是经典标号、$N$ 上边缘仍为真空即得。无限代数上可先同时近似各个相对熵，再用有限直和公式。

有 $I_\Psi(A:BHF)=I$，因为加上两份标号是 $B$ 中的一列等距。在其像上可作逆向共轭，另在补角上填一份固定态，两个方向的有限矩阵读数均可传递。又
$$
        I_\Psi(A:BH)=\chi_A+\sum_i p_i I_{\xi_i}(A:B)
$$
只是在 $H$ 上先读出经典标号。精确地，先对 $A$ 取一份有限读数，用直接分块的相对熵，$B$ 的有限读数允许依赖标号。再由[有限共同读数](../fixed/matrix.md#一次读数可以同时恢复任意有限份试验)同时逼近有限多个上确界。因而各分支互信息均有限。

由[条件信息的对称性](../fixed/matrix.md#定义与结论)和[有限矩阵端的对偶 (1)](../pulserow/complement.md#两行的正交分解)，
$$
 \begin{aligned}
        I_\Psi(A:BHF)-I_\Psi(A:BH)
          &= I_\Psi(F:ABH)-I_\Psi(F:BH)\\
          &= I_\Psi(F:T)-I_\Psi(F:D)=\chi_T-\chi_D .
 \end{aligned}
$$
第一行可以先为 $A$ 选共同的有限读数，然后用有限端 $F$ 写差。第二行中在去掉 $F$ 的空间上，$ABH$ 和 $BH$ 的对易子分别是 $D$ 和 $T$。合并即得
$$
        I-\sum_i p_i I_{\xi_i}(A:B)=\chi_A+\chi_T-\chi_D .           \tag{2}
$$

在 (2) 取 $e_i=\sqrt{p_i}\sqrt{1+t_iY}$，其中 $p_i$ 是概率权，$\sum p_i t_i=0$。于是
$$
       f(t)=I_{\xi_{tY}}(A:B)-I+R_A(tY)+R_T(tY)-R_D(tY)
$$
满足 $\sum p_i f(t_i)=0$。取任意一正一负两点，给 $f(t)=c_Yt$，覆盖 $1+tY\ge0$ 的整个区间。

为识别 $c_Y$，取真空损失趋零的一列正距矩阵试验，在 $\xi_{tY}$ 下用同一试验。只看 $|t|\|Y\|\le1/2$。记 $e=\sqrt{1+tY}$，输出的 $B$ 端映射为 $\Phi$。把它换成
$$
        b\longmapsto e\Phi(b)e/2+\tau(b)(1-e^2/2)
$$
仍为保幺完全正映射，$\tau$ 取任一矩阵态。新试验在真空下的输出支配原试验在 $\xi_{tY}$ 下输出的一半。因此[实际端点一阶律 (1)](first.md#一份共同纯化中的梯度)的产品常数可统一选取。先令真空损失趋零，再用[同一等距像逼近梯度 (1)](score.md#同一线性读数)和 $\xi_{tY}=\Omega+tY\Omega/2+O_Y(t^2)$，得到
$$
        I_{\xi_{tY}}(A:B)-I
              \ge t\operatorname{Re}\langle G,Y\Omega\rangle
                                 -C_Y t^2\log(e_0/|t|),
                    \qquad e_0=\exp(1).
$$
各相对熵为 $O_Y(t^2)$，以正负 $t$ 趋零得到 (1)。这一步没有要求相对熵中所有无限系统都改用某一共同的迹。

## 只保留一侧有限检测端

令 $\Phi:M_d\to A$ 为任一保幺完全正映射，$\ell(\xi)=I_\xi(A:B)-I_\xi(\Phi:B)$ 为信息损失。对上述任一外侧分支，
$$
                 \sum_i p_i\ell(\xi_i)\le \ell(\Omega).             \tag{3}
$$
确实把 (2) 中的 $A$ 改成读数 $\Phi$，右边变成
$$
               I_\Psi(\Phi:H)+I_\Psi(\Phi:F\mid BH).
$$
分别不超过 $\chi_A$ 和 $I_\Psi(A:F\mid BH)=\chi_T-\chi_D$，只因测试端私有处理不增加条件信息。相减即得 (3)。特别取 $\|Y\|\le1$，用 $e_\pm=\sqrt{(1\pm Y)/2}$，则
$$
                       \ell(\xi_Y)\le2\ell(\Omega).
$$
此结论同时适用于任意多种 $Y$，只要每种分别符合条件，$\Phi$ 无须改变。

## 两处有界变化

改取[正离的两处改动](conditional.md#有隙条件信息) $A,B$ 和条件片 $D$，或普通正距两端且 $D$ 为空。此节 $T=DAB$，$Y=Y^*\in T'$，$\omega(Y)=0,\ \|Y\|\le1/2$。记
$$
        C(\xi)=\delta_D^\xi(A:B),\qquad
        C_\Phi(\xi)=I_\xi(\Phi:DB)-I_\xi(\Phi:D),\qquad
        \ell_C(\xi)=C(\xi)-C_\Phi(\xi)\ge0 .
$$
则
$$
 \boxed{\quad
    \ell_C(\xi_Y)\le 2\ell_C(\Omega)
          +\sum_{\pm}[ R_T(\pm Y)-R_D(\pm Y)] .
       \quad}                                                      \tag{4}
$$
对 $\pm Y$ 各取一半权重。用[共同补片的精确式 (1)](effect.md#共同补片上的一阶泛函)及同一式在 $\Phi$ 输出上的版本，得到
$$
    \tfrac12\sum_\pm\ell_C(\xi_{\pm Y})
      =\ell_C(\Omega)+\chi_T-\chi_{DA}
                         -\chi_{D\Phi B}+\chi_{D\Phi}.
$$
这里每个 $\chi$ 都是原态上相应有限标号的互信息，$\Phi$ 一旦出现就先只保留这一输出。同一公式也可在共同的有限读数上算平均再传递，因施加 $\Phi$ 后保留的各边缘仍关于符号作仿射变化。由 $\chi_{D\Phi B}\ge\chi_{D\Phi}$ 和 $\chi_{DA}\ge\chi_D$ 即得 (4)。实际上对任意共同补片的有限分支，用共同读数证明的同一平均式也成立，只须每一项有限。

因此，在同一只不动场上，若 $A,B,D$ 为[短管的两次开口](short.md#两次正离开口)中一项，初盘中心固定在零点，半径在 $(0,1)$ 的紧区间，$Y$ 在单位盘外，则
$$
             \ell_C(\xi_Y)
                 \le2\ell_C(\Omega)+C h\|J'Y\|^2 ,
                    \qquad J'=\Delta_{M_1}^{-1/4} .                 \tag{5}
$$
这是由[同心夹逼 (1)](cancel.md#同心夹逼不必对外部测试作平滑)给出的直接代价。一般固定有界表仍在单位盘内时，用[对称估计](filter.md#补片相对熵的对称估计)即得去掉 $h$ 的版本。
