# 同时大正质量和大磁密度的恒场行列式

**研究引理，推导待复核。** 用[热质量与周期的终点积分](hotatom.md)的记号和限序，特别 $r\downarrow0,\ 0\le t\le C_* r^{-2},\ |B_n|\le C_* r^{-2}$，$a\asymp r^{4/3}$，$g=e\sqrt a$，$L=1+|\log r|$。停止后的正质量参数是 $d_0=t a^2+g^2$。$V=(na)^3$。

## 结论

取单位时间标准三维布朗闭桥有向面积 $\mathfrak a$，置
$$
     \mathcal D_t(B)=
          \int_0^\infty\frac{du}{u(2\pi u)^{3/2}}\,
                    e^{-t u/2}\ E[1-\cos(2\pi u B\cdot\mathfrak a)].
                                                                    \tag{1}
$$
对整数 $k$ 使 $B_n=k/(na)^2\to B$，有
$$
    \boxed{\quad
       \limsup_{N\to\infty}\limsup_{n\to\infty}
           \left|-\frac1V\log\frac{I(k)}{I(0)}
                   -\frac{|B|^2}{2 c_e^2}-\mathcal D_t(B)\right|
                                          \le C r^{-8/3} L^C .
             \quad}                                                 \tag{2}
$$
$c_e=e/(2\pi)$。本页在 GG 的共同物理质量轴上工作，$t$ 在去掉最细格距时固定。这里要保留 $d_0$ 直到游走长度求和后，不能在带场行列式中用无质量代替。

## 软钉分母

