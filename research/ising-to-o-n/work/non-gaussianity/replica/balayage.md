# 按整枚未接入块分解磁化损失

**研究推导，待复核。** 取[接入公式](attach.md)的三维最近邻球面模型、$N=3$、周期磁化率端点 $\beta_*$、W 和可积牛顿纪录，先送热力学极限，再送格距。$G(x)=|x|^{-1}$，$\mathcal L=-\Delta/(4\pi)$，$\alpha=1/\sqrt2$。格点单位和磁化源同所引页。$X,Y$ 分别有光滑紧支非负磁源 $u,h$，$Z$ 不动。令 $m_u=G*u$。

## 一枚未接入块的条件磁化

用 $c$ 直接记一枚未接入 $X$ 外点的块的磁测度，$c(p)=\sum_{i\in c}p_i |X_i|$，其中 $p_i$ 含格点磁单位。取非零局部有限正测度组成的标记空间，所有磁测度都在格距极限后使用。定义强度和给定一块的均值
$$
    \mathbb E_u\sum_{c\ {\rm free}}\Phi(c)F
          =\int \Phi(c)\mathbb E_u^c[F]\,\nu_u(dc).
$$
这里只对不读第二、三色的资料使用这套记号。$A$ 为当前 $X$ 外点块的磁测度，均值为 $m_u(x)\,dx$。取任一保留整套磁块的共同子列。则对 $\nu_u$ 几乎每个 $c$，有有限正测度 $\rho_{c,u}$ 满足
$$
 \boxed{\begin{aligned}
     \mathbb E_u^c[A(dx)]&=[m_u(x)-G\rho_{c,u}(x)]\,dx,\\
            0\le G\rho_{c,u}&\le m_u,\qquad
              G\rho_{c,u}=m_u \quad c\text{ 几乎处处}.
 \end{aligned}}                                                     \tag{1}
$$
所以该块在其它块上引起的磁化损失是正势，在该块自身承载磁质量的位置达到了最大可能值。这里还没有把 $\rho_{c,u}$ 的支撑限制在该块上。

记 $\dot H^1$ 上的能量内积为 $\langle v,w\rangle_{\mathcal E}=(4\pi)^{-1}\int\nabla v\cdot\nabla w$。把 $m_u$ 投影到其中在 $c$ 几乎处处为零的闭子空间，得 $G^c u$。则
$$
        0\le m_u-G\rho_{c,u}\le G^c u .                            \tag{2}
$$
特别在零场按 $\nu_0$ 选块，其它块的条件磁二点满足
$$
   \boxed{\quad
      \mathbb E_0^c\sum_{d\ne c}d(p)d(q)
                         \le \int p\,G^c q ,
                         \qquad p,q\ge0 .
          \quad}                                                    \tag{3}
$$
右边是令场在该块的磁测度上为零时的狄利克雷核。以上比较是在非负窗对上逐对使用。

## 整块的接入率

在有限图先让 $\Phi$ 为有界、非负、连续的有限窗函数。要求在某枚固定非负窗 $p_0$ 上 $c(p_0)<\delta$ 时为零，$\delta>0$。置
$$
     V=-\sum_{c\ {\rm free}}\Phi(c),\qquad
                      S_h=\sum_{c\ {\rm free}}\Phi(c)c(h).
