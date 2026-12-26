# 四张正交平面足以控制自由盒固定中心

**研究推导，待复核。** 三维最近邻单位球面，固定有限整数 $N\ge5$ 和 $0<\beta<\infty$，假设 $m_*(\beta)=0$。用 $m=\lfloor N/2\rfloor$，单平面的体化学势增压记为 $g(t)$，$f(t)=2g(t)/t^2$。置
$$
       a_*=\frac{4\cdot31}{642},\qquad
       e_*=\frac52a_*-3a_*^2,\qquad
       B_*=\frac{4a_*+2e_*}3>0.50482 .
$$
则
$$
  \boxed{\qquad f(t)\le C_\nu\log^{-\nu}(2/t)
       \qquad\left(0<\nu<\frac{\log m}{\log(2/B_*)},\quad 0<t\le1\right).\qquad}       \tag{1}
$$
因此**每个 $N\ge8$ 在零磁化时，普通自由居中立方盒及有界长宽比的居中自由长方体，沿全部尺寸在原点的固定有限窗上收敛到唯一平移不变 Gibbs 态**。这一结论包括 $N=8,9$。$(1)$ 对 $5\le N\le7$ 仍未给出固定中心所需的 $\nu>1$。本页没有对任意外边界作假设或给出结论。

## 比较两张平面

取三维偶周期图，先令时间周期再令两横向周期趋于无穷，有限体积 $n$ 时记单平面增压为 $g_n$。取任意 $E<B_*$ 充分接近 $B_*$。下文取 $\delta>0$ 充分小，$b=t^\delta$，$I_b=[b/2,b]$。用[整条高斯枝](stream.md)的全部记号，特别是局部坐标中的两根布朗运动在转动时不动。取 $u=2^j t\le 1/2$，$j\ge0$ 为整数。固定 $t$ 后体积充分大时，任给 $\epsilon>0$，
$$
  \frac2{nb}\int_{I_b}
       [\nu_0 a_{s,u}-\nu_{\pi/2}a_{s,u}]\,ds
        \le \epsilon g_n(2u)+C_\epsilon t^E .                         \tag{2}
$$

