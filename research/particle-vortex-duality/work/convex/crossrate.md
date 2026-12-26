# 大正质量下热场与两流的低频响应

**研究引理，推导待复核。** 使用原 GG 的两份[联合律 (2)](../gauge/joint.md#两份联合律)，以下的 $T,K$ 在同一物质概率上。为辨认[热磁响应的空间密度](thermaldensity.md)要把一枚流留在物理长度，另一枚流和热场放到 $1/\sqrt t$ 的长度。固定 $0<a<b$，取 $s\in[a,b]$，当前质量 $t=s/r^2$，$r\downarrow0$，选任一侧真空。用 $E$ 表该期望。由缩放定义
$$
     U_{r,x}(\phi)=\frac{T(\phi((\cdot-x)/r))}{er^2},
           \qquad K_{r,x}(\beta)=K(r^{-1}\beta((\cdot-x)/r)).
$$
$\phi$ 为径向光滑非负紧支，积分一。$v$ 是实常向量，取
$$
         \beta_v(z)=\tfrac12(v\times z)\chi(z),
$$
$\chi$ 实、径向、光滑紧支。记 $R$ 为[互补物质场](../diagonal/matter.md#横向场)，$R(\operatorname{curl}b/e)=K(b)$。

## 结论

对任意实向量窗 $h\in L^2(\mathbb R^3)$，令
$$
          B_{r,s}(h)(x)\cdot v
           =\frac1{2 e r^2}
              E[U_{r,x}(\phi)^\circ K_{r,x}(\beta_v)R(h)] ,
$$
上标圆圈表减去该变量均值。则
$$
   \boxed{\quad B_{r,s}(h)\ \longrightarrow\ c_s(\chi)P_T h
                           \quad\text{在 }L^2(\mathbb R^3),\qquad
        c_s(\chi)=\frac12\int O_\phi\,\Phi_{\beta_{e_1}}\,
                                   \Phi_{e_1\times z/2}\,d\Lambda_{\sqrt s}.
         \quad}                                                    \tag{1}
$$
[布朗闭桥](../gauge/crossover.md#结论)记号中 $O_\phi$ 是占时，$\Phi$ 是有向线积分。收敛在上述 $s$ 段和 $h$ 的任意紧集一致。还可首先把 $B_{r,s}$ 延拓到 $L^2$ 上统一有界的算子。关键是将混合二点谱除去一次零点后在低频一致取极限。

## 缩放谱

以下在缩放坐标读 $K_r=K_{r,0}$ 及局部向量 $W_r$，
$$
           v\cdot W_r(y)
                  =\tfrac12 U_{r,r y}(\phi)^\circ K_{r,r y}(\beta_v).
$$
由[有质量短距极限 (1)](../gauge/crossover.md#结论)，$W_r(0)$ 的二阶矩一致有界。普通正交作用下 $K_r$ 是极向量，$W_r$ 是轴向量。对反射正性的反线性反射，$K_r$ 要再乘负号，故此时 $K_r$ 按轴向量，$W_r$ 按极向量。确实在[单流反射等距 (6)](../diagonal/matter.md#同一个单流反射空间)中可同乘热场字符，由两份联合律公式即得。
这份联合律也是平移混合的。由[热磁混合 (1)](../gauge/ergodic.md#结论)可先取两份紧支局部字符，在支撑分开时两份联合律公式的确定二次因子分离，其余期望由热磁混合分离。再按稠密性即得。

$W_{r,1}$ 对法向 $e_1$ 的反线性反射为奇。故平移谱有一致有界密度，三个分量相同。这里用[反射奇性的有界谱 (3)](../../../ising-to-o-n/work/ward/parity.md#一次奇性与有界谱)，直接在步长足够大的固定子格上应用。该证明只使用所需反射正性、混合、支撑间距和普通平移正定性，都在缩放坐标上满足。子格谱是全谱模倒格子的推前，由非负性也给全谱的密度界。

由[互补流谱](../diagonal/matter.md#物质流谱与接触项)和[大正质量留数 (2)](residue.md#结论)，$K_r$ 的谱矩阵为
$$
       \Sigma_r(p)
          =(|p|^2 I-pp^{\mathsf T})
                 \int_{m>0}\frac{m^2}{|p|^2+m^2}d\sigma_r(m),
          \qquad
         \sigma_r=(M\mapsto rM)_*
                        \frac{\rho_t|_{M>0}}{e^2 r}.
                                                                    \tag{2}
$$
测度总质量有界，且 $\lim_{\delta\downarrow0}\limsup_{r\to0}\sigma_r((0,\delta])=0$，均对 $s$ 一致。
令 $C_r\beta(y)=E[W_r(y)K_r(\beta)]$。由交叉谱的 Cauchy 界、正交协变性及两种向量的变换，
$$
        \widehat{C_r\beta}(p)=m_r(|p|)\,i p\times\widehat\beta(p),
                          \qquad |m_r|\le C.
                                                                    \tag{3}
$$
事实上在 $p\ne0$ 处，绕轴协变及镜面给出垂直面上的唯一交错形式，实值性使径向系数为实。可先对一个可测代表按正交群作带作用的平均。$p$ 的一次因子由 (2) 给的 $\|\Sigma_r(p)\|\le C|p|^2$ 支付。对 $h(z)=r^{-3/2}\operatorname{curl}\beta(z/r)$ 有 $R(h)=e\sqrt r K_r(\beta)$，故在物理动量上 $B_{r,s}$ 的乘子正是 $m_r(r|p|)P_T(p)$，用稠密性延拓。这里及下文 $m_r$ 可依赖 $s$。

## 过到低频

证明
$$
     \lim_{\delta\downarrow0}\limsup_{r\downarrow0}
                  \operatorname*{ess\,osc}_{0<u<\delta}m_r(u)=0 .
                                                                    \tag{4}
$$
本步对 $s$ 一致。沿 $e_3$ 读时间 $l$，写三维动量为 $(q,p)$，本节 $p$ 为标量。用实径向光滑紧支的积分一函数 $\eta$ 平滑 $K_{r,2}$，记为 $L$，另取 $W=W_{r,1}$。$W$ 时间反射偶，$L$ 奇，二者的交叉谱按 (3) 为
$$
           H_r(q,p)=-i p\,m_r\big(\sqrt{|q|^2+p^2}\big)
                                            \widehat\eta(q,p).
$$
对 $X,Y\in\{W,L\}$，写 $G_{XY}(q,l)$ 为相应谱密度对 $p$ 的逆变换，即两者相隔时间 $l$ 时的空间谱。$H_r$ 对应 $G_{WL}$。所有 $X,Y$ 的谱密度皆一致有界，含 $L$ 的还在实轴沿 $p$ 快速下降。这里 $W$ 的全谱有限，故几乎每条 $q$ 上沿 $p$ 可积。取 $l_0$ 足够大，使 $l>l_0$ 时两个窗口可关于中间面分开。反射正性给
$$
      G_{WW}\ge0,\qquad -G_{LL}\ge0,\qquad
           |G_{WL}|^2\le G_{WW}(-G_{LL}) .
$$
对几乎每个 $q$ 及全部这样的 $l$ 成立。确实用任意两维空间波包平移窗，按空间频率分解即可。先取可数稠密 $l$，再用沿 $p$ 可积。

均匀地有
$$
           \int_{l_0+1}^\infty G_{WW}(q,l)\,dl\le C .
$$
确实取一枚在零附近为一的偶非负光滑紧支窗，令其沿半轴不增，将其伸长至在 $[-A,A]$ 为一，减去在 $[-l_0,l_0]$ 为一、支在 $(-l_0-1,l_0+1)$ 内的一枚固定同类偶窗。差的 Fourier 一阶范数一致有界，故与 $G_{WW}$ 的积分由全谱密度上界控制。再用 $G_{WW}$ 偶和正性令 $A\to\infty$。

另一端在 $|q|\le1$ 有
$$
         \int_D^\infty l^2 |G_{LL}(q,l)|\,dl
                              \le C\int e^{-mD/4}d\sigma_r(m)
                    \qquad(D\ge 2l_0).
$$
由 (2)，未作平滑的 $22$ 项于正时间是
$$
          -\int m^2(m^2+q_2^2)
                  \frac{\exp(-l\sqrt{m^2+|q|^2})}
                       {2\sqrt{m^2+|q|^2}}\,d\sigma_r(m).
$$
可先把 $m$ 限在紧段上，接触项支在零。两端平滑至多把 $l$ 减少 $l_0$，并多一个统一常数，因 $\eta$ 紧支。带 $l^2$ 积分后分母恰足以控制四次分子，得到所述上界。去掉 $m$ 截断用平滑后谱密度的支配收敛。

由 Cauchy 及 (2) 下的质量紧性，
$$
       \lim_{D\to\infty}\limsup_{r\downarrow0}
            \operatorname*{ess\,sup}_{|q|\le1}
           \int_{|l|>D}|l\,G_{WL}(q,l)|\,dl=0 .
$$
有界时间段的 $|G_{WL}|$ 由 $H_r$ 沿 $p$ 的一致可积性直接控制。因 $H_r$ 关于 $p$ 为奇，$H_r(q,p)/p$ 在 $0<p<\delta$ 上的本性振幅在先 $r\to0$ 后 $\delta\to0$ 时一致趋零。具体地，在 $|l|\le D$ 把 $(e^{-ipl}-1)/p$ 换成 $-il$，固定 $D$ 下误差趋零，尾部用上式。对几乎所有 $u,u'\in(0,\delta)$，可取一枚共同的 $|q|<\min(u,u')/2$，分别令 $p=\sqrt{u^2-|q|^2}$ 和 $\sqrt{(u')^2-|q|^2}$ 作比较。合法性由 Fubini 和此处光滑可逆的变量替换可知。再因 $\widehat\eta(0)=1$，得 (4)。

## 确定低频值

沿任一 $r\to0$、$s\to s_0\in[a,b]$，[有质量窗口 (1)](../gauge/crossover.md#结论)给
$$
    (C_r\beta)(0)\cdot e_1
       \longrightarrow\frac12\int O_\phi\,
                   \Phi_{\beta_{e_1}}\Phi_\beta\,d\Lambda_{\sqrt{s_0}}
                     \qquad(\beta\in C_c^\infty).
$$
取 $\beta=\beta^A(z)=(e_1\times z)\psi(z/A)/2$，$\psi$ 径向光滑紧支，在零附近为一。先送 $r$ 再送 $A\to\infty$。右侧由支配收敛给 $c_{s_0}(\chi)$。具体地，沿时长 $u$ 根在 $z$ 的闭桥对线积分先扣去根处的常量。所有这些联络的一阶导数有一致界，故线积分任一固定阶矩范数至多 $C_k u$。这可把桥分两半、后半反向，每半相对于普通布朗运动有统一密度上界，再用鞅矩和 Stratonovich 修正。若占时不为零，根距热支撑由桥的最大位移控制，或直接用 Hölder 及到达概率的高斯尾。由此根积分只多 $C(1+u^{3/2})$ 及占时的 $C u$，小时间可积，大时间有 $e^{-a u/2}$。同一估计适用于两枚截断联络同时取极限，且给关于 $s_0$ 的连续性。

由 (3)，左侧等于
$$
               \int m_r(|p|)\,
                  \widehat{\operatorname{curl}\beta^A}(p)\cdot e_1
                                     \frac{d^3p}{(2\pi)^3}.
$$
乘在 $m_r$ 上的权积分为一，绝对积分有统一上界，且 $A\to\infty$ 时集中到零。逐点使用 (3) 合法，因为此处 Fourier 逆变换绝对收敛，实际期望也连续。由 (4) 即得
$$
     \lim_{\delta\downarrow0}\limsup_{r\downarrow0}
       \operatorname*{ess\,sup}_{0<u<\delta}
                 |m_r(u)-c_s(\chi)|=0.
$$
结合全局有界性，这证明 (1)。
