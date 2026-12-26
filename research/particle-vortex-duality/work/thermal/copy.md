# 同一份固定测试的真空表示在其他荷中也出现

**条件推导，待复核。** 取[物理尺度的一枚波形](finite.md)与[局部连续转移空间](sector.md)。$R m_{\rm ax}(b_R)\to\mu<\infty$。以 $\mathcal H^{\rm c}$ 表允许格距依赖系数的各固定整数荷的连续转移空间直和。$H,\mathbf P$ 在本页均为其**物理**能量动量，$U_{\rm int}$ 是全局内部旋转。以下结论也传给同页指定的周期质量势规范族。

在此空间中只用[固定薄带词](far.md) $W$。它们包括所有带有正时长 $u,v$ 的
$$
                   e^{-uH} A(f) e^{-vH}
$$
及其乘积、纯正时间平移、恒等；这是按[原格有界算子](thin.md#准备)取得的极限，公式中 $A(f)$ 本身只表示空间窗的时间零型。$f,u,v$ 均固定，不随格距变，$A$ 为实磁分量、法向流，另有全尺度柱界时也取切向流。记
$$
      \mathcal K=\overline{\operatorname{span}}\{W\Omega\},\qquad
      \mathcal M=\{U_A(f,s): f\text{ 为固定实光滑紧支时空测试},
                                     \ s\in\mathbb R\}'' .
$$
$\mathcal K$ 约化这些正时间词、平移、内部旋转和 $\mathcal M$。最后一项由[薄带逼近 (1)](thin.md)即得。$\mathcal K$ 只取固定测试，允许为空间上一维真空，未要求某一场在真空表示中非退化。

## 结论

每个非零 $q$ 及[远处带荷制备表](far.md#结论)中的 $p=(E,\mathbf p)$，都有连续统多个像互相正交的等距嵌入
$$
                   I_\alpha:\mathcal K\to\mathcal H^{\rm c},
                              \qquad 1<\alpha<2.
$$
它们满足
$$
 \boxed{\begin{aligned}
             B I_\alpha&=I_\alpha B|_{\mathcal K},
                                              && B\in\mathcal M,\\
             U_{\rm int}(s) I_\alpha
                       &=e^{i s q} I_\alpha U_{\rm int}(s)|_{\mathcal K},\\
       e^{-u H+i\mathbf x\cdot\mathbf P} I_\alpha
                       &=e^{-u E+i\mathbf x\cdot\mathbf p}
                             I_\alpha e^{-u H+i\mathbf x\cdot\mathbf P}|_{\mathcal K}
                                              && (u\ge0).
 \end{aligned}}                                                     \tag{1}
$$
第三式也确定实时间群。尤其 $\xi^\alpha=I_\alpha\Omega$ 在**全部固定磁流测试生成的代数**上给出与 $\Omega$ 相同的向量态，却有总荷 $q$。在 $\mu=0$，$\xi^\alpha$ 还可与真空有完全相同的能动量。

因此全局 $U_{\rm int}(s)$ 在 $e^{is}\ne1$ 时不属于 $\mathcal M$。特别不可能用只取固定物理测试后生成的流代数，在这个宽空间上弱逼近该旋转。与此并存的是[有限区域的局部旋转](sector.md)以及在相应假设下[先扩大格点窗口的总荷检验](detect.md)。前者实现内区代数的相同自同构，后者用了格距依赖的大窗。三者的量词不同。

## 以热时间因子定义嵌入

令 $\xi^\alpha$ 为[原格远处向量](far.md)在同一超积的类。因其联合谱集中到确定的 $p$，正时间平移乘 $e^{-u E}$，空间平移乘 $e^{i\mathbf x\cdot\mathbf p}$。由缩回原点附近的读法，它属于 $\mathcal H^{\rm c}$。若 $W$ 的总宽为 $d_W$，定义
$$
                       I_\alpha(W\Omega)=e^{E d_W} W\xi^\alpha .
$$
$W_1^*W_2$ 的宽度为 $d_{W_1}+d_{W_2}$，故[两组分离式 (1)](far.md#结论)给全部 Gram 矩阵相同。因此定义与线性表示无关，并且
$$
             W I_\alpha=e^{-E d_W}I_\alpha W|_{\mathcal K}.          \tag{2}
$$
直接对纯时间词给 (1) 的热时间部分。对空间平移或内部旋转，把各 $W$ 的位置或分量同时移动，再用 $\xi^\alpha$ 的本征值即可。这些平移在正留白上以格点取整，相对物理误差趋零，由各物理带的谱锥和空带给出。

## 为什么实时间测试没有乘剩余因子

由 (2) 对任意空间窗插入，等价于把其两端的 $H$ 同时换成 $H+E$。这个说法直接对两端是热指数的情形成立。对有紧能量支撑的连续函数也成立，按[任意短段的 Laplace 逼近](thin.md#用任意一小段热时间代替能量截止)在两个变量分别逼近。用 $(1+\lambda)^5$ 的加权误差，正移 $E$ 后仍不增；对单位带的二次上界足够求和。也可自始至终只在原格作用两端相同的有界谱函数，再验算其超积。

在[有限频率逼近](thin.md#减至有界物理频率)中，相应实时间共轭变为
$$
          e^{it(H+E)} A(f(t,\cdot)) e^{-it(H+E)} .
$$
两端的常数相消，只有辅助截止变成 $\rho_B(H+E)$。它在 $H\le B-E$ 上仍为一，故同样的图界及 Duhamel 误差使它在固定能量输入上可撤。详细地，先固定角度与精度，对原输入及加常数 $E$ 后的带上限同时选足够大的 $B$；再用同一份时间 Riemann 和、同一热多项式和指数截断。每个展开项都按 (2) 精确传递。最后使误差趋零，得到 (1) 第一式对生成酉及伴随成立。各像均约化，故对 $\mathcal M$ 全部成立。这里不需要真时间的一个未涂抹点算子存在。

## 不同副本的正交

$\mathcal K$ 的零能量空间只有原真空。确实对固定 $W$，用欧氏插入与其远时间反射读
$\langle W\Omega,e^{-uH}W\Omega\rangle$。在格点上先减去均值，由[远处制备中的六面上界](far.md#零质量的最后一段)，$W$ 的各坐标近反射范数一致有界。故由[正间隙比较](../../../ising-to-o-n/work/continuity/prediction.md#结论)，相减后的配对为 $O_W((1+u)^{-1})$。按正谱和稠密性得到零能量结论。

固定相同的 $p,q$。由 (2) 对 $W$ 和 $W^*$ 同时成立，$I_\alpha^* I_\beta$ 在 $\mathcal K$ 上与所有正时间词交换，特别与时间半群交换。于是 $I_\alpha^* I_\beta\Omega$ 为真空的倍数。该倍数为 $\langle\xi^\alpha,\xi^\beta\rangle$，$\alpha\ne\beta$ 时由远处制备为零。$\Omega$ 对 $W$ 的循环性遂给 $I_\alpha^* I_\beta=0$。

最后对 $q=1$ 的 $\xi^\alpha$，$U_{\rm int}(s)$ 的期望为 $e^{is}$，原真空中为一；任意 $\mathcal M$ 的算子在两者上期望相同。这也说明，若仅在固定读数的循环空间证明[多尺度截断荷的强极限](average.md#连续空间与全局生成元)，不能把该等号以相同次序扩至全部格距依赖的低能读数。零质量时在 $\mathcal M$ 中即使再加上时空平移群也仍有这一障碍。
