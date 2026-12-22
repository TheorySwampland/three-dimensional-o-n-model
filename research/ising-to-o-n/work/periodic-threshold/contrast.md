# 梯度耦合双副本的反向场增压

## 结论

继续使用[双副本](replica.md)的三维有限周期格模型
$$
 d\Pi(s,s')\propto e^{t\langle\nabla s,\nabla s'\rangle}
                              d\mu(s)\,d\mu(s'),\qquad t>0.
$$
此处要求在 $\Pi$ 下，给定两份副本中除指定点以外的全部自旋，该点条件律支配球面均匀概率的 $\rho$ 倍。对有界度、有界场的同一普通 Gibbs 先验，$t$ 在有界区间时这项条件一致成立。取 $N\ge1$。对任意实向量测试 $f$，
$$
 \boxed{\quad
       \log\mathbb E_\Pi e^{\langle f,s-s'\rangle}
                           \le C_{N,\rho}(1+t^{-3})\|f\|_2^2 .
 \quad}                                                             \tag{1}
$$
原模型的对称性只需交换两个副本。由此可在共同场的任意有界背景上估计反向场，无需各点场共轴。

## 一　多个不交支撑的正核比较

记 $x=\nabla s,y=\nabla s'$，取[正核微分](replica.md#一正核的微分)中的 $K(x,y)=e^{t x\cdot y}$，$\eta$ 是 $\mu$ 的梯度推前。先给出一个适用于任意紧支撑 $\eta$ 的比较。对有限多个实多项式 $P_i$，要求它们各自使用的边坐标组不交。令
$$
 \begin{aligned}
  D_i&=P_i(x)-P_i(y),\\
  B_i&=\sum_{\gamma\ne0}\frac{t^{-|\gamma|}}{\gamma!}
                          \partial^\gamma P_i(x)\partial^\gamma P_i(y),\\
  A_i(x)&=\sum_{\gamma\ne0}\frac{t^{-|\gamma|}}{\gamma!}
                              |\partial^\gamma P_i(x)|^2 .
 \end{aligned}
$$
有
$$
 \left|\mathbb E_\Pi\prod_i(1+D_i)\right|^2
 \le\mathbb E_\Pi\prod_i(1-D_i^2+B_i)
 \le\mathbb E_\Pi\prod_i(1+D_i^2+\tfrac12[A_i(x)+A_i(y)]).           \tag{2}
$$
确实取
$$
 L_{i,x}=P_i(x)-P_i(t^{-1}\partial_x),\qquad T_x=\prod_i(1+L_{i,x}) .
$$
在正核幂级数的两槽中，一槽施 $T_x$，另一槽不变，积分后用 Cauchy–Schwarz 得
$$
          |\iint T_x K|^2\le \iint K\,\iint T_yT_x K ,
$$
均对 $\eta\otimes\eta$ 积分。$T_x K=K\prod_i(1+D_i)$。各标号使用的变量不交，故二次作用的比值逐项相乘，单个标号的一阶项相消，二阶项为 $-D_i^2+B_i$。归一化得到第一式。取逐项绝对值并用 $2|B_i|\le A_i(x)+A_i(y)$ 即得第二式。

假设各标号还分别支在不交的自旋窗内，$\mathbb E_i$ 表示给定两份副本中该窗外全部自旋后的条件均值。若
$$
       |D_i|\le1/4,\qquad
       \mathbb E_i[D_i^2+A_i(x)+A_i(y)]\le b_i ,
$$
则
$$
                \log\mathbb E_\Pi e^{\sum_i D_i}\le C\sum_i b_i .    \tag{3}
$$
事实上 $e^{2D_i}\le(1+2D_i)e^{C D_i^2}$，所以一次 Cauchy 将指数矩控制于 $\mathbb E\prod_i(1+2D_i)$ 与 $\mathbb E\prod_i e^{C D_i^2}$ 两者乘积的平方根。第一项用 (2) 取两倍多项式，第二项中 $e^{C D_i^2}\le 1+C'D_i^2$。对这两种非负乘积逐个窗作条件积分即可。此处不要求各窗在 $\Pi$ 下独立。

## 二　多尺度代入

取[参考边构造](edge.md)及[单份记录的指数矩](exponential.md)中的
$$
 u=t\wedge1,\qquad \epsilon=c_1 u^2,\qquad
 R_{i,m}(s)=s_i-P_i^{(m)}(x),\qquad
 Q_{i,m}(x)=P_i^{(2m)}(x)-P_i^{(m)}(x).
$$
$Q_{i,m}$ 是边多项式。每个 $Q_{i,m}$ 与 $R_{i,m}$ 的模都至多 $2\|U_m(x)\|_{\rm op}$，其中 $U_m$ 是参考边乘积。和单份记录一样，$U_m$ 具有[真实梯度尾界 (2)](exponential.md#一两种尾部)。这些估计都可给定两份模型在支持盒外的真实自旋使用，因为每一步只对一份的一个点使用条件下界。此外，用独立圆对称复高斯 $\zeta$，每坐标 $\mathbb E|\zeta_e^a|^2=1$，有
$$
 \mathbb E_i\mathbb E_\zeta
     |Q_{i,m}(x+\zeta/\sqrt t)-Q_{i,m}(x)|^2
                       \le C u^{-1}e^{-c\epsilon m} .               \tag{4}
$$
这里 $\mathbb E_i$ 用半径 $C m^{1/3}$ 的支持盒。由[复噪声的尾部 (7)](edge.md#四总噪声只付一次-t-1)对差中两项估计即得。$y$ 同样成立。对初始项 $Q_{i,*}=P_i^{(1)}$ 只须用 $m=1$ 并改变常数。

先在一个尺度上估计。每个使用的根取 $Z_i=Q_{i,m}$ 或 $Z_i=R_{i,m}$，分别在各副本求值。取测试 $g_i$ 满足
$$
         |g_i|\le2\delta,\qquad |g_i|\ge\delta
                             \ \text{当使用 }R_{i,m}.
$$
其中 $\delta$ 为下文所取充分小的固定数。要证
$$
 \log\mathbb E_\Pi\exp\left(\sum_i g_i\cdot[Z_i(s)-Z_i(s')]\right)
               \le C m u^{-1} e^{-c\epsilon m}\sum_i |g_i|^2 .       \tag{5}
$$
将每个尺度的支持盒至多用 $C_0m$ 个颜色分成各色内不交的组，再把每种颜色分为两类，最后用 Hölder 合并。取可用的颜色种数 $p=\lceil C_0m\rceil$，合并时对各组用 $2p$ 次幂，允许有空组。

* 若 $Z_i=Q_{i,m}$ 且 $|2p g_i|\le1/16$，在这一组用 (3) 取 $P_i=2p g_i\cdot Q_{i,m}$。其 $D_i$ 至多 $1/4$，条件二阶矩至多 $C|2p g_i|^2 e^{-c\epsilon m}$，因为真实乘积满足[二阶收缩 (5)](edge.md#三带复高斯噪声的收缩)。$A_i$ 的条件均值由全纯 Taylor 展开和 (4) 至多为 $C|2p g_i|^2 u^{-1}e^{-c\epsilon m}$。所以 (3) 适用。
* 其余标号中 $|2p g_i|$ 有固定正下界且至多 $4p\delta$。在每个支持盒上，[真实梯度尾界](exponential.md#一两种尾部)及两份的并集界使
  $$
       |Z_i(s)-Z_i(s')|\le C e^{-c\epsilon m}
  $$
  除去条件概率至多 $C e^{-c' m}$ 的事件。总有平凡上界四。取 $\delta$ 足够小，$16p\delta\le c'm/2$，故对应指数的条件均值至多
  $$
      \exp(C |2p g_i|e^{-c\epsilon m})+C e^{-c'm/2}
              \le \exp(C'|2p g_i|^2 e^{-c''\epsilon m}).
  $$
  不交盒逐个积分。

两组给出的对数上界按 Hölder 除以 $2p$，就得到 (5)。初始项不需远尾估计，且 (4) 足用。

最后用[逐点决定最后一层](exponential.md#三逐点决定最后一层)的相同权重
$$
          w_*=c_2\sqrt\epsilon,\qquad
          w_m=c_2\min\{\sqrt{\epsilon m},(\epsilon m)^{-1}\}.
$$
各自超过 $\delta w_*$ 的系数以 $2|f_i|$ 直接估计。其余各点加初始项和二进增量，在首次达到 $|f_i|\ge\delta w_m$ 时改用真实余项并停止。这样每层使用的 $g_i=f_i/w_m$ 满足 (5) 的要求。按权重合并付出的系数至多
$$
       C u^{-1}\left(w_*^{-1}+\sum_{m\ {\rm 二进}}
                                      m e^{-c\epsilon m}/w_m\right)
                  \le C u^{-1}\epsilon^{-1}.
$$
到空间允许的最大二进数 $M\ge cV$ 时若尚未停止，剩余的 $R_{i,M}$ 之差按[有限周期格的末项](exponential.md#四有限周期格)处理。该步只用尾界及两份交换对称性，仍给对数指数矩系数 $C\epsilon^{-1}$。这证明 (1)。

## 三　两种压强读法

对普通均匀 $\alpha$ 先验，用[配分函数平方加权](replica.md#四与单层背景的关系)的记录律 $\lambda$，记 $H=\sqrt t\,\nabla^*y$，则
$$
 \mathbb E_\lambda
      \frac{Z_{L,\alpha+t}(H+f)Z_{L,\alpha+t}(H-f)}
           {Z_{L,\alpha+t}(H)^2}
       \le e^{C(1+t^{-3})\|f\|_2^2}.                                \tag{6}
$$
与[一次权](exponential.md)的结果相比，右边是同样的 $t$ 次幂。

还可改为在两个独立的纯模型中测量。设原先验无场，$\mu_h$ 是 $\alpha$ 温度参数下均匀场 $h$ 的单份周期律，均匀场压强增量为 $P_{\alpha,L}(h)$。令
$$
       D_h(t)=V^{-1}\log\mathbb E_{\mu_h\otimes\mu_h}
                                     e^{t\langle\nabla s,\nabla s'\rangle}.
$$
将第二份整体反号，并把两份的均匀场吸入先验，(1) 恰给
$$
             0\le 2P_{\alpha,L}(h)+D_h(-t)-D_0(t)
                         \le C(1+t^{-3})h^2 .                        \tag{7}
$$
左侧下界用交换两份。取 $t=h^{1/6}$，在任意 $N\ge3$ 的不可和温度 $\alpha$，先送偶周期体积至无穷，再送 $h\downarrow0$，[小场下界](field.md#不可和时的积分下界)给
$$
                      D_0(t)-D_h(-t)\sim 2P_\alpha(h).
$$
对这里涉及的有限程双层作用，每点对数配分的体极限可由平铺及有界边的表面积误差取得。式 (7) 只使用两个梯度耦合号数相反的压强，未把它们与单层最近邻逆温变化的导数直接比较。
