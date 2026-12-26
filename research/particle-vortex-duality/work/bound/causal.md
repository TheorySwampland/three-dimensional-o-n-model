# 原格单点磁端的两种排序与近光锥估计

**原格推导，待复核。** 本页给[窄谱窗](window.md)所需的实时间读数。方法取自[缩放后的单流谱底](../thermal/edge.md)，保留格距，通过两种欧氏时间排序和横向读取得到有误差的交换子。允许损失格距的固定次幂，因此直接使用单个自旋作为带荷端。无需假设标准柱曲率或磁标度极限。

## 所需读数

三维最近邻零场 XY 全格自由态，$0<\beta<\beta_\chi$。用磁轴质量 $m=m(\beta)\downarrow0$，置
$$
       R=1/m,\qquad \ell=\log R,\qquad
       s=\lceil B R\ell\rceil,\qquad
       H_* = e^{ms}g(s).
$$
这里 $g$ 是磁轴值，$B$ 为将要取大的固定数。由[首次切割 (3)](transfer.md#磁质量和轴值)，
$$
                         1\ge H_*\ge c_B(R\ell)^{-2}.               \tag{1}
$$
格点欧氏时间记 $\tau$，实时间用物理单位 $t$。法向单键的正谱 $\nu_N$ 用 $N(n)=\int e^{-(n-1)E}d\nu_N(E)$ 归一。

固定 $0<\epsilon\le1$、$K_0>3$。再给任意大的固定 $T,P>1$，取 $B$ 足够大。存在固定 $1<v<2$，在空间一维格 $x\in(vR)^{-1}\mathbb Z$ 上有连续时间复函数 $D_R(t,x)$，满足

* $\|D_R\|_\infty\le R^2$。
* 对 $|t|\le T\ell$，有
  $$
    \begin{aligned}
       |D_R(t,x)|&=O(R^{-\infty})&&(|x|\ge |t|+3),\\
       \sum_{|x|\le |t|+3} D_R(t,x)&=i H_*+O(R^{-\infty}).
    \end{aligned}                                                     \tag{2}
  $$
  $O(R^{-\infty})$ 表示任意固定幂次的衰减。求和不乘格距。
* 取时间 Fourier 符号 $e^{i\omega t}$，空间取 $e^{-ikx}$，在
  $$
       |k|<K_0,\qquad -K_0<\omega<2+\epsilon,\qquad
                         \omega>1+\epsilon/50-|k|
  $$
  上有 $\widehat D_R=\widehat D_{R,0}$，其中
  $$
       \boxed{\quad
       \|D_{R,0}\|_\infty\le
         R^2\left(\nu_N([2m,(2+\epsilon)m])^{1/2}+R^{-P}\right).
       \quad}                                                       \tag{3}
  $$
  频域等号按分布理解，把空间函数视作格点上带权的离散测度。

$v$ 可取为任一充分接近一的较大常数，只依赖 $\epsilon,K_0$。这里把空间除以 $v$ 是为了留下横向延拓的余量。以下均在原格正转移空间中作计算。

## 两种欧氏排序

写 $A=e^{-H}$ 为格点正转移，$\Omega$ 为真空，$V=z_0=\exp(i\theta_0)$ 为零层原点乘子。法向键插入记 $J_{\mathbf n}$，$\mathbf n=(n_1,n_2)\in\mathbb Z^2$。以 $M_{a,\mathbf n}$ 为实自旋第 $a$ 个分量的零层乘子，有
$$
        J_{\mathbf n}=\beta(M_{1,\mathbf n} A M_{2,\mathbf n}
                                -M_{2,\mathbf n} A M_{1,\mathbf n}).
$$
因而 $J_{\mathbf n}$ 反自伴、范数至多 $2\beta_\chi$，见[一步插入](../thermal/band.md#输入和格点结论)。只用这个直接的乘子界，不用该页的带间改进。$\nu_N$ 就是 $J_{\mathbf 0}^*\Omega$ 的能量谱，支在 $[2m,\infty]$，见[谱底](../mass/threshold.md#谱的下限)。

令 $\Psi=e^{ms}A^s V^*\Omega$，$\|\Psi\|\le1$，因为 $V^*\Omega$ 带非零荷。对复数 $u$ 定义
$$
 \begin{aligned}
  F_-(u,\mathbf n)&=\langle\Omega,
                 J_{\mathbf n} A^{-Ru-1/2} V\Psi\rangle ,
                           &&\Re u<-1/(2R),\\
  F_+(u,\mathbf n)&=\langle\Omega,
          V A^{Ru-1/2} J_{\mathbf n} A^{-Ru-1/2}\Psi\rangle ,
                           &&1/(2R)<\Re u<(s-1/2)/R .
 \end{aligned}                                                       \tag{4}
$$
第二行最右端解释成 $e^{ms} A^{s-Ru-1/2}V^*\Omega$，所有转移均在实部为正处使用。于是
$$
             |F_-|\le C,\qquad |F_+|\le C e^{\Re u+1/R}.
$$
当 $Ru=l+1/2$ 是相应开区间内的半整数，两式都是 $e^{ms}$ 乘时间 $0,s$ 两端 $V,V^*$ 与时间 $l$ 到 $l+1$ 的法向键流的欧氏矩。这里用首尾相邻的全部格层之间的正转移，保留了半格偏移。

对这些格点时间，由[整面净流](../current/port.md#全格与无穷远)及 $[q;n_e]=i\langle z^q j_e\rangle$，
$$
               \sum_{\mathbf n}F_-(u,\mathbf n)=0,\qquad
               \sum_{\mathbf n}F_+(u,\mathbf n)=-i H_* .            \tag{5}
$$
第一式在负时刻，第二式在两磁端之间。

## 实格样本的全纯延拓误差

以下是一项在两种读取中共用的估计。取 $a=\ell^{-2}$，$|t|\le (T+1)\ell$，$L=\max(1,|t|)$。设 $f$ 在
$$
        \frac1R<\Re u<L,\qquad |\Im u|<(1+\gamma)L
$$
全纯且有界于 $R^C$，其中 $\gamma>0$ 和 $C$ 固定。若 $L/4\le u\le L/2$ 的全部半整数格样本 $Ru\in\mathbb Z+1/2$ 满足
$$
                        |f(u)|\le e^{-c\ell^p},
$$
则当 $p$ 足够大时有 $|f(a-it)|=O(R^{-\infty})$，一致于上述 $t$。需要的 $p$ 可只依赖 $\gamma$。负实部矩形对 $-u$ 应用同一估计。

具体把 $u$ 除以 $L$，在 $3/8$ 附近取一个固定小区间，于格上等距选 $\lfloor c'\ell^p\rfloor$ 个节点铺满其中央一半。取格步的整数倍作节点间距，因 $R L/\ell^p\to\infty$，各间隔与区间长度除以节点数可比。用 Lagrange 公式，插值基在中央小复盘上至多 $C_1^n$，$n$ 为节点数。事实上第 $j$ 个分母含 $(j-1)!(n-j)!$ 乘间距的 $n-1$ 次方。余项用包住小区间的较大定半径圆作 Cauchy 积分，节点和目标盘足够靠近中心时，每个因子的距离比至多 $1/2$，总计 $\lesssim R^C2^{-n}$。故固定足够小的 $c'$ 后，在该小盘上仍有 $e^{-c''\ell^p}$ 上界。

先沿矩形内部固定距离移动至目标虚部，再让中心实部逐次乘一个略小于一的固定数，圆盘半径取当前实部的充分小固定倍数。每步用固定半径比的三圆定理，大盘不越界，且小盘可嵌在上一步已控制的盘内。因目标实部 $a/L\gtrsim_T\ell^{-3}$，所需步数至多 $C_\gamma\log\ell+O_{\gamma,T}(1)$。最终对数上界为 $C\log R-c_\gamma'\ell^{p-C_\gamma'}$，取 $p>C_\gamma'+2$ 即可。这里没有从格上收敛直接推到实时间边界。

## 横向读取和整面读取

令 $v=1+\sigma$，$\sigma>0$ 固定充分小。若
$$
             |\mathbf n|_\infty/R\ge v |t|+2 ,
$$
以达到最大距离的空间坐标改读转移时间。两个磁点在新零层，产品乘子范数至多一。键在另一层，原时间现在是空间方向。按[原格轴向谱锥](../../../ising-to-o-n/work/xy-cft/modular/sharp.md#结论)，可在与温度无关的截止以下取 $|p_\tau|\le (1+\sigma/8)E$。只在两层中间保留该低能谱，沿原时间方向移动键的起点时用乘子 $\exp(\pm i (Ru-1/2)p_\tau)$，得一份共同的全纯函数 $G_{\mathbf n}(u)$。具体符号按所选横向标架决定，以实际整数平移为准。$\gamma>0$ 足够小时，在 $|\Im u|<(1+\gamma)L$ 有
$$
           |G_{\mathbf n}(u)|\le C e^{ms}\le C'R^B .
$$
因为 $|\mathbf n|_\infty\ge (1+\sigma/8)(1+\gamma)RL$。在 (4) 各自的实格样本上，舍去的高能部分至多 $C'R^B e^{-c|\mathbf n|_\infty}$。取 $B> 2(T+2)$。上一节对 $F_\pm-G_{\mathbf n}$ 给
$$
             F_\pm(\pm a-it,\mathbf n)=G_{\mathbf n}(\pm a-it)
                                    +O(R^{-\infty}).                 \tag{6}
$$
这只在各自的开带内取值。

再取固定充分大的 $p$ 及 $M_R=\lceil R\ell^p\rceil$。对 (5) 的空间和限到 $|\mathbf n|_\infty\le M_R$，误差至多 $e^{-c\ell^p}$。确实沿最大距离坐标横读，键均值为零，转移的真空正交补下端至少 $m$，所以每项绝对值至多 $C e^{ms} e^{-m|\mathbf n|_\infty}$。在矩形上有限和的全纯界仍为 $R^{C_B}$。对两个有限和分别减去 (5) 的常数再用上一节，得
$$
 \begin{aligned}
          \sum_{|\mathbf n|_\infty\le M_R} F_-(-a-it,\mathbf n)
                   &=O(R^{-\infty}),\\
          \sum_{|\mathbf n|_\infty\le M_R} F_+(a-it,\mathbf n)
                   &=-i H_*+O(R^{-\infty}).
 \end{aligned}                                                       \tag{7}
$$
这里 $|t|\le(T+1)\ell$，不需要将真格点时间的恒等式假设为连续时间恒等式。

## 高斯卷积回到同一条直线

置 $\rho_a(w)=(\sqrt{2\pi}a)^{-1}e^{-w^2/(2a^2)}$，令
$$
 \begin{aligned}
   D_\pm(t,\mathbf n)&=\int_{\mathbb R\pm i a}
                          \rho_a(t-w)F_\pm(-i w,\mathbf n)\,dw ,\\
   D_R(t,n_1/(vR))&=\sum_{|n_2|\le M_R}
                       (D_-(t,\mathbf n)-D_+(t,\mathbf n)).
 \end{aligned}                                                       \tag{8}
$$
每条线上高斯函数的绝对积分为 $e^{1/2}$，有符号积分为一。(4) 的界立即给 $\|D_R\|_\infty\le C M_R\le R^2$。在 $|t|\le T\ell$ 内，只看 $|\Re w-t|\le1/4$ 的部分，误差 $O(e^{-c\ell^4})$。若 $|x|\ge |t|+3$，此时 (6) 适用于整个小段。两项可换成同一个 $G_{\mathbf n}$，再在两条线之间移积分路径，竖边总误差至多 $C R^B e^{-c\ell^4}$。所以格点上的两项之差快于任意幂趋零。对 (7) 同样用 (8)，整个大方盒的差为 $i H_*+O(R^{-\infty})$。删去大盒中已由 (6) 控制的部分即得 (2)。

## 频谱余量

取固定小数 $\eta>0$。先在 $F_+$ 中将 $\Psi$ 限到 $E\le(1+\eta)m$。在 (8) 的线上，右外态的被删范数至多
$$
         e^{ms} e^{-(s-Ra-1/2)(1+\eta)m}\le C R^{-B\eta}.
$$
增大 $B$ 使 $B\eta>P+2$。按[带质量的原格谱锥](../thermal/cone.md#在原格低能谱锥中保留真实质量)，$\eta$ 和谱锥的相对误差取得足够小时，所留外态同时有 $R|\mathbf p|\le \sigma$。在 $F_-$ 中取 $J_{\mathbf n}^*\Omega$ 的 $E\le(2+\epsilon)m$ 部分，与刚删去的 $F_+$ 部分一同组成 $D_{R,0}$。单项由谱投影范数、(4) 的乘子界及高斯积分估计，再对 $n_2$ 求和。因 $C M_R\le R^2$ 于充分大 $R$，这给出 (3)。

其余第一项的频率 $\omega\ge 2+\epsilon$。第二项按 (4) 的中间能量 $E$ 和外态能量 $E'$ 有 $\omega=R(E'-E)$。故在 $|\omega|<K_0$ 上只需 $E\le(K_0+2)/R$，中间主支动量也在固定倍数的 $1/R$ 内。对保留的空间坐标有
$$
           |k|= vR |p_1-p'_1|,\qquad
           \omega\le 1+\eta-
                   \frac{|k|/v-\sigma}{1+\sigma}.
$$
第一式在固定 $|k|<K_0$ 处成立，因为其余格点频率副本相距 $2\pi vR$。第二式用了低能轴向谱锥和外态动量限制。先按 $\epsilon,K_0$ 取 $\sigma$ 充分小，再取 $\eta$ 充分小，右侧至多 $1+\epsilon/50-|k|$。上述支撑断言可先把能量、动量截到有界区后作谱分割，有限和中逐项成立，细分和去截断时由有界矩阵元及测试函数的快速衰减传递。高斯沿固定直线的时间卷积不扩大频率支撑，有限的 $n_2$ 求和也不改变这一频域。由此完成 (3)。

这里 $\ell$ 以上的时间不要求有近光锥结论。下一步将[波方程乘子](window.md)的截断放到 $T\ell$，并独立估计所有要用到的有限阶频域导数的尾部。
