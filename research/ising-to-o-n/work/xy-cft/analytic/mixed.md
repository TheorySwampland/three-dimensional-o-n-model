# 磁维数曲率的两种反射配对与有限截止

**研究推导，待复核。** 取[弧上磁维数的二阶式](curvature.md)，$X$ 为磁初级，$h=\Delta$，$A$ 为实单位三次标量初级。只用单个不动场上 $AA$ 对三次不变标量的投影为零，不要求事先有一条真实弧。写 $\lambda=\langle X(0)A(e)X(\infty)\rangle$。为避免与 $\lambda$ 混用，以 $d$ 表径向能量，包括后裔。

## 两个谱表

令 $W(y)=\langle X(0)A(e)A(y)X(\infty)\rangle$，$|n|=1$，$u=n\cdot e$，$P_l$ 为 Legendre 多项式。记
$$
 \begin{aligned}
    (4r)^{h+3}\langle X(-e) A(e) A(rn) X(-rn)\rangle
                     &=\sum_{d,l} p_{d,l} r^d P_l(u),\\
    2^{6+2h}r^6\langle X(-e) X(e) A(rn) A(-rn)\rangle
                     &=\sum_{d,l} q_{d,l} r^d P_l(u).
 \end{aligned}                                                      \tag{1}
$$
令 $b^A,b^X$ 分别为四枚相同态的[中心对称谱权](../oddgain/paired.md#零点单位点与无穷远)，$X$ 版把 $6$ 改为 $2h$。由球反射，$p_{d,l}\ge0$，而 $q$ 是两个向量的配对，
$$
              |q_{d,l}|\le\sqrt{b^A_{d,l}b^X_{d,l}} .
$$
$q$ 只读偶自旋。$p$ 只读内部反号奇态，故 $d\ge h$，$p_{h,0}=4^h\lambda^2$，其它 $d=h$ 项为零。$q_{0,0}=1$，$q_{3,0}=0$。$q$ 的低层还满足
$$
        q_{d_\varepsilon,0}
              =4^{d_\varepsilon}c_\varepsilon
                                    \mathcal C(A,A,\varepsilon),
      \qquad
        q_{3,2}=\frac{18 h}{\pi^2 C_T}>0,                           \tag{2}
$$
其中 $d_\varepsilon,c_\varepsilon>0$ 见[首中性标量](../oddgain/simple.md#两磁点必有严格正耦合)。后一式由[应力三点配对 (6)–(7)](../oddgain/paired.md#零点单位点与无穷远)，将其中两只 $-9/(8\pi)$ 的一只改成 $-3h/(8\pi)$。因为 $AA$ 内部不变，$X X$ 这里只需其内部不变分量。

## 绝对收敛公式

记 $L_{d,l}$ 为[相同三次腿的权](../oddgain/sign.md)。另置
$$
     J_{d,l}(h)=
      \operatorname{Fp}_{\epsilon\downarrow0}
      \int_{-1}^1 P_l(u)
          \int_{2+|u|}^{2/\epsilon}
             (H^2-u^2)\left(\frac{2}{H-u}\right)^{3-h}
                        e^{-d\operatorname{arcosh} H}\,dH\,du .
$$
对 $p$ 的能级，只在 $d=h,l=0$ 时要扣去对数项，取上限 $2/\epsilon$ 的常数项，不能随意改动二的因子。则
$$
 \boxed{\quad
       \frac{2}{\pi}I_X(A)
                   =\sum_{d,l}p_{d,l}J_{d,l}(h)
                           +\sum_{d,l}q_{d,l}L_{d,l}.
       \quad}                                                       \tag{3}
$$
其中 $J_{d,0}(h)>0$ 对 $d>h$，$J_{d,1}(h)>0$ 对 $p$ 中全部自旋一层。后者因为在 $u>0$ 比较 $u,-u$ 时区域相同而 $(H-u)^{h-3}$ 严格较大。第二份和式中真空及应力项分别为 $-9/2$ 和 $18h L_{3,2}/(\pi^2 C_T)<0$。

证明把空间按 $|y|,|1-y|,1$ 哪一项最小分三区，仍用复上半平面表示轴向坐标及横向半径。反演互换第一和第三区，$X$ 两端互换且三次插入的权同体积消去。先在第一域用
$$
          y=\frac{4\rho}{(1+\rho)^2},\qquad
           \rho=e^{-t+i\theta},\qquad H=\cosh t,\quad u=\cos\theta.
$$
以 $r=|\rho|$ 记 (1) 两份和为 $\mathcal P(r,u),\mathcal Q(r,u)$。直接得
$$
     W(y)=|y|^{-h-3}|1-y|^{h-3}\mathcal P(r,u).
$$
确实变换 $z\mapsto((1+\rho)z-2\rho)/(2-(1+\rho)z)$ 把 $0,y,1,\infty$ 送到 $-\rho,\rho,1,-1$。在含无穷远的相应图中，首末两个局部倍率之积等于 $|1-\rho|^2$，中间两个的积为 $|1+\rho|^4/|1-\rho|^2$。代入两种尺寸即得所写式子。第二域把 $1-y$ 作为变换前的坐标，同理
$$
                        W(y)=|1-y|^{-6}\mathcal Q(r,u).
$$
两域都变为 $H\ge2+|u|$。据[中心对称 Jacobian (9)](../oddgain/paired.md#中心对称变量)，$d^3 y\,|y|^{-6}=(\pi/4)(H^2-u^2)\,dH\,du$，而 $|y|/|1-y|=2/(H-u)$。第一、三区共同给 (3) 第一项。$|y|>\epsilon$ 等价于 $H<2/\epsilon-u$，在至多对数发散时，内限的常数不受 $-u$ 改变。第二域没有对数，球孔的处理和[三次态有限部](../oddgain/paired.md#零点单位点与无穷远)完全相同，$u$ 的两号合并给第二项。

## 一个有限数据的尾界

任取 $L>3$，令 $S_L$ 为 (3) 右边两份和只保留 $d\le L$ 的值。取
$$
   r_*=2-\sqrt3,\qquad r_*<r<1,\qquad
   x=\frac{4r}{(1+r)^2},\qquad s=\frac{1-\sqrt{x}}{1+\sqrt{x}}.
$$
写 $\mathcal G_Y(r)=\sum b^Y_{d,l} r^d$，$\Delta_A=3,\Delta_X=h$。设 $B_Y=(x/(1-x))^{2\Delta_Y}$，$B_Y(s/r)^L<1$。用有限量
$$
      U_Y(L)=
        \frac{B_Y}{1-B_Y(s/r)^L}
                 \sum_{d\le L,l} b^Y_{d,l}s^d .
$$
则
$$
 \boxed{\quad
    \left|\frac2\pi I_X(A)-S_L\right|
          \le\frac{9}{r_*^3(L-3)}(r_*/r)^L
                       \sqrt{U_A(L)U_X(L)}.
       \quad}                                                       \tag{4}
$$
例如可取 $r=1/2,L\ge5$。事实上[同轴交叉](../oddgain/sign.md#三个交比区域)给
$\mathcal G_Y(r)=B_Y\mathcal G_Y(s)\le U_Y(L)$。在 (3) 的两个表示式取 $y=x$，得
$$
      \mathcal P(r,1)= (x/(1-x))^{h+3}\mathcal Q(s,1)
                       \le\sqrt{\mathcal G_A(r)\mathcal G_X(r)}.
$$
因此 $\sum p_{d,l}r^d$ 和 $\sum |q_{d,l}|r^d$ 都有同一上盖。对 $d>3$，由 $H\ge2$、$H-u\ge1$、$|P_l|\le1$ 和
$$
      \int_2^\infty H^2 e^{-d\operatorname{arcosh}H}\,dH
           \le \frac{r_*^{d-3}}{2(d-3)}
$$
得 $|J_{d,l}|\le8r_*^{d-3}/(d-3)$，$|L_{d,l}|\le r_*^{d-3}/(2(d-3))$。积分上盖只须令 $H=\cosh t$，再用 $\cosh t\le e^t$、$\sinh t\le e^t/2$。故 (4) 成立，并证明所用展开绝对可和。这里 (2) 和各 $q$ 中的号是真实配对，不能从 $p$ 的正定性擅自将 $q$ 也改成平方。

## 作为复返点的检验

以 $E_L$ 记 (4) 右边。若 $\lambda=0$ 且在某一截止有 $S_L>E_L$，则此场不可能是[复返弧闭包的磁维数最小点](curvature.md#结论)。$S_L<-E_L$ 时同理排除最大点。在真实 $I_X(A)$ 严格不合号时，某个有限截止必能检测，因为 $U_A(L),U_X(L)$ 有固定上界。若在某水平的所有允许驻点上均能以同一种号排除其中一个极值，则这一水平无法仅由正则秩一的复返族承担。这里没有给出 XY 的实际低谱数值，也没有由单个 $p$ 的非负性证明 (3) 的总号。
