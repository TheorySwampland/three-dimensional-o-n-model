# 一个窄能窗的投影余量

**条件定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$。把[两列轴谱试验及高阶取等](packet.md)合并成一个非负积分。只要求一列宽度趋零，无需预设低能端、二点幂、全场伸缩或 W。这里仍缺由原格角势平静推出这一积分上界的证明。

## 同一份试验

记 $E_-$ 为开过去锥 $t+|x|<0$ 的形式自伴磁词真空向量的实闭包，$A_-$ 为其中第一分量过去时间轴的实一次空间。对 $L=A_-,E_-$ 用实投影 $p_L$，记
$$
   q_L(x)=\|x\|^2-\|p_Lx\|^2-\|p_L(ix)\|^2,\qquad
   x_{r,\epsilon}=\frac1{(H-r)^2+\epsilon^2}\phi^1(0)\Omega ,
                  \qquad 1<r<2 .
$$
这里 $\phi^1(0)$ 只在应用谱乘子后理解。由[时间轴谱](outer.md#判据) $m(E)dE$ 及 $m(E)\le C(1+E^2)$，每个正宽度的向量有有限范数。只需在[整段平静集](past.md#整段取等与纯不动场)中的每个场上要求
$$
 \boxed{\qquad
     \liminf_{\epsilon\downarrow0}
            \epsilon^2\int_1^2 [q_{E_-}(x_{r,\epsilon})]_-\,dr=0 .
 \qquad}                                                           \tag{1}
$$
$[a]_-=\max(-a,0)$。宽度列可依赖场。则[连续的严格单调量](half.md#恢复接触项和严格性)满足
$$
           D(S_1P)\ge D(P),
    \qquad D(S_1P)=D(P)\quad\Longrightarrow\quad
         P\text{ 伸缩不动，若非白噪声则全词共形}.                      \tag{2}
$$
另给[选择定理](order.md#选择定理)的势、端点和访问假设，即得 W 和全词共形。若只做二点部分，(1) 可用 $q_{A_-}$，全词版只须留给无接触且 $1<2\Delta<3$ 的纯幂二点场。对全词版亦可只保留总角荷 $\pm1$ 部分，其余扇区与测试向量复正交。

## 用正时间尾取得一个 Poisson 差

对非白场先说明[单边谱的对数可积条件](outer.md#只看两份实投影和窗的范数)必成立。若不成立，$A_-$ 在轴一次空间里实稠密，所有伸缩下也一样。因平静集伸缩不变，可换到一份 $m(E)$ 在 $1<E<2$ 上有正下界的伸缩。此时 $q_{E_-}(x_{r,\epsilon})=-\|x_{r,\epsilon}\|^2$，在 $5/4<r<7/4$ 有平方范数至少 $c\epsilon^{-3}$，与 (1) 冲突。

取[外因子](outer.md#只用二点作因果分解) $w$，$|w(E)|^2=\pi m(|E|)$，$w$ 在下半平面解析且 $|w(z)|\le C|1+iz|$。置全轴偶函数 $m_0(E)=m(|E|)$，$F=\log m_0$。在 $\epsilon>0$ 定义两份概率核
$$
     P_\epsilon(E)=\frac{\epsilon}{\pi(E^2+\epsilon^2)},\qquad
     T_\epsilon(E)=\frac{2\epsilon^3}{\pi(E^2+\epsilon^2)^2}
                       =P_\epsilon-\epsilon\partial_\epsilon P_\epsilon .
$$
结论是对 $1\le r\le2$ 一致有
$$
 \boxed{\quad
    \frac{2\epsilon^3}{\pi}q_{A_-}(x_{r,\epsilon})
          =e^{(P_\epsilon*F)(r)}-(T_\epsilon*m_0)(r)
                                   +O_P(\epsilon^{3/2}) .
 \quad}                                                             \tag{3}
$$
误差中的 $P$ 表示固定场，不是 Poisson 核。

确实，按[正时间截断 (3)](packet.md#两侧时间尾)，以
$$
      f(t)=\frac1{2\pi}\int_0^\infty
             e^{-itE}\frac{w(E)}{(E-r)^2+\epsilon^2}\,dE
$$
记二次范数中的逆变换，则
$$
        q_{A_-}(x_{r,\epsilon})=4\|\mathbf1_{t>0}f\|_2^2
                                             -\|x_{r,\epsilon}\|^2 .
$$
在 $f$ 中把积分扩到全频轴，误差的 $L^2$ 范数有界，因负频率距中心至少一，$|w(E)|\lesssim1+|E|$。扩后的逆变换在正时间恰为
$$
          (2\epsilon)^{-1} w(r-i\epsilon)e^{-itr-\epsilon t}.
$$
用下半平面的留数即可。严谨地先在盘中作[有界径向内缩](resolvent.md#为什么一根柱足够)，再在实轴用 $L^2$ 极限撤去；内点值直接收敛。由外因子公式，$|w(r-i\epsilon)|^2=\pi e^{(P_\epsilon*F)(r)}$。故平方范数为 $|w(r-i\epsilon)|^2/(8\epsilon^3)$，恢复正频积分至多损失 $O_P(\epsilon^{-3/2})$。第二项乘 $2\epsilon^3/\pi$ 后恰为 $T_\epsilon$ 对正频率的卷积值，扩到负频率只多 $O_P(\epsilon^3)$，即得 (3)。

## 分布形式的法向导数

令 $B=P_\epsilon*F$。由 Jensen 不等式和指数函数的切线下界，
$$
     e^B-T_\epsilon*m_0\le e^B-e^{T_\epsilon*F}
             \le e^B(B-T_\epsilon*F)=\epsilon e^B\partial_\epsilon B .
$$
在 $[1,2]$ 上 $B$ 一致有上下界，因为 $F$ 在该段附近有界，且 $\int |F(u)|/(1+u^2)du<\infty$。由 (1)、(3) 及 $q_{E_-}\le q_{A_-}$，沿一列宽度有
$$
            \int_1^2[\partial_\epsilon(P_\epsilon*F)]_-\,dr\to0 .
$$
故对 $\psi\in C_c^\infty((1,2))$ 非负，
$$
     0\le \lim_{\epsilon\downarrow0}\int
                 \psi(r)\partial_\epsilon(P_\epsilon*F)(r)dr
        =\frac1\pi\int_{\mathbb R}F(r)\operatorname{pv}\!\int
                       \frac{\psi(b)-\psi(r)}{(b-r)^2}\,db\,dr .       \tag{4}
$$
右端限值存在，故不依赖所选宽度列。将核移到 $\psi$ 上，减去相同点值，近端用对称二阶差，远端用 $C_\psi/(1+r^2)$ 作为积分后的上盖即可。

对每个伸缩场应用 (4)，$F$ 只在能量变量中作正比例换元再加常数。故 (4) 对支在正半轴内的任意非负紧支光滑测试都成立，用区间的有限覆盖和单位分解即可。写 $G(s)=\log m(e^s)$，在 (4) 中取 $\psi(r)=\chi(\log r)$ 于 $r>0$，其余取零。则
$$
                \mathcal L G\ge0\quad\text{在分布意义下},\qquad
  \mathcal L\chi(s)=\int_{\mathbb R}
    [\chi(s+v)-\chi(s)-v\chi'(s)]\frac{\cosh v}{\sinh^2v}\,dv .
                                                                    \tag{5}
$$
确实先将 $\psi$ 偶延拓，右端加倍。正负两种符号下分别用 $|r|=e^s,\ |b|=e^{s+v}$，对应核为
$$
                   \frac{e^v}{(1-e^v)^2}+\frac{e^v}{(1+e^v)^2}
                                       =\frac{\cosh v}{\sinh^2 v}.
$$
主值从线性变量换到对数变量时，两端截断宽度之比趋一，对一次项无余量。常数因子 $1/\pi$ 对符号无影响。

## 有跳点时的严格单调量

这里不必先将 $m$ 证明为光滑。给 (5) 的 $G$ 作紧支非负光滑近似单位卷积，得 $G_j$，支撑半径取小于一。则 $G_j$ 光滑不减，$\mathcal L G_j\ge0$ 逐点，因 $\int |G(s)|e^{-|s|}ds<\infty$，可将卷积通过算子。令
$$
 L_j(s)=\log\left(c_0+8\pi\int_{-\infty}^s
                                    e^{2v+G_j(-v)}\,dv\right),
               \qquad K(v)=\log\coth(|v|/2).
$$
由于 $G(-v-1)\le G_j(-v)\le G(-v+1)$，上述积分有限，$L_j$ 被[接触质量公式 (7)](half.md#恢复接触项和严格性)的 $L_P$ 上下固定平移并添固定常数所夹，且局部一致趋于 $L_P$。确实逐点极限用支配收敛，换元后每个 $L_j$ 仍有二的 Lipschitz 界。用该文 (8) 及其截断极限，$K*L_j$ 凸，故 $K*L_P$ 凸。

严格性也可直接保留。若 $G$ 不几乎处处仿射，在每个给定的 $s$ 处可选 $t_1,t_2<0$ 和 $v\ne0$，使 $G$ 在 $-s-t_i,-s-t_i-v$ 四处都连续，且两个差 $G(-s-t_i-v)-G(-s-t_i)$ 不同。否则对任意固定间距 $h$，先在 $(-s,\infty)$ 选两处相距 $h$ 的连续点，再共同平移到任意另一对相距 $h$ 的连续点，所得差恒定。于是 $G(\cdot+h)-G$ 几乎处处恒定，对 $G$ 作任意平滑卷积就得仿射，矛盾。由单调性及四个连续点，取小邻域后对所有充分大 $j$ 仍有统一的比例分离。按[严格 Jensen 差](half.md#恢复接触项和严格性)只取这两片份额，即得在 $s$ 邻域内与 $j$ 无关的严格凸性下界。$G$ 仿射而 $c_0>0$ 时，常数份额与普通份额的比值不同，同样严格。

因此[连续单调量](half.md#恢复接触项和严格性) $D=(K*L_P)'(0)/\int K$ 在所有聚点上连续，满足 (2) 的不等式。等号仅余纯白或无接触纯幂二点。

## 同一窄窗恢复全部相位

现在 $m(E)=cE^{2\alpha}$，$0<\alpha<1$，取 $w(E)=\sqrt{\pi c}(iE)^\alpha$。由[纯幂时的两投影和](half.md#同一上界给高阶取等)，对每个 $r,\epsilon$ 有 $q_{A_-}(x_{r,\epsilon})=0$。因此 (1) 控制的是两份实投影平方增益之和。固定任一 $v\in E_-$，令 $u=\mathbf1_{t>0}U\Pi_{\mathcal A}v$，其中 $\Pi_{\mathcal A}$ 是向时间轴一次空间的复正交投影，$U$ 为[实半轴等距](outer.md#只用二点作因果分解)。按 (3) 所用的 $f=f_{r,\epsilon}$，有
$$
       4\left|\int_{t>0}u(t) f_{r,\epsilon}(t)dt\right|^2
                        \le \|v\|^2[q_{E_-}(x_{r,\epsilon})]_- .
$$
的确 $x-p_{A_-}x, ix-p_{A_-}(ix)$ 的 $U$ 坐标恰是正时间部分的 $2\Re f,-2\Im f$。与 $v$ 实配对时只保留它们在 $E_-$ 中的投影。用嵌套实投影的勾股式及 Cauchy 不等式即得。

故沿 (1) 的宽度列，$2\epsilon\int u f_{r,\epsilon}$ 在 $L^2(1,2;dr)$ 中趋零。由 (3) 的留数计算，它同
$$
                w(r-i\epsilon)\int_0^\infty
                            u(t)e^{-itr-\epsilon t}dt
$$
一致只差 $O_P(\epsilon\|u\|_2)$。右式趋于 $w(r)\widehat u(-r)$，因能量区间严格正、纯幂外因子连续及 Plancherel 定理。于是 $\widehat u$ 在一个开区间消失，按正时间支撑的解析唯一性，$u=0$。对每个固定 $v$ 即得[轴上压缩 (6)](outer.md#一枚窗已经决定全部轴向投影)，从而[类时相位与全词传递](projection.md#传至磁词)给出共形。$\alpha=0$ 的情形直接用[调和性判别](../axis/lower.md)。这证明 (2)。

## 每次只添一份单项词

可以把 (1) 有效地放宽。先对 $A_-$ 要求 (1)。对给定的每一份 $v=P\Omega$，其中 $P$ 是[单项词表](../modular/gain.md#一个有号平均)的一项，只对 $A_-\oplus\mathbb R(1-p_{A_-})v$ 再要求一次 (1)。**每项可用自己的宽度列**。也可以统一写成对每个附加的实直线各自要求 (1)，其中任一项已给轴上的比较。

确实二点结论由纯轴版本成立。取等后的上节证明对每个固定 $v$ 使用的恰是这个增加了一根实直线的实空间，余项平方只须控制与 $v$ 的配对。因此逐项给出 $\mathbf1_{t>0}U\Pi_{\mathcal A}v=0$，再按实线性及闭包即得到对整个 $E_-$ 的结论。无需控制一列随宽度增加词长的最优高阶词。

## 只读原格的有限 Gram 表

令 $x_N$ 为[正时间柱 (1)](resolvent.md#真实的柱向量)。在有源一槽改用
$$
                       \frac{(1+H_N)^2}{(H_N-r)^2+\epsilon^2}x_N .
$$
对固定 $\epsilon$，该乘子对 $r\in[1,2]$ 是一族按一致范数紧的有界连续函数，在无穷远有极限。可用 $e^{-H_N}$ 的多项式一致逼近，故与[真实转移磁词](../stress/heat.md#复隙与边界)的 Gram 极限正是所需配对，且对 $r$ 一致。对每个 $r$，投影平方写成 $2\Re\langle x,P\Omega\rangle-\|P\Omega\|^2$ 的上确界，另一份换成 $ix$。用含零的可数自伴词表前 $n$ 项分别取最大值。先送格距极限，再增大 $n$，负部单调收敛即可取得 (1) 的积分。最后才送宽度。若仅检验轴二点部分，则表中只用过去实轴窗即可。

在上一节的一根实直线版本，按[两份试验 (2)](resolvent.md#两份试验)只需在每个宽度下精化实轴窗与单个实系数。这里仍未由[原格割线的预算](kernel.md)取得 (1)。