$$
对任意非负磁源 $u,h$，只在所读时刻取 $\dot u=h,\ \dot h=-u$ 的共同转动。由[逐块进入外点](frozen.md#逐块进入外点)，$V$ 在连续段完全不动，接入 $c$ 时只跳增 $\Phi(c)$。写 $I_i,H_i$ 为两色外点指标，$x_i,y_i$ 为两轴绝对值，$D=\{i:I_i=0\}$。这次保留全部第一色开边，$c_i$ 是含 $i$ 的未接入块。按原跳率，
$$
    L V=S_h+\sum_i R^\Phi_i y_i H_i,\qquad
    R^\Phi_i=
    \begin{cases}
        \Phi(c_i)\big(u_i+\tfrac12\sum_{j\notin D}J_{ij}x_j\big),
                                                      &i\in D,\\
        \tfrac12\sum_{j\in D}J_{ij}x_j\Phi(c_j),         &i\notin D .
    \end{cases}                                                       \tag{4}
$$
全式逐项非负。这里允许 $\Phi$ 没有单调性，无须把正负两份跳拆开相消。正源先取共同支撑上严格正，单时刻等式由连续延拓允许零点。

现在按[一次接入时的平方](attach.md#接入偏置下的平方)读
$$
       U_j=(2\alpha m_R)^{-1}\sum_i w_j(i/R)(Y_i^2-Z_i^2)
                              +P_{Z,R,\epsilon}(w_j).
$$
取有界光滑柱测试 $b=b(U)$，导数有界。由于 $U$ 不随开边跳，$L U_j=-\Gamma_R(w_j)/\alpha$，在 $Vb$ 上用生成元得
$$
 \mathbb E[(LV-S_h)b]
    =\mathbb E[V(X(h)-Y(u)) b]
       +\alpha^{-1}\sum_j\mathbb E[V T_R(w_j)b_j].                   \tag{5}
$$
这里 $T_R$ 是实际的 $X,Y$ 混色张量。确实时间导数可先按真实自旋换律，配分导数为零。对其中显含 $u$ 的 $X$ 外点开边概率再作微分，给 $S_h$。具体给定真实自旋和内部开边，正号块仍未接入的概率是 $e^{-2c(u)}$，微分给 $2c(h)$ 乘当前未接入正号块权。再平均未接入块的等概符号就得 $S_h$。生成元一侧用按符号平均的 $T_R$ 替换 $\Gamma_R$ 即得所示符号。有限图也可先对 $\Phi$ 作光滑逼近，因连续段该读数恒定，(4) 只含函数值。

## 标记的静态极限

在零场先取内部块的共同极限。每个紧盒用含该盒的一枚正包络排序，再按盒穷尽即可。[小块平方和](../reconnect/sign.md#任意小团簇的总贡献)保证固定磁窗看不到平方和的尘部。限制 $c(p_0)\ge\delta$ 的标记数至多 $\delta^{-2}\sum_c c(p_0)^2$，有全部固定阶矩。因此强度是 $\sigma$ 有限的，上述函数给出的限制可穷尽所有非零标记。

全部零场内部块的磁测度点表可以从[整套块符号矩](../skew/order.md#连实际磁场一起独立)读出。确实对任意有限套非负磁窗 $p_1,\ldots,p_k$ 及一枚 $p_0$，令 $r_c=(c(p_1),\ldots,c(p_k),c(p_0))$。以 $\sum c(p_0)^2\delta_{r_c}$ 为有限测度，其全部偶总次矩由给定块的磁场对数配分 $\sum_c\log\cosh(c(v))$ 的各阶导数给出。每个正偶阶的系数非零。即便只用逐坐标的偶次幂也足够，因为在随机紧盒 $0\le (r_c)_j\le(\sum_c(r_c)_j^2)^{1/2}$ 上它们分离点，盒上界本身由条件二阶矩给定。按各有限表恢复并穷尽 $p_0$，就得到整套点表，包括重数。于是点表与 $Y,Z$ 两根真实磁高斯场独立。

加 $u$ 以后，内部表的换律权为
$$
        e^{-(u,Gu)/2}\prod_d\cosh d(u),
$$
给定此表，逐块独立以概率 $\tanh d(u)$ 接入第一色。固定窗接入质量的一次尾部由 $\sum_{\rm tail}d(u)d(p)$ 上控，平方和尾部消失即可。所有固定窗的高矩、磁场换律及小块尾部一致可积，同[静态独立的证明](attach.md#三分量的静态独立)。故 $V,S_h,A$ 的联合极限都仍独立于 $Y,Z$ 的真实磁场，在 $h$ 上换律不改它们的边缘。给定状态时 $X(p)$ 的均值是 $A(p)$，所以这也给 (5) 中所有只含一次 $X$ 的混合读数。

## 每一份接入权产生正势

记 $P_Y=\tfrac12{:Y^2:}$，$C_\Phi(p)=\operatorname{Cov}(V,A(p))$。将 (5) 的右边按[一次接入的极限 (6)](attach.md#接入偏置下的平方)取限，用静态独立。先取每个固定平滑度下的磁乘积，再去平滑；$V$ 的各固定阶矩足够支付误差。利用
$$
 \mathbb E[Y(u)b(P_Y)]
    =(u,Gh)\mathbb E b(P_Y)
                     +\sum_j\int m_u w_j\,\mathbb E[Y b_j(P_Y)]
$$
抵消 $V$ 均值部分，即得
$$
       C_\Phi(h)\mathbb E b(P_Y)
                +\sum_j C_\Phi\big(w_j\mathbb E[Y b_j(P_Y)]\big)
                                      \ \ge 0                        \tag{6}
$$
对 $b\ge0$ 成立。左边也是有限套读数上按 $LV-S_h$ 加权的极限。具体可先对特征函数使用等式，右边在原点连续。对 $w\ge0$ 取单窗负指数，先用 $e^{-z}/(1+e^{-z}/L)$ 再送 $L\to\infty$，同所引页即可。于是以 $G_w=(\mathcal L+w)^{-1}$ 记加势核，
$$
                        C_\Phi(h-wG_w h)\ge0.
$$
因 $h$ 任意，先取 $w=0$；再令 $w$ 在 $h$ 的邻域取大常数，按[大势极限](../skew/endpoint.md#用大势留下-laplace)得
$$
              C_\Phi(h)\ge0,\qquad C_\Phi(\mathcal L h)\ge0 .
$$
这里 $C_\Phi$ 对磁窗范数连续，因可将 $A$ 换为 $X$ 后用 Cauchy。

由定义
$$
       C_\Phi(p)=\int\nu_u(dc)\,\Phi(c)
                         \big[\textstyle\int p m_u-\mathbb E_u^c A(p)\big].
$$
在每个 $c(p_0)>\delta$ 上用连续柱函数逼近、再作可数穷尽，取可数稠密的非负 $h$，就可将两项正性传到几乎每个 $c$。故括号表示的测度有 $0\le k_c\le m_u$ 的密度，并且 $\mathcal L k_c=\rho_{c,u}$ 为正测度。用[球中 Green 表示](attach.md#一条起点随机的参考桥)，得 $k_c=G\rho_{c,u}$，且 $\rho_{c,u}(\mathbb R^3)\le\int u$。势取下半连续代表，处处不超过 $m_u$。因此 (6) 对应的正测度也是
$$
   \int\nu_u(dc)\,\Phi(c)
        \int (Gh)(z)\,\rho_{c,u}(dz)\
                        \operatorname{Law}(P_Y+L_{zh}/\alpha).       \tag{7}
$$
其中 $L_{zh}$ 是从 $z$ 到窗 $h$ 的独立参考桥占用。这个根变量从平方测试给出，尚无结论将其认作格点的真实接入位置。

## 在所选块上取等

取光滑非负紧支窗 $\psi$ 及光滑径向非负近似单位 $\eta_l$，写 $\mu_l=\eta_l*\mu$。在带场的开块极限中仍有
$$
             \lim_{l\downarrow0}
                 \mathbb E_u\sum_{c\ {\rm free}}\Phi(c)
                               \int\psi c_l A_l=0 .                 \tag{8}
$$
确实先平均内部块接入的指示。被选中的 $c$ 未接入，故只能与另一枚 $d$ 交叉。把 $d$ 的接入概率用 $d(u)$ 上控，得到上界
$$
       \mathbb E_{\rm int}
             \Big(\sum_c \Phi(c)^2\sum_d d(u)^2\Big)^{1/2}
                 \Big(\sum_{c\ne d}\big(\int\psi c_l d_l\big)^2\Big)^{1/2},
$$
其中期望作用于整个乘积，内部表取带场律。用 Cauchy 时可把内部表的换律权给第一因子，二阶矩一致有界。另一因子在零场下由[同色分离 (1)](../reconnect/sign.md#两轴的独立符号)趋零。只须对固定 $l$ 和有限编号先取限，再用 Fatou。

另一方面，(8) 的期望按 $c$ 分解，$A$ 可换为密度 $m_u-G\rho_{c,u}$。与两枚 $\eta_l$ 卷积后，牛顿势在每个点趋于自身，因为对径向近似单位，卷积核 $\eta_l*\eta_l*G$ 不超过 $G$ 且逐点趋于 $G$，这由牛顿壳定理得到。把 $\psi$ 移到 $c$ 这一端的误差用 $O(l)\|m_u\|_\infty$ 乘 $c$ 在稍大紧区的质量控制。故由非负性及 Fatou，
$$
       \int\nu_u(dc)\,\Phi(c)
              \int \psi(x)\,[m_u(x)-G\rho_{c,u}(x)]\,c(dx)=0.
$$
按可数穷尽得 (1) 的最后一个结论。

## 狄利克雷比较

几乎每个 $c$ 在每份紧限制下有有限牛顿能量。零场时在紧区 $D$ 上直接有
$$
    \int\nu_0(dc)\iint_{D^2}G(x-y)c(dx)c(dy)
                         =\iint_{D^2}G(x-y)^2 dx\,dy<\infty ,
$$
因为按块符号平均的二点为 $G$。带场的强度关于 $\nu_0$ 绝对连续。具体地，在零场标记 $c$ 的表上，带场并要求该块未接入的权为
$$
       e^{-(u,Gu)/2-c(u)}\prod_{d\ne c}\cosh d(u).                  \tag{9}
$$
它严格正，故两份强度互相绝对连续。

对紧限制 $\gamma=c|_D$，在光滑紧支测试上
$$
           \int |v|\,d\gamma\le
                    \|v\|_{\mathcal E}\|G\gamma\|_{\mathcal E}.
$$
这由牛顿能量恒等式及取绝对值不增能量得到。因此 $\dot H^1$ 中的函数能按光滑逼近在 $L^1_{\rm loc}(c)$ 上取值，取正部与此操作相容，零值条件给出闭子空间。对势 $G\rho_{c,u}$，因 $G\rho_{c,u}\le m_u$ 且 $\rho_{c,u}$ 有限，能量有限。在上述意义下的取值就是前面的势代表，可先作径向卷积再用大球截断，两步在能量中收敛，局部的 $c$ 积分按上节的逐点收敛即可。相同的取值方式也适用于 $\rho_{c,u}$ 自身。

令 $a=m_u-G\rho_{c,u}$，则 $a$ 属于所取闭子空间。$v=(a-G^c u)_+$ 也属于其中。由投影，
$$
      \|v\|_{\mathcal E}^2
        =\langle a-G^c u,v\rangle_{\mathcal E}
                         =-\int v\,d\rho_{c,u}\le0 .
$$
这就证明 (2)。

最后令 $u=tq$，按正数列 $t\downarrow0$。使用 (9) 及其它块的独立接入概率，得到
$$
    \frac{\mathbb E_{tq}^c A(p)}{t}=
    \frac{\mathbb E_0^c\big[(\prod_{d\ne c}\cosh(t d(q)))
                         \sum_{d\ne c} d(p)\tanh(t d(q))/t\big]}
         {\mathbb E_0^c\prod_{d\ne c}\cosh(t d(q))}.
$$
分母单调趋于一，对几乎每个 $c$ 在 $t=1$ 有限，由 (9) 和局部强度有限可见。分子用 Fatou 即得 (3)。先用可数稠密非负窗对取共同零集，再由局部磁矩和投影的能量界延拓。

## 有限组标记与磁指数矩

把强度改为在所有互异的 $k$ 枚未接入块的有序表 $\mathbf c=(c_1,\ldots,c_k)$ 上求和，$k$ 任取固定正整数。则 (1)–(3) 仍成立，零值约束改到 $\gamma_{\mathbf c}=\sum_{j=1}^k c_j$，(3) 左边去掉所有标记块。不要求各块有相同的质量尺度。确实在有限图令 $V$ 为全部此类表的 $-\Phi(\mathbf c)$ 之和，每个标记都要求在某枚固定窗上有正质量门槛。接入一块 $d$ 时，跳增量为所有含 $d$ 的表的 $\Phi$ 之和，仍非负。用这一跳增量替换 (4) 的 $\Phi(c_i)$ 或 $\Phi(c_j)$，直接项换成 $\sum_{\mathbf c}\Phi(\mathbf c)\gamma_{\mathbf c}(h)$，(5) 仍成立。在 (8) 里逐个指定标记使用同色分离，其余 $k-1$ 个表项的计数各有全部固定高矩。最后 (9) 的 $c(u)$ 换成 $\gamma_{\mathbf c}(u)$，乘积去掉整组即可。

给定这组零场标记，取残余磁场 $X_{\rm rest}$ 为未标记块独立取等概符号后的磁和。对每枚非负磁窗 $u$ 有
$$
  \boxed{\qquad
       \mathbb E_0^{\mathbf c} e^{X_{\rm rest}(u)}
                           \le \exp\big(\tfrac12(u,G^{\gamma_{\mathbf c}}u)\big).
         \qquad}                                                    \tag{10}
$$
确实把左边的 $u$ 换成 $tu$，对数导数即 $\mathbb E_{tu}^{\mathbf c}A(u)$，由 (2) 至多为 $t(u,G^{\gamma_{\mathbf c}}u)$。零场表上的导数可用较大的固定指数矩控制，对每枚固定窗按可数有理 $t$ 取共同零集，再沿 $t$ 连续延拓。也可再取稠密非负窗表，按给定标记后局部二阶磁矩与稍大的正包络指数矩延拓。这里没有把 (10) 推到任意带号源。
