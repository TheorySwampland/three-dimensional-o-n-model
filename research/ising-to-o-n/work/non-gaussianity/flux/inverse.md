# 固定剂量的剩余熵至少支付亏损的倒数

**研究推导，待复核。** 将[高谱门槛](threshold.md)用在允许的最小时间，再用预测的单调性或[补偿后的微分不等式](subtract.md#回到实际高谱)送到固定时间。先给一个不要求三阶补偿可用的格距下界。

## 预报信号的总能量

沿用三维最近邻零场球面，$N=3,4$，在 $\beta_*$ 取偶周期热力学极限，$1<\rho<3/2$ 的二荷纪录和[振幅试验的初值](innovation.md#试验和结论)。取实心盒，$Y_*=R^3 b_R^2$，$Q=q/\sqrt{Y_*}$，$Y_t=tQ+W_t$。以 $D$ 表磁四阶亏损，含两块维数的乘积。记 $m_t=\mathbb E[Q\mid Y_t]$，$f(t)$ 为 $Y_t$ 对同协方差高斯的相对熵。

有 $D>0$，并在 $D$ 充分小时
$$
       t_D=4C_0 D(1+\log(8/D)),\qquad
       \boxed{\qquad
          \mathbb E|m_{t_D}|^2\ge c/D,\qquad
          f(t)\ge c_t/D-C_t\quad(t>0\text{ 固定}).
         \qquad}                                                   \tag{1}
$$
确实由[熵的下界 (6)](threshold.md#与同协方差高斯的熵)，若 $D=0$，任意小的正剂量都有发散的下界，与固定格距连续性矛盾。取该处 $a=t_D/2$。因 $D$ 充分小时 $\log(1/t_D)\gtrsim\log(8/D)$，有 $f(t_D)\gtrsim\log(8/D)$。另一方面
$$
         2f'(s)=\mathbb E|m_s-H_s Y_s|^2
                    \le \mathbb E|m_s|^2\le\mathbb E|m_{t_D}|^2
                                    \qquad(0\le s\le t_D),
$$
其中 $A=\operatorname{Cov} Q,\ H_s=A(I+sA)^{-1}$。用到了线性预测正交及后验均值为鞅。积分即得第一式。再用 $f''\ge-2\|A\|_{\rm op} f'$，故在 $t_D$ 处导数至少为 $e^{-2\|A\|_{\rm op}t_D}f(t_D)/t_D$。对 $t_D\le t/2$ 在 $[t/2,t]$ 上积分，得第二式，其余 $D$ 由常数吸收。

## 只在短剂量推极端边界

总有 $D\gtrsim b_R^2$，因 $\mathbb E|m_{t_D}|^2\le\operatorname{tr} A\lesssim b_R^{-2}$。若有[极端边界下降](propagate.md#结论) $\epsilon_l\le C l^{-\alpha}$，$0<\alpha<1/2$，还可得
$$
       \boxed{\qquad
             D\ \gtrsim_\alpha\
                    b_R^2 R^{2\alpha}(\log(2R))^{-4\alpha/3}.
          \qquad}                                                  \tag{2}
$$
例如 $u=\limsup_j j^{-1}\log_2(2^{3j}b_{2^j})<2$ 时，可用任意 $\alpha<(2-u)/2$。

只需考虑 $D$ 充分小，此时 $t_D\lesssim D\log(2R)$，由刚证的粗下界及 $b_R\gtrsim R^{-\rho}$。在[重放极端后验](propagate.md#同时停止极端后验)中所有剂量都取 $t_D$。该处的两项费用分别有显式上界
$$
           C_K t_D l^{3-4\alpha}/Y_*,\qquad
           C_K t_D l^{3-3\alpha}/Y_* .
$$
第一项是创新二次变差，第二项是漂移积分。故同一证明可取半径
$$
             d=\left\lfloor\min\left(
                  R,\ (cY_* /(t_D\log(2R)))^{1/(3-2\alpha)}
                                        \right)\right\rfloor .
$$
这里 $c$ 固定充分小。原始极端均值及格条件给报告后的真实单点均值绝对值至多 $C d^{-\alpha}$，只除去预定的任意负幂小概率。对该例外直接用 $|q_i|\le1$，故
$\mathbb E|m_{t_D}|^2\lesssim d^{-2\alpha}/b_R^2$。
由 (1) 得 $D\gtrsim d^{2\alpha} b_R^2$。若 $d=R$ 已足够，否则
$$
          D\gtrsim b_R^2
           \left(\frac{R^3 b_R^2}{D\log^2(2R)}\right)^{2\alpha/(3-2\alpha)}.
$$
整理即得 (2)。该式仍允许亏损随格距消失。

## 去掉局部费用

若 $1<\rho<9/8$，取 $T=\operatorname{cum}_3 Q$ 和
$$
                       F(t)=f(t)-t^3\|T\|_{\rm HS}^2/12 .
$$
则每个固定 $t>0$ 有
$$
               \boxed{\qquad F(t)\ge c_t/D-C_t .\qquad}            \tag{3}
$$
由[去三阶熵 (1)](subtract.md#结论)同样有 $F(t_D)\gtrsim\log(8/D)$。由该文 (4)、(5)，有非负函数 $e$ 使
$$
                2F'(s)=e(s)+O_t(s^3),\qquad
                e'(s)\ge-C_t(1+e(s)).
$$
故 $1+e(t_D)\gtrsim_t 1/D$。取 $D$ 充分小，可使 $t_D\le t/2$，再在 $[t/2,t]$ 上积分并用 $F(t/2)\ge-C_t$ 即得 (3)。其余 $D$ 同样吸收。

因而[补偿信号](local.md#一个投影检验)在任意固定正剂量的预测平方和也至少是 $c_t/D-C_t$。对[各胞独立边缘](entropy.md#结论)所允许的任一划分，跨胞互信息减去高斯的同项及三阶表的跨胞项亦有这个下界，允许另加一致的 $o(1)$。这里扣去的是同格距的真实初始表，无需给出消失量关于格距的速度。

## 在当列直接用荷比

其实无须 $u<2$。写 $g_R=\langle z_0\bar z_{Re_1}\rangle$，任取
$$
                 3/2<\sigma<3-\rho,\qquad
                       \alpha=(\rho+\sigma-2)/2\in(0,1/2).
$$
则同一列上有
$$
        \boxed{\qquad
             D\gtrsim_{\rho,\sigma}
                    \frac{b_R}{R^2 g_R}\,
                         (\log(2R))^{-4\alpha/3}.
           \qquad}                                                 \tag{4}
$$
该式用的是一次磁窗四阶亏损，不需要相邻温度选择或磁红外系数下界。

确实按[普通增长 (1)](../twoplane/regular.md#结论)在当列使用较大的纪录幂 $\sigma$，得 $g_j\lesssim (R/j)^\sigma g_R$。振幅仍用原幂 $\rho$，故[二荷盒平均](../slow/moment.md#三维端点)中的 $L_l$ 满足
$$
       L_l\lesssim 1+b_Rg_R R^{\rho+\sigma} l^{3-\rho-\sigma}
                  \lesssim b_Rg_R R^{\rho+\sigma} l^{3-\rho-\sigma}
                           \quad(1\le l\le R).
$$
第一项可吸收，因 $b_R R^\rho\gtrsim1$、$g_R R^\sigma\gtrsim1$。于是[对齐边界 (1)](../slow/boundary.md#对齐边界)给
$$
                 \epsilon_l\le K l^{-\alpha}/4,\qquad
                      K=C\sqrt{b_R g_R R^{\rho+\sigma}}\ge1
$$
于所需半径，非整倍数用对齐边界的嵌套。

说明允许 $K$ 随格距增长。按[极端重放](propagate.md#同时停止极端后验)，在所取门槛前大盒的整列均值、中心协方差行分别只付 $C K l^{3/2-\alpha}$ 和 $C K^2 l^{3/2-2\alpha}$。所以停止前的总二次变差至多 $C K^4 t_D l^{3-4\alpha}/Y_*$，漂移积分至多 $C K^3 t_D l^{3-3\alpha}/Y_*$。与门槛 $K l^{-\alpha}$ 比较，仍只须
$$
                  K^2 t_D\, d^{3-2\alpha}\log(2R)\le cY_*
                                                                    \tag{5}
$$
便能到半径 $d\le R$，例外概率可取任意预定的负幂。

取 $d=\lfloor R(\log(2R))^{-2/3}\rfloor$。若已有 $D\ge c' b_R^2 d^{2\alpha}/K^2$，则 (4) 成立。否则 $t_D\lesssim D\log(2R)$，故 (5) 左侧至多 $C c' b_R^2 d^3\log^2(2R)\le C c'Y_*$。取 $c'$ 足够小，可用 (5)。由 (1) 及 $\mathbb E|m_{t_D}|^2\lesssim K^2d^{-2\alpha}/b_R^2$ 仍得 $D\gtrsim b_R^2 d^{2\alpha}/K^2$，即 (4)。

## 亏损剂量上需保留的大空盒

在[完全分离回路](separated.md#结论)中还可把剂量与空盒半径联动。取 $p=\lceil\log(2R)\rceil$，$2C_0\delta\le a\le a_0$。总可取 $\alpha=0,K=1$，也可用 (1) 之后的对齐幂条件及固定 $K$，或用上一节由当列决定的 $\alpha,K$。只要求 $K\ge1$、$\epsilon_l\le K l^{-\alpha}/4$，在零幂版本直接用有界性。对满足
$$
          1\le d\le R/100,\qquad
               a K^2 d^{3-2\alpha}
                         \le c\,Y_*\,p^{-2-2\alpha}                 \tag{6}
$$
的任一整数，仍有
$$
             1+\int_0^a T_p(s,d)^{1/p}\,ds
                                \ge c_1\log\log(1/a) .             \tag{7}
$$
因此取 $a\asymp\delta$ 时，次数、位置距离及要求删去的报告量可一起变化。用 (4) 的参数，(6) 的第二式等价于
$$
               (d/R)^{3-2\alpha}
                      \le c'\frac{b_R}{R^2g_R\,a\,p^{2+2\alpha}} .
$$

具体地，[完全分离的证明](separated.md#对高概率事件所需的精度)在 $[0,a]$ 所需的极端预测事件，由 (5) 的同一计算改用 $aK^2 l^{3-2\alpha}\le c'Y_*/p^2$，失败概率仍小于 $e^{-100p^2}$。将各协方差同时乘 $a$，则该处 (6) 对这些矩阵仍成立，因主子阵界现在为 $C a K^2 d^{3-2\alpha}/Y_*$。故近点吸收的余量在取 $p$ 次根并除回 $a$ 后为 $O(1/a)$。在补报时仍用未放大的协方差判定 $e^{-20p^2}$ 的小值事件。该处 (9) 右端改为 $C C_{ij}^2/(pa)$，因逐档矩多出 $K$ 而 (6) 控制 $a K^2$ 乘相应体积幂。交叉总漂移系数至多 $Cp/a$，补报总时间至多 $a$，故最终乘数仍仅为 $e^{Cp}$。于是
$$
              (\mathbb E\|C_s\|_{\rm op}^p)^{1/p}
                       \le C\left(a^{-1}+T_p(s,d)^{1/p}\right)
                           \qquad(0\le s\le a).
$$
积分即得 (7)。零幂时小盒的一切条件估计只需逐点有界，直接用 $a d^3/Y_*\le c p^{-2}$。
