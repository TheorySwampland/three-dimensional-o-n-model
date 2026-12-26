# 极点实场下空轴的高空间模式

**研究推导，待复核。** 用[层与空间](layer.md#层和空间)的三维最近邻球面设定，固定有限 $N\ge3$，偶周期磁化率端点的周期热力学极限，W、可积二荷纪录及共同子列。取一张原图按 $e^{h\cdot M}$ 倾斜归一，记为 $\mu_h$，其中 $|\eta h|\le L$。取一根垂直于 $h$ 的轴，在这根轴上写 $Y$ 表单层的实列，$Y'$ 是独立同律列。$F$ 按[小胞投影](cell.md#低空间模式与一层内部的符号簇)取相对胞径 $\delta$，$D=I-F$。

## 参考律的高阶矩

取
$$
        s\downarrow0,\qquad s\ge\tau=\eta^2,\qquad \delta=s^\theta ,
$$
$\theta>0$ 固定且充分小。存在 $c>0$，对 $p$ 为不小于 $1/s$ 的最小偶数有
$$
 \boxed{\qquad
          \|s\langle DY,DY'\rangle\|_{L^p(\mu_h\otimes\mu_h)}
                                          \lesssim_L s^c .
      \qquad}                                                      \tag{1}
$$
这里可以把 $1/s$ 换成其任意固定正倍数，常数随之改变。

因此取独立层 $i,j$，各有自己的 $h_i,h_j$，其空轴可不同。对任意空间收缩 $L_{ij}$，不要求逐项非负，有
$$
         \|s\langle D Y_i,L_{ij}Y_j\rangle\|_p
          +\|s\langle D Y_i,L_{ij}F Y_j\rangle\|_p
                                       \lesssim_L s^{c/2}.          \tag{2}
$$
事实上两个读数的 $p$ 阶矩分别是两层的 $p$ 阶矩张量经 $\|L_{ij}\|\le1$ 收缩。第一层的张量范数平方由 (1) 控制，第二层由[同轴场的中心重叠 (2)](../largefield/center.md#同一图或两份独立图上的重叠)及[原场二点平方和](strong.md#两次正分解)给出 $\|s\langle Y_j,Y'_j\rangle\|_p\lesssim1$。在第二层加入 $F$ 只会缩小范数，得到 (2)。

## 一张表的几何界

在 $Y'$ 的该轴上按[独立层的开边](../onset/tail.md#一张表上的例外)抽内部 FK 簇，令 $w_C=\sqrt s\,|Y'|\mathbf1_C$，$a_C=v^\top w_C$。给定这些资料后有 $\sqrt s\,Y'=\sum_C\sigma_C w_C$，$\sigma_C$ 独立公平。对非负列 $g$ 写 $\kappa_g^2=g^{\mathsf T}K g$，取
$$
          B_g=s\sum_C \log\cosh(g^{\mathsf T}w_C/(s\kappa_g)).
$$
$g=0$ 时约定为零。非负窗的次高斯性及[实场与零场的核比较](strong.md#一张有限图上的比较)给
$$
        \mathbb E e^{B_g/s}
                =\mathbb E_{\mu_h} e^{\langle g,Y'\rangle/(\sqrt s\,\kappa_g)}
                     \le e^{C_L/s}.
$$
记 $U_*$ 为可逐次增大的随机数，要求对每个固定 $A<\infty$ 均有 $\|U_*\|_{A/s}\lesssim_{A,L}1$，故允许取固定正幂。按[盒覆盖](../duplicate/shell.md#盒质量与算子范数)令 $B$ 为边长 $O(tR)$ 的盒，$t$ 取二进档，$v_B=v\mathbf1_B$。整窗列及所有 $v_B$ 同时满足
$$
             B_v\le U_*,\qquad B_{v_B}\le U_* t^{-\xi}
$$
其中 $0<\xi$ 固定且 $2\rho+2\xi<3$。确实每个单项由上式有全部 $A/s$ 阶界。对 $O(t^{-3})$ 个盒及所有档，把乘 $t^\xi$ 后的 $A/s$ 次幂求和即可。

写 $\omega=3-\rho/2-\xi,\ A_{BC}=v_B^{\mathsf T}w_C$。用 $\kappa_{v_B}\lesssim t^{3-\rho/2}$ 及 $\log\cosh x\gtrsim\min(|x|,x^2)$，如[盒质量 (3)](../onset/tail.md#一张表上的例外)，有
$$
 \begin{aligned}
        &\sum_{a_C\ge s}a_C+s^{-1}\sum_{a_C<s}a_C^2\le U_* ,\\
        &\sum_C A_{BC}^2\le U_* t^{2\omega},\qquad
          \sum_C b_C A_{BC}\le U_* t^\omega\quad
               (0\le b_C\le1,\ s\sum_C b_C^2\le U_*) .
 \end{aligned}                                                     \tag{3}
$$
末项例如先将 $A_{BC}\ge s\kappa_{v_B}$ 的列合计，余下的列用 Cauchy。

## 两种列的二次型

记 $W$ 是 $a_C<s$ 的列 $w_C$ 拼成的阵，$T$ 是 $\mu_h$ 在所选轴上的二点。对非负列 $g$ 记
$$
         \ell(g)=K(g,g)+K(Fg,Fg),\qquad
          H(g)=T(Dg,Dg)+s^\alpha\ell(g)
$$
其中 $\alpha>0$ 稍后选。对 $a_C\ge s$ 的任意一部分列之和 $g$，有 $H(g)\le U_* s^c$。另有逐项非负且半正定的矩阵 $\Gamma$，只读去符号的表，满足
$$
       H(W z)\le z^\top\Gamma z\quad(z\ge0),\qquad
       \|\Gamma\|_{\rm op}\le U_* s^{1+c},\qquad
       \operatorname{tr}\Gamma\le U_* s^c .                        \tag{4}
$$
各处 $c>0$ 可以按需缩小。

给出应用[小簇两张矩阵](../duplicate/shell.md)的细节。无论 $g$ 是上面的大簇和还是 $g=W z/\sqrt s$、$z\ge0,\|z\|=1$，都有
$$
         v^\top g\le U_*,\qquad
          \sum_{d_{ij}\le tR}v_i g_i v_j g_j\le U_* t^\omega .
$$
大簇数至多 $U_*/s$，故 (3) 给各盒质量上界 $U_*t^\omega$，再乘总质量。小簇用 $b_C=a_C/s$ 于小簇，在其余簇取零。由 (3) 得 $\sum_{a_C<s} A_{BC} a_C\le U_* s t^\omega$，仍是所引矩阵式 (3) 的行和证明。
这两个条件正是该文 (4)。故其 (5)、[亏损内区上界与边界步骤 (7)–(8)](../duplicate/shell.md#两枚真点的零场亏损)逐表适用。它们只用这些质量条件及原图确定的核界。于是 $\ell(g)\lesssim U_*$，而 $T(Dg,Dg)\lesssim U_*\delta^{c_1}$，$c_1>0$ 固定。对小簇取该文[末节的构造](../duplicate/shell.md#构造上界)中 $\Lambda+s^\alpha\Lambda_0$ 作 $\Gamma$，满足 (4) 的前两式。

迹的计算要改用 (3)。各尺度盒阵 $U_t=\sum_B v_B v_B^{\mathsf T}$ 满足
$$
       \operatorname{tr}(W^{\mathsf T}U_t W)
                     \le U_*\min\{s,t^{2\omega-3}\}.
$$
第一项由每列的质量平方，第二项是 (3) 乘盒数。对 $FW$ 同样成立，因为大档只扩大常数倍，小档 $t<\delta$ 时按 $v_i^2$ 摊平付 $(t/\delta)^3$ 乘 $\delta$ 档的界。按权 $t^{-\rho}$ 合计，因 $2\omega-3>\rho$，费用至多 $U_* s^{1-\rho/(2\omega-3)}$。故 $\operatorname{tr}\Lambda_0$ 也有此界。$\operatorname{tr}\Lambda$ 在所引构造中最多多付 $C\delta^{-c_1}$，用该处对亏损逐列的上界即可。取 $\theta$ 充分小，得到 (4) 的迹界。这里没有从整图 FK 合并内部簇。

## 矩与符号

对任意 $g\ge0$，$k=p$，有
$$
      \mathbb E_{\mu_h}\langle Y,Dg\rangle^{2k}
                    \le (2k)!\left(C_L H(g)/k\right)^k .           \tag{5}
$$
取 $\alpha=1/100,\ \theta\le1/100$。当 $\ell(g)>0$ 时，对 $Y_{Fg},Y_g$ 同除以 $\sqrt{\ell(g)}$。两者方差有界，首根四阶亏损的四次根至多为 $e=C_L\eta\delta^{-3}$，见[小胞换窗](aggregate.md#一个非负列的有号偏差)。在[反正切估计 (1)](../onset/arctan.md#有号实场)中取该文的 $\epsilon=1/6$，对两根用相反的参数，绝对值为
$$
            \sqrt{k\ell(g)/H(g)}
                     \lesssim s^{-1/2-\alpha/2}\le C e^{-7/6}
$$
其中最后一项是参数 $e$ 的幂。因 $e^{1/12}\lesssim s^\alpha$，两种符号的对数矩母函数上界都是 $C_L k$。取 $\cosh$ 的 $2k$ 次项即得 (5)。零列直接略去。

对大簇按其符号分正负两列 $g$，每列由 (5) 得
$$
     \|\sqrt s\,\langle Y,Dg\rangle\|_{L^{2k}(\mu_h)}
                              \lesssim_L \sqrt{U_*s^c}.
$$
$g$ 可以先在第二层读完。对小簇给定第二层的去符号资料及内部开边。将 (4)–(5) 用于[非负极化 (4)](aggregate.md#从正组合恢复全部平方)，得
$$
     \left\|\sum_{a_C<s}\langle Y,Dw_C\rangle^2\right\|_{L^k(\mu_h)}
                    \lesssim_L \operatorname{tr}\Gamma
                              + k\|\Gamma\|_{\rm op}
                    \lesssim_L U_* s^c .
$$
因此再读独立的公平簇号，按符号的次高斯矩界，$\sqrt s\sum_{a_C<s}\sigma_C\langle Y,Dw_C\rangle$ 的条件 $2k$ 阶矩范数至多 $C_L\sqrt{sk U_*s^c}$。最后把 $U_*$ 的高阶矩代入，合计各部分即得 (1)，缩小 $c$ 即可。
