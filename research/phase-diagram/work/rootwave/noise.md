# 随机正交场生成任意符号的二次扰动

研究推导，待复核。$N\ge4$，三维最近邻，实偏移 $\mu$ 在 $(0,\infty)$ 的内紧段，实场 $H X$，$H\ge0$，同[正交实场](spare.md)。沿用该文 $u_i$。本页把含任意符号二次扰动的体压强在一阶精度上，换为只有正交实场和单点罚项的对数配分平均。后者仍享有同面复场的 Lee–Yang 性质，虽前者未必如此。

## 有限周期盒和误差

体积记 $V$。取正交补上的坐标读数 $U_\alpha$，指标 $\alpha$ 同时指定格点与坐标。令
$$
                B=\sum_{r} c_r U_{\alpha_r} U_{\gamma_r}
$$
为任意系数有界的表，每个格点只出现在有界多个项内。允许同点、不同分量，允许两个指标相同。取小参数 $\delta>0$，把 $\delta B$ 加入配分的指数中，所得配分记 $Z_{\rm true}$。

给每一项独立取公平符号 $\varepsilon_r=\pm1$。取
$$
 \begin{aligned}
    L_r&=\sqrt{|c_r|}\,(U_{\alpha_r}+
                                      \operatorname{sgn}(c_r) U_{\gamma_r}),\\
    D&=\tfrac12\sum_r |c_r|(U_{\alpha_r}^2+U_{\gamma_r}^2),\\
    Z_\varepsilon&= Z\left[\sqrt\delta\sum_r\varepsilon_r L_r
                                              -\delta D\right],
 \end{aligned}
$$
方括号表示在原作用上添加的指数。则
$$
 \boxed{\qquad
  \limsup \frac1V\big|\log Z_{\rm true}-
                             \mathbb E\log Z_\varepsilon\big|
                              \le C\delta^{3/2}.
      \qquad}                                                       \tag{1}
$$
极限先送时间周期再送横截面，均可用上极限。常数在 $H$ 的有界区间上一致。误差的阶数允许把各个 $\delta c_r$ 取到与同面场同阶。未假定这些系数保持铁磁性。

事实上 $\frac12\sum L_r^2-D=B$，独立平均乘子将每项换为 $\cosh(\sqrt\delta L_r)$，其对数与 $\delta L_r^2/2$ 相差至多 $C\delta^2$。由平面角积分后的正边缘，
$$
           |\log Z_{\rm true}-\log\mathbb E Z_\varepsilon|
                                \le C V\delta^2 .
$$
主要是换对数和期望的次序。

## 逐项平均

每项独立地以概率 $t$ 使用平均后的乘子，以概率 $1-t$ 使用原符号乘子。设 $F(t)$ 为这种混合下对数配分的期望。$F(0)=\mathbb E\log Z_\varepsilon,\ F(1)=\log\mathbb E Z_\varepsilon$。微分给各项单独改成平均乘子的增量之和，余项仍按参数 $t$ 的独立律。

对一项 $r$，条件于余下的乘子，删掉第 $r$ 个乘子后的正边缘记为 $\nu$，始终保留 $-\delta D$。设
$$
       A=\nu(\cosh(\sqrt\delta L_r)),\qquad
       B'=\nu(\sinh(\sqrt\delta L_r)).
$$
则该项增量为
$$
       \log A-\tfrac12(\log(A+B')+\log(A-B'))
          =-\tfrac12\log(1-(B'/A)^2)
          \le C\delta\left[\nu(L_r)^2+\delta^2\right].
$$
将第 $r$ 项也按原混合律装回。因它的乘子逐点在 $e^{\pm C\sqrt\delta}$ 之间，每个坐标均值至多变 $C\sqrt\delta$。故上式可以换成
$$
               C\delta\left[
                    \langle U_{\alpha_r}\rangle^2+
                    \langle U_{\gamma_r}\rangle^2+\delta\right],
$$
其中右边在恢复后**同一份**完整混合配置上读数。求和之后每个格点至多计入有界次。所有未平均的项合为逐点大小 $C\sqrt\delta$ 的正交实场，已平均的乘子和单点罚项只带绝对值至多 $C V\delta$ 的总指数。由[空间平均界 (2)](spare.md#结论)及每个坐标绝对值至多一，得
$$
                  \limsup\sup_{0\le t\le1} V^{-1}F'(t)
                                  \le C\delta^{3/2}.
$$
该文的有限盒证明用同一个齐次场配分作上界，故在混合配置及参数 $t$ 上一致。对 $t$ 积分即证 (1)。

## 保留下来的复域

固定实表 $B$ 与各个符号后，令
$$
            p_\varepsilon(\mu,H)= V^{-1}\log Z_\varepsilon .
$$
$0<H\le1$ 时，$\mu$ 可在半径 $cH$ 的复圆盘内变化，并可同时将 $H$ 在半径 $cH$ 的复圆盘内变化。对数按实中心的实值选支。确实[带偏移的延拓 (1)](biased.md#联合复域与柱隙)仍成立，因三条边上新增的正交实场与负半定单点项都由[定向作用 (2)](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)允许。右边大场估计也允许有统一界的此类项。具体地，把它们加入单点因子，在大实部时归一化的单点积分与原积分的比在实点附近由端点展开一致有界且离零，固定次多项式插入同样成立。若仅用上述小圆盘，延拓矩形上的虚部有统一上界，直接在实正场极限集中在 $X=1$ 即可。各点同面两种荷均值实部严格正的结论不变。

给出接触面上所需的一致导数界。实中心 $H>0$ 的有限盒压力关于 $\log H$ 凸，因角展开各项系数非负。故
$$
          0\le H\,\partial_H p_\varepsilon(\mu,H)
               \le\frac{p_\varepsilon(\mu,2H)-p_\varepsilon(\mu,H)}
                           {\log 2}.
$$
由[正交实场界 (2)](spare.md#结论)和 $\delta D$ 逐点有界，右边至多 $C(H+\delta)+o_V(1)$。无正交扰动时用时间反射、两种荷源的异号超模得到同面场导数至多一，见[同面偏移](biased.md#复偏移的延拓)。对固定 $\delta$，误差 $o_V(1)$ 在 $H\in[0,2]$ 和实偏移紧段上一致，因上界只涉及齐次实场配分，且这些压强在所需实参数上局部一致收敛。也可先取固定横截面送时间周期，按正自伴转移的首值及范数上下界，此时已可用 (1) 的固定柱版本，此处指[正交实场的一致界](spare.md#结论)。

在上节复圆盘中缩小常数，由正实部及 Schwarz 引理，
$$
    |\partial_H p_\varepsilon(z,W)|
                 \le C\big(1+\delta/H+o_V(1)/H\big),
$$
故对 $\mu$ 再求二阶导至多在右侧乘 $C/H^2$。对固定实数 $s>0$，在 $H=\delta s$ 处有
$$
       \limsup\sup_\varepsilon
         \sup_{|z-\mu|+|W-\delta s|\le c\delta s}
                |\partial_\mu^2 p_\varepsilon(z,W)|
                      \le C_s/\delta .                              \tag{2}
$$
确实，先在 $H=1$ 由复域内对数实部的一致上界和实中心的下界用 Cauchy，再将刚才的三阶导估计从 $1$ 积至 $\delta s$，最后移动到附近复场 $W$。实中心下界由只保留平面零次项、正交补实作用有界得到。以上常数在 $s$ 的正内紧段一致。

注意 (2) 用在**取随机场平均之前**。没有让有符号的二次边在有限盒上直接满足无零点结论。