在给定终点联络的细提升 $A$ 上，按[标量积分 (2)](hotatom.md#结论)及两次 Schur 消元，
$$
 \begin{aligned}
   \log\frac{\det K_A(d_0)}{\det K_0(d_0)}
        &=D_A(d_0)-D_A^{\rm pin}(d_0),\\
     D_A(d_0)&=\log\frac{\det(\nu^2\mathcal L_A+d_0I)}
                                  {\det(\nu^2\mathcal L_0+d_0 I)},\\
   D_A^{\rm pin}(d_0)&=
        \log\frac{\det(\nu^2\mathcal L_A+d_0I+\alpha_\nu P_\nu)}
                   {\det(\nu^2\mathcal L_0+d_0I+\alpha_\nu P_\nu)} .
 \end{aligned}                                                      \tag{3}
$$
$P_\nu$ 在层树规范中取块常量投影。由[给定均值的曲率界 (2)](../localcost/lift.md#结论)，细面角满足
$$
          \nu^2\|F_A\|_\infty\le \rho=C g\ell^6 .
$$
则
$$
          |D_A^{\rm pin}(d_0)|/n^3
                    \le C \rho^2(1+|\log\rho|)^5 +o_n(1) .
                                                                    \tag{4}
$$
详细核对在[软钉的二次量 (7)](../localcost/gaussian.md#原软钉只留二次量)中加 $0\le d_0\le1$ 的变化。插值预解式改为
$$
             Q_v^A=\big(\nu^2\mathcal L_A+(1+d_0)I
                            +v(\alpha_\nu P_\nu-I)\big)^{-1}.
$$
齐次项与一阶恒等迹部分的长度 $l$ 权改为
$$
        \left(1+\frac{1-p} {1+d_0}\,l\right)p^l,\qquad
                 p=\frac6{6+(1+d_0)/\nu^2}.
$$
仍由 $C e^{-c l/\nu^2}$ 控制。对一阶投影迹与二阶积分迹，分母只增加常数，原来的块隙、逆的每块 Hilbert–Schmidt 界及核尾都保持。截在 $R=C_1(1+|\log\rho|)$ 块的内盒，角位移参数的一二阶导数型界仍分别为 $O(R\rho)$ 和 $O((R\rho)^2)$。局部块迹为偶，零点无一次项，二阶上界仍为 $C R^3(R\rho)^2$。各步没有负次的 $d_0$，故得 (4)。

## 不带钉的部分

用[覆盖格的闭路](../localcost/gaussian.md#两份软钉)及[高斯平均估计](../localcost/average.md#结论)的记号。固定 $N,r,t$ 后送 $n$，因 $d_0>0$，
$$
            \frac{D_A(d_0)}{n^3}
                  =\mathcal D_p(A)+o_n(1),\qquad
            p_l=\left(\frac6{6+d_0/\nu^2}\right)^l .
$$
确实绕圈部分只在长度至少 $n\nu$ 出现，尾用几何级数控制，无论平坦部分如何。此处 $p_l$ 与上一节的 $p$ 不同。写 $\theta=a^2 B_n$，$W=X-\mu_n$，则细面角为
$$
          2\pi\ast^{-1}\theta/\nu^2+(g/\sqrt\nu)\Pi_h W ,
$$
与所引平均估计完全一致。

说明为何可在同一份 Maxwell 高斯上取平均。按[恒角平移](../localcost/magnet.md#恒角平移和标量积分)，$k=0$ 的键域乘一份均匀场联络后恰为 $k$ 的键域，保持 $W$ 及 Haar 测度。$W$ 在两份域上均遍历
$$
            W\text{ 实恰当},\qquad
                 \|W\|_\infty\le C_0\ell^{11/2}.
$$
这里取实面时包含星号约定。因为 $g X$ 处在主支小角内，闭性在实数上成立，去均值给恰当面。反向每个恰当增量都可由实键位移实现。曲率映射为紧群同态，Haar 推前为像群 Haar。在这块实恰当面坐标上，任意平移把两份小片互送时，原键平移保持体积，故推前为同一常数乘 Lebesgue。纤维上的平坦部分允许任意值，因前面误差对它一致。

由[纯角能量的均值分解 (2)](../localcost/lift.md#结论)，除去 $V|B_n|^2/(2c_e^2)$ 后，两域的确定二次项均为 $\|\Pi_h W\|_2^2/2$。为得到 $I(k)$ 和 $I(0)$ 的比值，在以上中心对称凸域的同一归一高斯中取期望。对任一方，[回路误差的指数界 (1)](../localcost/average.md#结论)给
$$
       \left|\log E\exp[-n^3(\mathcal D_p(A)
                              -\mathcal D_p^0(\theta))]\right|
                                                \le C n^3 g^2 .
$$
下界可用 Cauchy 及反号上界。此法利用中心化面平均，使逐表的三半次误差降到二次。

## 常量场的时间积分

用 (3)–(4) 及[终点积分 (2)](hotatom.md#结论)，由于 $\mathcal D_p^0(0)=0$，得
$$
       -\frac1V\log\frac{I(k)}{I(0)}
         =\frac{|B_n|^2}{2c_e^2}
                +a^{-3}\mathcal D_p^0(a^2 B_n)
                     +O(r^{-8/3}L^C)+o_n(1).
$$
用到 $a^{-3}g^2=e^2 a^{-2}=O(r^{-8/3})$。对固定 $\nu$，长度和在 $B_n\to B$ 下连续。再令 $N\to\infty$，按[常场系数的闭桥极限](../localcost/gaussian.md#常场的系数)，取时间 $u=a^2 l/(3\nu^2)$。回返格的偶长度和给
$$
           a^{-3}\mathcal D_p^0(a^2 B)
                       \to\mathcal D_{t+g^2/a^2}(B).
$$
其中 $p_l$ 在该正时间趋于 $e^{-(t+g^2/a^2)u/2}$，且 $0\le p_l\le1$，故仍可用原来两端的可积支配。

最后，在 (1) 用 $1-e^{-v}\le v$ 及闭桥面积的二阶矩得
$$
     |\mathcal D_{t+g^2/a^2}(B)-\mathcal D_t(B)|
         \le C g^2a^{-2}\int_0^\infty u^{-3/2}
                            \min\{1,u^2|B|^2\}\,du
         \le C' a^{-1}|B|^{1/2}=O(r^{-7/3}).
$$
所以此正质量只用于处理软钉的近零模和绕圈尾。证得 (2)。
