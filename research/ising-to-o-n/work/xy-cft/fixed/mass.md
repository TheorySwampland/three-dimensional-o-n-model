# 体积测度在完整物理荷上的积分

**条件推导，待复核。** 在[临界荷 (2)、(3)](part.md#同一底射线的全部能级)上工作。记可读事件域的测度为 $\rho$，空间为 $\mathcal K_\chi=L^2(T,\rho)$，物理径向能量为 $D$，用 $E_d$ 表能量 $d$ 的投影。$v$ 为[体积公式 (1)](../oddgain/volume.md)中这一条正底射线的向量，$m=\|v\|^2=\int v\,d\rho$。$\rho$ 与该荷的两孔条件乘积限制等价，一般不是有限测度。

## 全荷的一阶上界

记 $\kappa=4\pi/3$。令 $0<R<1$，
$$
          I_R=\kappa^{-1}\int_{B_R}v_z\,d^3z=R^D1,\qquad
                  v_z=e^{z\cdot P}v .
$$
末项按非负函数的单调极限读取。由体积公式 $I_R\uparrow1$，对 $0<R,S<1$，
$$
 \boxed{\quad
       \langle I_R,I_S\rangle
        =3m\int_0^{RS}\frac{u^2}{(1-u^2)^3}\,du
        =3m\sum_{n\ge0}
           \frac{(n+1)(n+2)}{2(2n+3)} (RS)^{2n+3}.
 \quad}                                                              \tag{1}
$$
事实上 $S^D v_z=S^3v_{Sz}$，故 $\langle I_S,v_z\rangle=m S^3(1-S^2|z|^2)^{-3}$，用[一阶矩 (4)](../oddgain/volume.md#只由临界维数决定的二点核)即可。另有 $R^D I_S=I_{RS}$，各能级的 $i_d=R^{-d}E_d I_R$ 不依赖 $R$，由 (1) 得
$$
   \|i_{2n+3}\|^2=\frac{3m(n+1)(n+2)}{2(2n+3)},\qquad
   i_d=0\quad(d\notin 3+2\mathbb Z_{\ge0}).
$$
每个非零 $i_d$ 都是 $v$ 的旋转标量后裔，在 $d=3$ 时就是 $v$。这是由 $I_R$ 的球积分在球心展开得到。此断言只涉及积分，不要求该荷中没有别的初级。

令 $E_{\le L}=\mathbf1_{D\le L}$。则对整个荷有
$$
 \boxed{\quad
  \|\xi\|_{L^1(\rho)}
    \le C\sqrt m\,(1+L)\|\xi\|_2
                          \qquad(\xi\in E_{\le L}\mathcal K_\chi).
 \quad}                                                              \tag{2}
$$
因为 $R^D$ 保正，
$$
      |\xi|\le R^D|R^{-D}\xi|,\qquad
      \|\xi\|_1\le\langle I_R,|R^{-D}\xi|\rangle .
$$
这里在两侧取非负截断即可使用 $1$。取 $R=\exp(-1/(1+L))$，按 (1) 及 $\|R^{-D}\xi\|\le e\|\xi\|$ 得 (2)。其阶数不能降低，以 $\sum_{d\le L} i_d$ 归一化后测试普通积分即可。

更一般地，对任意 $\epsilon>0$，
$$
  \|\xi\|_1\le C_\epsilon\sqrt m\,\|(1+D)^{1+\epsilon}\xi\|_2,\qquad
  \int\xi\,d\rho=\sum_d\langle i_d,E_d\xi\rangle .                    \tag{3}
$$
先对有限谱用 $I_R\uparrow1$，再对二倍带用 (2) 及 Cauchy 即可。若只用 $\|(1+D)\xi\|_2$，即使普通积分在有限谱上的范数也随截断增长为 $\asymp\sqrt{m\log L}$，由 (1) 直接求平方和。由[保球群作用 (1)](../pulserow/escape.md#群作用)可知 (3) 是保球群不变的正线性泛函。它不属于 Hilbert 空间。

## 积分下的球内位置

取非负 $\xi$ 满足 (3) 的右侧有限。在测度 $\xi\,d\rho$ 下按[体积核](../pulserow/escape.md#从一份角记录抽一个点)抽球内点，所得未归一密度为
$$
                \kappa^{-1}\langle v_z,\xi\rangle\,d^3z .
$$
只要 $\xi$ 在有限谱带内，此密度就是非负实多项式。具体地，$v_z$ 的第 $n$ 次齐次部分恰是 $E_{3+n}v_z$，故次数至多 $\lfloor L-3\rfloor$。常数项是 $\kappa^{-1}\langle v,\xi\rangle$，$\xi\ne0$ 时严格正。在此结论中不能把 $\xi\,d\rho$ 换成物理态的角概率 $|\xi|^2\,d\rho$。

对一般 $\xi$ 还可将非负测试和积分限定在任一方向集。令 $h$ 为单位球面上有界 Borel 函数，
$$
       I(h)=\kappa^{-1}\int_{B_1}h(\widehat z)v_z\,d^3z,\qquad
                    \widehat z=z/|z|\quad(z\ne0).
$$
这是 $\rho$ 上范数至多 $\|h\|_\infty$ 的乘子。若 $h\ge0$，则作为非负可测函数
$$
       I(h)-e^{-tD}I(h)
          =\kappa^{-1}\int_{e^{-t}<|z|<1}
                                     h(\widehat z)v_z\,d^3z\ \ge0 . \tag{4}
$$
由此对 $0\le\xi$ 满足 $\|(1+D)^{2+\epsilon}\xi\|_2<\infty$，有
$$
                    \int I(h)\,D\xi\,d\rho\ge0 .
$$
确实 (4) 除以 $t$ 后可将热算子移到测试侧，用 (3) 对差商取一阶极限。对有限谱 $\xi$，这个正泛函在方向上的密度就是上述多项式在单位球面的限制，取普通球面面积为参考。这个边值只在先与测试配对后读取。双曲卷积的[临界尾](../pulserow/hyperbolic.md#临界尾)给出逐记录边值可为零的例子。

(3) 和 (4) 是临界逃逸必要的全荷条件。没有由它们推出任一局部有界量子制备 $X\Omega$ 本身在 $L^1(\rho)$ 中，后者的径向高能尾不受 (2) 控制。
