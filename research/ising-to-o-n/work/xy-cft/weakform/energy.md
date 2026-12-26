# 一次项产生的群在物理能量域上有界

**条件定理，研究推导待复核。** 取三维零场自由 XY 在 $\beta_\chi$ 的[非零全格距磁极限 W](../normalization.md)，用[弱交换子 (1)](operator.md#两个结论)，即 $b=B/2$ 满足
$$
          |i\{b(w,Cw)-b(Cw,w)\}|
             \le K(\|w\|^2+C[w])
$$
于 $C$ 的有界谱带并。这里只设某个 $K<\infty$。记 $Z_t$ 为[楔自同构群 (1)](../modulus/criterion.md#同一个楔自同构群)，$H=P_u,\ p=P_v,\ k=P_y$，$Q=P_{y^2}=p(Y^2+R^2)$，$R=\widehat R$ 为外楔交半径。则
$$
 \boxed{\qquad
         H[Z_t\xi]\le e^{K|t|} H[\xi]\qquad
              (t\in\mathbb R,\ \xi\in\operatorname{Dom}H^{1/2}).
       \qquad}                                                       \tag{1}
$$
特别是总物理能量 $H+p$ 的形式域在 $Z_t$ 下保持。在弱交换子的相对界为零时，对任意 $\epsilon>0$ 可将 $K$ 换成 $\epsilon$，给出[质量全局对易](mass.md)的另一种证明。这里未由 W 证明有限的相对界。

## 低阶项

在 $p,R>0$ 上用 $x=\log R$，$P=-i\partial_x$。正半径上 $Z_t=e^{-itb}$。按[有界谱截断](operator.md#先截断再搬运)和任意 $\delta>0$ 下的形式不等式
$$
     C[w]\le(1+\delta) A_\tau[w]+(1+\delta^{-1})\tau^2\|w\|^2,\qquad
     A_\tau=\tau^2+2\tau b+C ,
$$
有
$$
     A_\tau[Z_t w]\le (e^{K|t|}+\epsilon)A_\tau[w]
                    +c_{\epsilon,t}(1+\tau^2)\|w\|^2
$$
对每个固定 $\epsilon>0$，这里按 $t,\epsilon$ 选 $\delta$。弱交换子若由 $K C[w]+K'\|w\|^2$ 上盖，结论相同，只需用[截断后最后一个估计](operator.md#先截断再搬运)。以 $R^{-1}\xi$ 代入[闭形式](../modular/pencil.md)，在 $p,R$ 支于正紧区间的向量上有
$$
     H[Z_t\xi]\le (e^{K|t|}+\epsilon)H[\xi]
               +c_{\epsilon,t}\big(\|\xi\|^2+\|P\xi\|^2\big) .
$$
具体地，$P R^{-1}\xi=R^{-1}(P+i)\xi$，$k^2/(4p)$ 的形式不变。常数允许依赖两个紧段。

以 $J$ 表几何酉 $G_s:(u,v,y)\mapsto(e^{2s}u,v,e^s y)$ 的生成元。按[伸缩坐标](mass.md#在距离-d-的乘积上控制导数)，$P=(Yk+kY)/2-J$。进一步指定 $Y$ 的支撑在固定紧段。于是对在这些段内、属于 $H^{1/2},k,J$ 三个域的向量，$P$ 的域条件成立，且对任意有界连续 $0\le f(h)\le h$，
$$
 \boxed{\quad
     \langle Z_t\xi,f(H)Z_t\xi\rangle
       \le (e^{K|t|}+\epsilon)H[\xi]
               +c_{\epsilon,t}\big(\|\xi\|^2+\|J\xi\|^2+\|k\xi\|^2\big).
      \quad}                                                        \tag{2}
$$
确实 $k$ 在 $Y$ 坐标为一阶导数，$Y$ 有界处可用分布导数直接计费。这个估计只对正半径留白处作出。只用第一项作为主项十分重要。

## 在两份输入上使用同一估计

按[光向复制](../copy/pair.md)可将 (2) 用于两份张量的生成元和。此处 $(p,\sqrt Q,pY)$ 是三个共同谱变量，$Y,R$ 从这些量在 $p>0$ 时换算。张量中 $(p,\sqrt Q,pY)$ 由 $p,Q,pY$ 分别求和再开方或除法得到。$pY$ 是剖面 $y$ 的生成元，群可由 $y_+$ 和 $y_-$ 两部分的群合成。$Z_t$ 被换成 $Z_t\otimes Z_t$，因它本身保持真空、楔及 $p$。

这里给出对[局部传递](../copy/window.md#保持传播范围的平滑)所需的小改动。先取 $(p,\sqrt Q,pY)$ 中闭包落在上述三个紧段内部的有界开盒 $O$。在固定 $p$ 段上 $\cos(s\sqrt H)$ 对 $pY$ 的传播速度也至多 $\sqrt{\sup p}/2$，在该文热传播中取 $f(y)=y$ 的有界光滑截断，其斜率模至多一，再用点态谱收敛即可。明确地，对传播声明中两个距离严格大于所付宽度的谱集，先用支撑仍有正余量的有界连续函数，再取强极限。$\sqrt Q$ 的传播同原文。

因此对紧支于 $O$ 的两份测试向量，可先用共同谱的光滑紧支函数在支撑上取一，再作 $F(\eta\sqrt H)$ 平滑，然后对 $G_s$ 和横移 $e^{irk}$ 在恒等元附近合成一份光滑紧支群平均。$F$ 为 Fourier 变换光滑紧支的偶 Schwartz 函数，$F(0)=1$。这些步骤在尺度足够小时保持像支于 $O$，因为横移将 $Y$ 平移、$R$ 不变，$G_s$ 将两者同倍伸缩。在平滑像上作用 $J,k$ 可移至群平均的核，作用 $\sqrt H$ 可以穿过平均只多已知伸缩因子，故 (2) 的各项都是可按[有界函数的交织](../copy/pair.md#有界连续函数)传到两份上的矩阵元。两端顺次撤去 $F$ 和群平均，前者用 $\sqrt H$ 图收敛，后者在 $J,k,\sqrt H$ 的共同图域用伸缩及平移群的协变律。这证明了传递，开盒与紧支撑之间必须留余量。

## 用固定一枚正半径的输入

有非零正半径谱，见[同一光面放两份](../copy/shape.md#找一份有正半径的状态)。故可在上节的某个 $O$ 内取一枚有紧余量的单位向量 $\eta$，属于 $J,k,\sqrt H$ 的共同域，仍用该节的平滑。任取同域中的另一枚单位向量 $\xi$，只要求 $p$ 在正紧段、$Q$ 有界。对 $\xi$ 作[光向推进](curvature.md#光向移远及推进)得到 $\xi_\lambda$，$p,Q,pY$ 均乘 $\lambda^{-1}$，$H$ 乘 $\lambda$，$k,J$ 不变。$Z_t$ 与该推进交换，因它保持真空和楔。于是对于充分大的 $\lambda$，$\eta\otimes\xi_\lambda$ 的总谱支撑始终落在 $O$ 内某个固定紧子集上，而 $J,k$ 的和作用于它的范数有界。

在两份上的 (2) 取 $f(h)=\min(h,L)$，送 $L\to\infty$。即使事先不知两项像向量在形式域，此步也由单调收敛成立。得到
$$
          H[Z_t\eta]+\lambda H[Z_t\xi]
             \le(e^{K|t|}+\epsilon)(H[\eta]+\lambda H[\xi])
                         +O_{\epsilon,t,\eta,\xi}(1) .
$$
先除以 $\lambda$ 送 $\lambda\to\infty$，再送 $\epsilon\downarrow0$。所取 $\xi$ 在真空正交补中是 $\sqrt H$ 的图核心。可先截 $p$ 再以 $\sqrt Q$ 的光滑有界段截断，按[径向截断的图收敛](curvature.md#把下界用在整条平移轨道上)逼近，随后作上述群平均使 $k,J$ 有界，$Q$ 支撑仍有上界。由闭性得 (1)，真空无贡献。