具体地，转角的符号取 $\dot A=-A'$、$\dot C=-C'$，两根带撇坐标的速度为原来不带撇的坐标。写 $\psi=\arg C$，$Z_i/T_i=e^{\mathrm i(\eta_i-\psi)}$。对每个边端用[叶斜率](drift.md)的 $U_i,V_i$，有
$$
 \begin{aligned}
    -\partial_\theta a_{s,u}
       &=\sum_i U_i\left[\frac{\Re(A_i'\bar A_i)}{|A_i|^2}
                            +\frac{\Re(C'\bar C)}{R^2}\right]\\
       &\quad+s\sum_i\frac{U_i+V_i}{T_i}
          \Re\left[e^{\mathrm i(\psi-\eta_i)}
                              (A_i'\bar C+A_i\bar C')\right].
 \end{aligned}                                                       \tag{3}
$$
所有坐标取当前转角的值。对固定有限图，几乎必然转动过程中各处模长均非零，因为两根复向量共线的事件为零测集。实际表上的 $1/2\le T_i\le2$，$R,R'\le C\sqrt{\log(1/t)}$，所以 $0\le V_i\le U_i$。在角度上先沿每条轨道积分，再取平均。所需的可积性也由下述绝对值估计给出。

取 $\delta<0.001$，令 $J_i$ 为满足下列任一条件的事件，
$$
       U_i>t^{-\delta},\qquad |A_i|<t^{0.52},\qquad R<t^{0.52}.
$$
在 $J_i$ 上用[小模长与大计数的净流尾 (1)](../response/passage-angle.md#记号和估计)控制 (3) 的绝对值，除以 $n$ 后的全部费用至多
$$
       C\log^{-1/2}(1/t)g_n(2u)+C t^{0.52-2\delta}.
$$
这里末行的 $s\sqrt{\log(1/t)}$ 有界。其余位置在给定记录 $\mathcal R_s$ 后求均值，$J_i$ 本身可从该记录判定。第一行的角词是原点或中央的相位差，故可分别除以 $|A_i|\vee t^{0.52}$ 及 $R\vee t^{0.52}$。末行两角词在两层上的总荷分别为 $(-1,1)$ 和 $(1,-1)$，支撑均在该支链上。由[局部相位预测 (1)、(2)](../oneaxis/branch.md#资料与结论)和[整枝重采的熵界 (6)](stream.md#标记与重采)，给定记录后各项之和的绝对值至多
$\sum_{i:J_i^c} U_i P_i$，其中 $P_i\ge0$ 满足任意 $B<B_*$
$$
          \limsup_n\ \sup_{\theta,\ s\in I_b}
                       n^{-1}\mathbb E\sum_i P_i^2\le C_B t^B .
$$
具体取上面四个角词的条件预测绝对值乘 (3) 中相应的模长因子，末行用 $U_i+V_i\le2U_i$。有界次数的 $\log(1/t)$ 损失由先选稍大的预测幂吸收。上界一致是因为每个体积可直接选趋近最坏值的参数。相位预测中用到的易平面与四次谐波幂来自[接合](join.md)和[频率子空间的熵界](../response/entropy.md)。

在 $J_i^c$ 上有 $U_i\le1/b$。对 (3) 在角度、$s$ 和给定记录后的均值上使用 Cauchy，由[叶斜率 (1)](drift.md#结论)，保留项对 (2) 左侧的贡献至多
$$
         C_B t^{B/2}\left[\frac{g_n(u)+t}{b}\right]^{1/2}.
$$
先取 $E<B<B_*$，再选 $\delta$ 足够小使 $E<B-\delta$ 且 $E<0.52-2\delta$。用 $4g_n(u)\le g_n(2u)$ 和 Young 即证 (2)。没有要求单独一个时刻对所有转角同时满足叶斜率界。

## 回到原记录

写 $a_u^{\rm old}(w)$ 为[原图条件角增压](../center/exchange.md#半径平方的单纯形)，$w$ 为对应平面的平方半径表。由 (2) 和[重采后保留初端 (7)](stream.md#保留起点的角增压)，
$$
     4^j g_n(t)\le n^{-1}\nu_{\pi/2} a_u^{\rm old}(w_P)
                         +\epsilon g_n(2u)+C_\epsilon t^E .           \tag{4}
$$
其中初端逐记录使用 $a_{s,u}\ge4^j a_{s,t}$，由普通圆周图的[二次倍乘](../center/exchange.md#半径平方的单纯形)作用在细分角图上。初端 $4^j O(t^{10})$ 可吸收。末端给定原图**全部半径记录**，用条件熵变分及 $\mu(e^{a_{s,u}}\mid\text{原记录})=\exp a_u^{\rm old}(w_P)$，得到
$$
          \nu_{\pi/2}a_{s,u}\le
                   \nu_{\pi/2}a_u^{\rm old}(w_P)+Cnt^2 ,
$$
因为平均条件熵不超过全熵。此处只固定原模长及多余的一根轴，不固定原来两个平面内的角。

## 全部平面

以 $Y$ 表原图在第一张平面偏移 $t$ 后的真实半径记录。对每张平面 $l\ge2$，在 (4) 中取 $P=l$，第二平面取第一张。**重采前**的 $\nu_*$ 经 $\pi/2$ 转动后的原图半径记录恰有 $Y$ 的律，因为旋转仅交换这两份半径，投影到未细分图的偏移记录由[整枝的归一化](stream.md#基准与偏移)给出。把这些实验按此共同记录粘合。实际末端与 $Y$ 仅在各自的标记边端发生变化。另对 $l=1$ 用
$4^j n g_n(t)\le\mathbb E a_u^{\rm old}(Y_1)$。

令 $D$ 为各实验标记边的端点并集。由[标记熵 (6)](stream.md#标记与重采)，$\mathbb E |D|+H(D)\le C n t^{50}$。在此并集重采所有平面的模长，使每张的平方半径至少为 $1/(2m+2)$，得到共同表 $W$。如[共同参考表 (3)](center.md#共同参考表)，$W$ 相对原零偏移记录的熵至多 $Cnt^2$。各实际末端平方半径与 $W_l$ 在 $D$ 外相同，在 $D$ 内至多为 $W_l$ 的固定倍。取任意 $p>1$ 且 $2pu\le1$，用[角配分的 Hölder 比较](../center/exchange.md#角配分的交换)逐面取代，代价至多 $C_p\mathbb E|D|$。在 $W$ 上用熵变分，对 (4) 求和给
$$
     m4^j g_n(t)\le\frac1{pn}\log\mu\exp\sum_{l=1}^m a_{pu}^{\rm old}(w_l)
                        +m\epsilon g_n(2u)+C_{\epsilon,p} t^E .
$$
由[正交平面荷合并](../../../ising-to-o-n/work/continuity/charge-sum.md#定理)，取指定的周期极限，右端首项趋于 $g(pu)/p$。由单调性及二次倍乘，
$$
       f(t)\le(p/m+4p^2\epsilon) f(2pu)+C_{\epsilon,p}t^E/u^2 .
$$
取任意 $0<r<E/2$，令 $t^r\le2pu<2t^r$。按[几何迭代及柱端应用](center.md#迭代与固定中心)先令 $p$ 充分接近一、$\epsilon$ 充分小，得到任意 $\nu<\log m/\log(1/r)$ 的对数幂。让 $r$ 逼近 $B_*/2$ 得 (1)。当 $m\ge4$ 时 $m B_*/2>1$，故可取 $\nu>1$，再用同文的柱端角曲率、半步采样和平移不变态分类即得固定中心结论。所用分类只在证明极限平移不变以后调用；Goel 书面稿定理 11.1 的位置平均未用于固定中心。
