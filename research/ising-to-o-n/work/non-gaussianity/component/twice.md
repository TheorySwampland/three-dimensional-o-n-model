# 两次消去行方程的线性项

**研究推导，待复核。** 设 $\alpha<2/3$ 固定，$N\to\infty$，
$$
                           1\le R\le N^\alpha .
$$
取[全格临界 Gram 涨落](radial.md)的 $\beta_*$ 或 $\beta_{\rm ord}$ 及相应的态。以固定实光滑紧支窗按 $R^{-5/2}f(i/R)$ 取样，$F$ 为有限个 Gram 读数的有界 $C^1$ 函数且导数有界，或为一个线性读数。则
$$
            \boxed{\quad \mathbb E D(f,h)F=L^F(f,h)+o(1).\quad}       \tag{1}
$$
$L^F$ 是[投影公式](window.md)的主项。特别全部 Gram 协方差有趋零的绝对误差，有限表有相应的高斯极限。若还有 $R\to\infty$，则[磁窗的四点及概率律首项](coefficient.md#结论)在此范围内成立。这里仍不能固定分量数后取标度极限。

按[一次消项 (6)](contact.md#结果)，只须处理 $N^{1/2}\le R\le N^\alpha$，$1/2<\alpha<2/3$。沿用[连续中心化](ladder.md)的全部记号，$A=R\log(2N)$。以下 $d_0$ 是[能量系数](contact.md)，故
$$
                   |1-\delta-d_0|\lesssim_* A^{-0.75}.              \tag{2}
$$

## 两份点窗以后

写 $T_1=(D(x,u)F^\circ)^\circ,\ T_2=(D(y,v)T_1)^\circ$。先证
$$
 \left|\theta_2(y)-z_2(y)-\epsilon d_0 V_1(y,v)\right|
        \lesssim_* A^{-1.44}+A^{-1}[1]_x(y),                        \tag{3}
$$
其中 $[1]_x$ 为[位置界](profile.md#在另一个中心读出)中的旧窗上界，可以依赖 $x,u$，对以后任取的 $y,v$ **使用同一个上界**。

展开[行方程 (2)](ladder.md#通用行方程)中 $E_2$，在第 $i$ 行用列窗 $w$。非线性项按[三份点窗 (5)](ladder.md#三份点窗)及 $M_2\lesssim_* A^{-0.33}$ 展开，有
$$
    \theta_3^{(i,w)}(i)=z^{yv}_i V_1(i,w)
       +z^{xu}_i\,\mathbb E[D(i,w)D(y,v) F^\circ]+\mathcal R_i(w),
$$
其中
$$
   |\mathcal R_i(w)|\lesssim_*
                 A^{-1.08}+A^{-0.9}[3/2]_{x,y}(i).
$$
第二个系数至多 $M_1$。第一项与微分新点窗 $(y,v)$ 的一次项正好合成
$\epsilon E^{y,v}(V_1)$，见[插入位置的系数 (6)](profile.md#在插入位置计算系数)。旧点窗 $(x,u)$ 的微分在[点窗表 (4)](ladder.md#通用行方程)可取 $m\le M_0,\ m'\le M_1$。因此
$$
           E_2=\epsilon E^{y,v}(V_1)+J_2
$$
且 $J_2$ 的两表可取
$$
 \begin{aligned}
     e&\lesssim_* A^{-1.83}+A^{-1.65}[3/2]_{x,y}
          +A^{-1.025}[5/2]_x+A^{-1.5}[5/2]_y,\\
     h&\lesssim_* \rho A^{-2}+A^{-1}[5/2]_x.
 \end{aligned}                                                       \tag{4}
$$
这里 $V_2/N$ 已有 $O_*(A^{-1.83})$ 界。$[5/2]_x$ 可统一取 $\omega^{xu}+|z^{xu}|$ 的常数倍。末项的 $A^{-1}$ 来自 $\rho\sqrt A M_0$。

取 $H=A^{0.72}$，则 $H^{-2}=A^{-1.44}$。按[局部逆卷积 (1)–(2)](profile.md#在另一个中心读出)，
$$
             |\mathcal D_H(J_2)|\lesssim_* A^{-1.44}
                                     + A^{-1}[3/2]_x.
$$
确实来自两窗的 $A^{-1.65}[3/2]$ 及新窗的 $A^{-1.5}[5/2]$，在作用后直接用总上界即可。对于含 $E^{y,v}(V_1)$ 的项，在 $y$ 处减去 $\epsilon d_0 V_1(y,v)$，误差至多
$$
         O_*\big(\epsilon(D_1+(\rho+H^{-2}+A^{-4})M_1)\big)
                                        \lesssim_* A^{-1.5}.
$$
这里及下文若 $D_j$ 太小，在[系数估计 (6)](profile.md#在插入位置计算系数)中用 $D_j+A^{-4}M_j$。在所有位置上，对该项不减主项的上界是 $O_*(\epsilon M_1)[3/2]_y$。

最后，$z_2$ 的上界为 $O_*(A^{-2}+A^{-0.375}[5/2]_x)$。故[原二点修正 (4)](profile.md#原二点的误差)至多付
$$
       O_*\big(\rho H A^{-1.44}+\rho A^{-0.375}
                                         +\rho A^{-1}+\rho\epsilon M_1\big).
$$
所有指数都够用。这一步先保留 $\epsilon M_1$ 乘的位置界，避免按其一致上界多付 $H$。由此得到 (3)。

## 一份点窗以后

现在证明
$$
           |\theta_1(x)-\epsilon d_0 V_0(x,u)|
                                        \lesssim_* A^{-1.75}.        \tag{5}
$$
在 $E_1$ 用 (3)，将 $\epsilon d_0 V_1$ 乘 $-\epsilon$，与
$(1-\delta)V_1/N$ 相加。由 (2) 剩余至多 $O_*(A^{-2.25} M_1)$。此时
$$
      z_2(i)=z_i^{xu} V_0(i,w)+O_*(A^{-2})
$$
对应的第二份点窗是 $(i,w)$。故 $- \epsilon z_2$ 的第一项与微分 $(x,u)$ 的一次项合成 $\epsilon E^{x,u}(V_0)$。微分二次项的系数是
$\mathbb E[D(i,w)D(i,d) F^\circ]$，其中 $d$ 是 $u$ 或单点，其绝对值至多 $M_1$。所以写
$$
        E_1=\epsilon E^{x,u}(V_0)+J_1,
$$
$J_1$ 可用
$$
 \begin{aligned}
      e&\lesssim_* A^{-2.19}+A^{-1.75}[1]_x+A^{-1.775}[5/2]_x,\\
      h&\lesssim_* \rho A^{-2}.
 \end{aligned}
$$
这是 (3) 中系数 $A^{-1}$ 的位置界真正起作用之处。新窗已在取 $E_1$ 的每行与该行位置一同移动，而 $[1]_x$ 仍满足同一局部平均估计。

取 $H=A^{0.875}$，终值付 $O_*(A^{-1.75})$。一致源的费用指数为 $2.19-0.875/2=1.7525$，两个位置项在 $e$ 表中只付常数。因此 $\|\mathcal D_H(J_1)\|_\infty\lesssim_* A^{-1.75}$。用[系数估计 (6)](profile.md#在插入位置计算系数)，
$$
 \begin{aligned}
    \epsilon|\mathcal D_H(E^{x,u}(V_0))(x)-d_0 V_0(x,u)|
                    &\lesssim_* A^{-1.875},\\
    \epsilon|\mathcal D_H(E^{x,u}(V_0))|
                    &\lesssim_* A^{-1.125}[3/2]_x .
 \end{aligned}
$$
$z_1=O_*(A^{-2})$。按[原二点修正 (4)](profile.md#原二点的误差)再付 $O_*(\rho H A^{-1.75}+\rho A^{-1.125})$，即得 (5)。

## 回到平滑窗

在 $E_0$ 中再用一次 (2) 和 (5)。由[平滑窗微分 (3)](ladder.md#通用行方程)，可取
$$
         e\lesssim_* \epsilon A^{-1.75}
                       +A^{-2.25}M_0+\epsilon A^{-5/2},
             \qquad h\lesssim_* \rho A^{-2}.
$$
由于 $\alpha<2/3$，有固定 $\eta>0$ 使 $\epsilon\le A^{-0.75-\eta}$，所以 $e=O(A^{-5/2-\eta'})$ 对某个 $\eta'>0$ 成立。这里的固定余量吸收了所有对数幂。

取 $H=A$。按[对角测试和单行积分 (3)](window.md#只加热一行)在 $U_0$ 的方程中用 $h_*=h+C\rho\|\theta_0\|_\infty$，且 $\|\theta_0\|_\infty\lesssim\|a\|_\infty+R^{-2}$。此时列的一次范数允许至 $\sqrt A$。因 $\rho A=o(1)$，
$$
      \|a\|_\infty\lesssim A^{-2},\qquad
        \sup_{i,v}|U_0(i,v)|\lesssim A^{-1/2}.
$$
确实 $\rho A R^{-2}=o(A^{-2})$，$A^{5/2}\rho R^{-2}=o(A^{-1/2})$。终值用的是 $U_0$ 双线性界的绝对常数，无对数损失。一枚平滑窗除以固定常数是许可窗，另一枚一次范数至多 $C\sqrt R$。故 $U_0$ 在这对窗上的值为 $O(\sqrt{R/A})=o(1)$。再用 $b_0/b\to1$ 即得 (1)。高斯分部积分及单窗变差展开如[原来的末段](window.md#以原行响应控制收缩)。
