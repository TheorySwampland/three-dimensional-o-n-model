# 真截锥边缘的一枚质量窗有全列极限

**研究推导，待复核。** 取三维自由 XY 在 $\beta_\chi$ 的[非零全格距磁极限 W](../normalization.md)。用[截锥的质量传播上界](../action/radial.md)和[半径的解析向量](causal.md)，不要求外楔交与内截锥相等。若非共形，**实际全词截锥**在紧贴一次半径外侧的一枚指定单位向量上，向内的投影平方趋向严格正数。这里没有对质量频带作平均。

## 一枚窗

使用[一次对数半径坐标 (2)](causal.md#标量的一次坐标)，$\alpha=2\Delta-1,\ \nu=1-\alpha/2$。令 $J$ 为从该一次标量空间 $L^2(dx)$ 向全词重数空间的等距，$R$ 表示[真实内截锥的半径](../coboundary/order.md#只留下质量方向的压缩测度)，$R_1=e^x$ 为一次半径。取
$$
             h_Y(x)=\sqrt{2Y}\,e^{-Yx}\mathbf1_{\{x>0\}},
        \qquad \ell(Y)=\|\mathbf1_{[0,1)}(R)J h_Y\|^2,\qquad Y>0.
$$
等价地，在一次的 $r^{\alpha-1}dr$ 空间取 $\sqrt{2Y}\,r^{-Y-\alpha/2}\mathbf1_{\{r>1\}}$，再经[高斯上定义的酉对合](causal.md#标量的一次坐标)返回质量坐标。这是一枚只用二点决定的单位向量。$\ell(Y)$ 为它通过全词截锥所见的半径小于一的份额。

存在 $\ell_\infty\in[0,1]$ 满足
$$
       \boxed{\qquad
          \lim_{Y\to\infty}\ell(Y)=\ell_\infty,\qquad
          0\le\ell(Y)\le\ell_\infty+C/Y\quad(Y\ge1).
              \qquad}                                              \tag{1}
$$
而且
$$
       \boxed{\qquad
           \ell_\infty=0
                     \quad\Longleftrightarrow\quad
                    \text{全部磁矩共形}.
              \qquad}                                              \tag{2}
$$
因此只要在任意一列趋于无穷的 $Y$ 上此份额趋零即够。若非共形，则在所有充分大的 $Y$ 上有共同正下界。所用的窗可以按归一分布截至 $1<r<1+\epsilon$，$\epsilon>0$ 任意固定，误差按 $Y$ 指数下降。(1) 与从零极限推出共形也适用于把 $R$ 换成外楔交半径 $\widehat R$，该替换下未声称 (2) 的反向。

## 真截锥的解析向量

[有方向的嵌入 (3)–(5)](causal.md#有方向的嵌入)的证明只用正半径上的伸缩作用及对应的半径谱序。由[两份谱序 (1)](causal.md#三种半径)，同一证明可用于真实的 $R$。本页用 $u(z)$ 表**该半径**的解析向量，$P_+$ 表对应的正半径投影。写
$$
                 u_Y=u(iY),\qquad m(Y)=\|u_Y\|^2 .
$$
于是 $\ell(Y)=1-m(Y)$。事实上 $P_+Jh_Y$ 在 $x>0$ 恰为 $h_Y(x)u_Y$，因为在任意 $x_0>0$ 以左作光滑改变对 $x>x_0$ 没有影响。$R=1$ 无谱原子，由正半径的平移表示即知。$R=0$ 的部分包含在 $\ell(Y)$ 内。

关键的质量读数如下。令 $\psi=J[\chi_0(x)e^{-Yx}]$，$\chi_0(x)$ 在 $x>0$ 恒一，在 $x<-1$ 为零，取光滑过渡。则 $\psi\in\operatorname{Dom}\mathsf M^2$，并在正半径 $x=\log R>0$ 上有
$$
   (P_+\psi)(x)=e^{-Yx}u_Y,\qquad
   (P_+\mathsf M^2\psi)(x)
                =(\nu^2-(Y+1)^2)e^{-(Y+2)x}u_{Y+2}.                \tag{3}
$$
这里和[实际起始向量 (5)](pencil.md#用实际起始向量取得弱等式)完全相同，在一次坐标的右端截断再用质量平方图范数收敛即可。(3) 不用该文的精确速度。

## 两个单位的单向比较

对实光滑 $f$ 紧支在正半径内，由[质量相位 (5)](../action/radial.md#乘以径向相位)有
$$
       0\le\|\mathsf M f(R)\psi\|^2
         =\Re\langle\mathsf M^2\psi,f(R)^2\psi\rangle
                        +\langle\psi,C_f\psi\rangle,\qquad
                0\le C_f\le |f'|^2(R).                             \tag{4}
$$
说明右边的逐点界。对截到 $[0,K]$ 的半径 $D$ 有 $0\le C_D\le1$ 且 $C_D$ 与 $R$ 对易。对多项式 $q$，在 $\mathsf M$ 图域的二次形式上用左右乘 $D$ 之差两次，给 $C_{q(D)}=q'(D)^2 C_D$，见[局部相位的除差](../modular/pencil.md#局部相位的精确系数)，这一步不使用取等。取 $K$ 大于支撑上端，连同一阶导数一致逼近 $f$，由 $C_g\le\operatorname{Lip}(g)^2$ 及两函数联合二次项的 Cauchy 界可去掉逼近。于是 $C_f=f'(D)^2 C_D\le |f'|^2(R)$。同时有界 Lipschitz 乘子在图域连续，可由其相位的 Fourier 积分得到。在 $e^{it f(R)}$ 上二阶微分时 $\psi$ 本身属于质量平方域，故得到 (4) 的等式。

取 $f(e^x)=e^{(Y+1)x}\chi(x)$，$\chi$ 为实光滑非零函数，紧支在 $x>0$。代 (3) 到 (4)，得到
$$
   ((Y+1)^2-\nu^2)\Re\langle u_{Y+2},u_Y\rangle
         \le m(Y)\left((Y+1)^2+
                  \frac{\int|\chi'(x)|^2dx}{\int|\chi(x)|^2dx}\right).
$$
确实导数项给 $\int|\chi'+(Y+1)\chi|^2$，交叉项为零。将 $\chi(x)$ 换为 $\chi(x/L)$，$L\to\infty$。于是
$$
         m(Y+2)-m(Y)
             \le \frac{2\nu^2 m(Y)}{(Y+1)^2-\nu^2}
                            +\|u_{Y+2}-u_Y\|^2
             \le C/Y^2\qquad (Y\ge1).                              \tag{5}
$$
最后一步用上半平面解析收缩的 Cauchy 界 $\|u_Y'\|\le C/Y$。故任一余类上的 $m(Y+2j)$ 有极限，因为扣除可和的正向增量后可作单调比较。又由同一 Cauchy 界，长度二的区间上振幅趋零，所有余类有共同极限 $m_\infty$。求和得 $m_\infty\le m(Y)+C/Y$，证得 (1)。

## 用能量差的高频下界

若 $\ell_\infty=0$，则 $1-\|u(iY)\|^2\le C/Y$。由高度一上的 Poisson 公式及 Jensen，
$$
              \int_{\mathbb R}
                     P_{Y-1}(\tau)\,(1-\|u(\tau+i)\|^2)\,d\tau
                                                 \le C/Y .
$$
$Y\ge2$ 时在 $|\tau|\le Y$ 上核至少为 $c/Y$。所以
$$
              \int_{\mathbb R}(1-\|u(\tau+i)\|^2)\,d\tau<\infty .
$$
[质量导数比较 (7)](causal.md#质量差与零半径)给 $b(-\tau)\le1-\|u(\tau+i)\|^2$，取真实 $R$ 时是等式。由[整锥严格角差的高频下界 (1)](../coboundary/mellin.md#结论)得到共形。这个方向同样适用于 $\widehat R$。

反过来，若共形，则通常双锥的全词模流是[双锥到楔的共轭](../coboundary/radial.md#单位双锥到楔)，在一次空间上保持该空间且给一次模流。也可先将单腿实空间和全词实空间同时共形搬至楔，在楔上取一次投影，再将两空间搬回。因而每个双锥的真空实投影在一次向量上与一次投影相同。用过去尖不断退远的双锥递增穷尽截锥，投影等式保留。按[实空间正交分解](../modular/projection.md#从不等式到一次空间的不变性)有模流限制的等式。由[半侧模平移 (1)](../coboundary/order.md#半侧模平移)，$Q$ 在一次空间上就是 $Q_1$，从共同的 $p,Y$ 去掉横向部分得 $R J=J R_1$ 的谱交织。于是每个 $\ell(Y)$ 都为零。这就证明了 (2)。这里没有将外楔交本身识别为内部局部代数。
