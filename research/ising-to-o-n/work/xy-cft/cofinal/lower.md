# 用一份态的条件信息梯度作全局下支撑

**研究推导，待复核。** 在有限矩阵代数上取任意三槽 $A,B,D$，允许任一槽是一维的。$\xi,\zeta$ 是共同纯化空间中的单位向量，包括一切辅助槽。记 $d=\|\zeta-\xi\|\le1$，$X$ 依次取 $ABD,D,AD,BD$，系数 $c_X$ 依次为 $1,1,-1,-1$。用 $\rho_X,\tau_X$ 分别记两向量的边缘，置
$$
        J(\xi)=I_\xi(A:B\mid D),\qquad
        L_\rho=\sum_X c_X\log\rho_X .
$$
对数在相应支撑内取值，核上补零，算子均在其余槽上乘恒等。允许固定读出后在纯化空间上比较。

## 结论

有绝对常数 $C$ 使
$$
 \boxed{\quad
    J(\zeta)\ \ge\ J(\xi)
         +2\operatorname{Re}\langle L_\rho\xi,\zeta-\xi\rangle
                         - C d^2\log(e/d).
       \quad}                                                        \tag{1}
$$
不需要联合态或边缘的最小非零本征值下界，也不需要任何一侧的秩限制。交换两向量得到反向不等式，但右边的一阶向量也随之更换。这与[两边都有限制的绝对余项](triple.md#只按第一槽阶数计费)的量词不同。特别有
$$
                J(\xi)\le J(\zeta)+2d\,\|L_\rho\xi\|
                                     + C d^2\log(e/d).              \tag{2}
$$

## 四份相对熵同时取中点

令 $\delta=\zeta-\xi$，$m_X=(\rho_X+\tau_X)/2$，$L_m=\sum_X c_X\log m_X$。对这两向量张成的空间内任一向量 $v$，按 $\|v\|^2$ 加权读取条件信息和各边缘相对熵 $R_X(v)$，后者都以 $m_X$ 为参考。直接展开有
$$
       J(v)=\langle v,L_m v\rangle+\sum_X c_X R_X(v),\qquad
             \Big|\sum_X c_X R_X(v)\Big|\le R_{ABD}(v) .           \tag{3}
$$
后式由 $R_D\le R_{AD},R_{BD}\le R_{ABD}$。相对熵均可在纯化空间上以
$\frac12(|\xi\rangle\langle\xi|+|\zeta\rangle\langle\zeta|)$ 为参考作上界。该参考的两个特征值为 $(1\pm|\langle\xi,\zeta\rangle|)/2$，较小者至多 $d^2/4$。所以
$$
       R_{ABD}(\xi)+R_{ABD}(\zeta)\le C d^2\log(e/d),\qquad
             R_{ABD}(\delta)\le d^2\log(4/d^2).
$$
前一式用两份纯态的平均相对熵为混合熵，后一式用
$|\delta\rangle\langle\delta|\le 2(|\xi\rangle\langle\xi|+|\zeta\rangle\langle\zeta|)$。由 $J(\delta)\ge0$ 及 (3)，展开 $\zeta=\xi+\delta$ 即得 (1) 中将 $L_\rho$ 换成 $L_m$ 的式子。

## 回到实际向量

逐槽写 $r=\rho_X,w=m_X$，用[两谱表 (2)](first.md#两侧谱尾)的实变量 $x=\log(\lambda/\mu)$，概率质量是 $\lambda\operatorname{Tr}(p_\lambda q_\mu)$。因 $r\le 2w$，有 $E e^{|x|}\le3$。另外
$$
     E(1-e^{-x/2})^2
             \le\|\sqrt r-\sqrt w\|_2^2\le C d^2 .
$$
确实 $r,w$ 可分别取纯化
$(\xi\oplus\xi)/\sqrt2,(\xi\oplus\zeta)/\sqrt2$，再用[平方根距离 (3) 后](first.md#统一截去相对频率)。故在 $|x|\le 8\log(e/d)$ 内用 $|x|\le C\log(e/d)|1-e^{-x/2}|$，外部用指数尾，得到
$$
       \|(\log r-\log w)\xi\|^2=E x^2
                                  \le C d^2\log^2(e/d).
$$
四项相加，(1) 得证。$d=0$ 直接成立。

## 任意有限表的单侧传递

若 $D=D_1D_2$，$\xi$ 在两槽 $A D_1$ 和 $B D_2$ 的联合态被 $K$ 倍某份产品态支配，则
$$
                  \|L_\rho\xi\|\le C(1+\log K).                     \tag{4}
$$
这是由[正距两端的上盖 (1)](first.md#一份共同纯化中的梯度)及四个普通互信息的有号和，分别对两端保留或丢掉 $A,B$。每次使用同一产品上盖的边缘。若 $\xi$ 跨两组连同各自附加的纯化槽的 Schmidt 秩为 $r$，可取 $K=r^2$，因为以一侧 $r$ 维全混合与另一侧真实边缘作产品即可。若只知 Schmidt 概率 $\lambda_j$ 的尾，直接对跨组的每个普通信息用以下变体，
$$
               \|L_\rho\xi\|^2
                     \le C\left(1+\sum_j\lambda_j\log^2\lambda_j\right).
                                                                    \tag{5}
$$

确实任一普通信息取联合态 $f$ 和边缘积 $g$，令 $x$ 为联合态在前的两谱表对数比。负部有指数尾。正部由
$$
        P(x>v)\le2E(1+e^{v-x})^{-1},\qquad v>0
$$
控制。右边在丢弃前更大，因它的一半就是[相对熵二次式](kosaki.md#一份实现的投影)中 $u=e^v$ 的最优值。未丢弃前联合态纯，$x$ 正是概率 $\lambda_j$ 下的 $-2\log\lambda_j$。上述式乘 $2v$ 积分，对每个 $x$ 先到 $x_+$ 直接积分，其后用 $e^{x-v}$ 即得 (5)。因此不要求比较态 $\zeta$ 有任何熵尾。

还可把这项施于两份重复的 $\xi$，在 $A_1,A_2$ 上作交换，在 $D_1D_2$ 上任作酉，在余下纯化槽 $X_1X_2$ 上任作酉，$B_1,B_2$ 不动。此时
$$
               J(\xi)=I(A_2:B_1\mid D_1D_2)                       \tag{6}
$$
在变换后的双份态上读取。确实交换前用独立性，再按给定槽或纯化槽的酉不变性即可。若有如此选择使得最终两副本之间的 Schmidt 概率满足 (5) 的共同预算，同一选择用于 $\zeta$，两份态的距离至多 $2d$，便可对原 $J$ 作单侧比较。这里没有要求把两个原副本在酉变换后仍看成独立。最后，(2) 在可由共同有限表取极限的场合只需要在逼近 $\xi$ 的表列上给出 (4)、(5) 或直接给出 $\|L_\rho\xi\|$ 的共同上界。
