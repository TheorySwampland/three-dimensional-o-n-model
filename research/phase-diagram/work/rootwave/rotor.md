# 旋转多荷矩阵与实场的联合插值

研究推导，待复核。三维最近邻单位球面，固定 $N\ge3$。用实反对称矩阵 $A$ 表示时间键上的化学势，作用矩阵为 $\exp(\mathrm i A)$，改为负号不影响结论。写 $\mathcal P(A,H)$ 为同时加实场 $H$ 后相对普通零场的体增压。正交化 $A$ 即得[多荷实场压强](../../../ising-to-o-n/work/continuity/charge-direction.md#定理)的记号，$p(h)=\mathcal P(0,H)$，$h=|H|$。

本文先给出矩阵的插值式，再说明如何只用**实场垂直于全部电荷平面**时的零压区给出切向的上界。下界另用带场的有限时间矩阵元。

## 正交群中的插值

对 $A_0,A_1$ 及 $0\le s\le1$ 置
$$
 \begin{aligned}
   G_j&=\exp(\mathrm i A_j),\qquad C=G_0^{-1/2}G_1G_0^{-1/2},\\
   G_s^\#&=G_0^{1/2} C^s G_0^{1/2},\qquad
   A_s^\#=-\mathrm i\log G_s^\# .
 \end{aligned}
$$
取正定 Hermite 矩阵的主幂。$G_s^\#$ 正定且复正交，所以 $A_s^\#$ 为实反对称矩阵。对所有实场 $H_0,H_1$，
$$
 \boxed{\quad
    \mathcal P(A_s^\#,(1-s)H_0+sH_1)
        \le(1-s)\mathcal P(A_0,H_0)+s\mathcal P(A_1,H_1).
     \quad}                                                         \tag{1}
$$
未要求两化学势矩阵对易。特别对固定个数的凸组合，若各 $A_j$ 的范数至多为 $C_0\delta$，各 $|H_j|\le C_0\delta^2$，$\delta\downarrow0$，则在任一温度紧区间，
$$
       \mathcal P(\mathbb E A_j,\mathbb E H_j)
           \le \mathbb E\mathcal P(A_j,H_j)+O(\delta^4).             \tag{2}
$$
$\mathbb E$ 指所给权的加权平均。

先取任意固定有限周期截面。记 $K$ 为无场无偏移一步层转移，层内作用各半，$M_H$ 为一层的 $\exp(\sum_i H\cdot s_i)$ 乘法。记 $\Pi$ 为层自旋的共同实正交转动的酉表示，在每个有限维不变块延到复正交群。选择转动号使一步正转移为
$$
                       M_H^{1/2} K\Pi(G)M_H^{1/2}.
$$
$K$ 同所有转动对易。对平面直和形式，这只是[总荷谱表示](../../../ising-to-o-n/work/continuity/charge-direction.md#一有限体积及下界)给每个整数荷向量乘对应的实正指数。一般矩阵由同时转动所有自旋得到。

先把 $K$ 截到正本征值的有限组完整本征空间，所得为 $K'$。这些空间因紧性有限维，按实转动不变。其表示在复正交群上的具体延拓可将层函数投到有限总次数球谐空间，使投影在所取空间上单射。这是因为球谐投影强趋于恒等且对易于转动。所得子空间对实无穷小生成元不变，故对所用的复指数亦不变，且 $\Pi(G^{1/2})$ 正自伴，$\Pi(G^{\mathrm i t})$ 酉。用该延拓对
$$
      \Pi(C^{z/2})\Pi(G_0^{1/2})
                      (K')^{1/2} M_{(1-z)H_0+zH_1}^{1/2}
$$
在 $0\le\Re z\le1$ 用三线引理。两边界的范数分别为端点转移范数的平方根，因左端和右端的纯虚部分均酉。实 $s$ 处范数平方为 $G_s^\#$ 的转移范数。送截断渐增至全部正本征空间，在各个正转移上是二次型单调恢复，范数因而恢复。取对数、除以截面积再送体极限，即得 (1)。

对小矩阵，$A_s^\#=(1-s)A_0+s A_1+O_{C_0}(\delta^3)$。可直接用矩阵幂级数，二次项因同时取负会使 $G_s^\#$ 取逆而消失。说明这一误差只付 $O(\delta^4)$ 的压强。任意两个相距 $O(\delta^3)$ 的所用小矩阵，按 (1) 的曲线从第一个出发到第二个，把曲线参数从一延至 $\delta^{-2}$。沿此段仍有 $A^\#=O(\delta)$，因为 $\|\log C\|=O(\delta^3)$。场保持不动，增压在 $[0,C'\delta^2]$，由[转移的取模界](../../../ising-to-o-n/work/continuity/charge-direction.md#一有限体积及下界)得出。以延长段的端点用 (1) 控制第二点，权 $\delta^2$ 恰给 $O(\delta^4)$。互换两矩阵同理。逐次合并固定个数项得 (2)。

## 有序实场下的横向扰动

以下固定有序逆温度，写 $m=m_*(\beta)$、$\rho=\rho_*(\beta)$、$\lambda=m/\rho$。令 $n$ 为单位向量，矩阵 $A$ 此后表示**除去了 $\sqrt{\lambda h}$** 的无量纲化学势，满足 $An=0$。取 $w\perp n$。当 $\|A\|<1$ 时，
$$
 \boxed{\quad
  \mathcal P(\sqrt{\lambda h}\,A,h(n+h^{1/4}w))
       = p(h)+\frac{m h^{3/2}}2\,
                      w^{\mathsf T}(I+A^2)^{-1}w+o(h^{3/2}).
      \quad}                                                       \tag{3}
$$
余项在 $A,w$ 的内紧集一致。$w$ 可同时在多个具有不同转速的平面上有分量。这里不假设多种偏移同时存在时关于横向场的 Lee–Yang 性质。单平面另有[横向场的单调割线](tangent.md#小于真实质量时的横向场)。

## 让每一份场落在各自的零压区

固定 $\|A\|<a<1$。在 $n^\perp$ 内正交分解 $A=\sum_j u_j T_j$，$T_j$ 为不同平面的单位转动。取 $A_\sigma=\sum_j a\sigma_j T_j$，$\sigma_j$ 为独立的正负号，均值 $u_j/a$。记 $P$ 为这些平面之和的正交投影，则 $A_\sigma^2=-a^2P$。令
$$
          \zeta=(I+A^2/a^2)^{-1}w,\qquad
          z_\sigma=\zeta+a^{-2}A_\sigma A\zeta .
$$
于是
$$
         \mathbb E z_\sigma=w,\qquad
         \mathbb E A_\sigma z_\sigma=0,\qquad
         \mathbb E|z_\sigma|^2=w\cdot\zeta .
$$
中式因 $P A=A$，最后一式将平方展开即得。置 $\varepsilon=h^{1/4}$，
$$
      C_\sigma=A_\sigma+\varepsilon
           [n(A_\sigma z_\sigma)^{\mathsf T}
                       -(A_\sigma z_\sigma)n^{\mathsf T}].
$$
这些矩阵的平均数仍为 $A$，且
$$
                   C_\sigma(n+\varepsilon z_\sigma)=0
$$
严格成立。$\|C_\sigma\|\le a+O_a(\varepsilon)$，故由[真实质量的等价式](pole.md#结论)及[正交平面合并](../../../ising-to-o-n/work/continuity/charge-sum.md#定理)，在充分小的 $h$ 上
$$
      \mathcal P(\sqrt{\lambda h}\,C_\sigma,h(n+\varepsilon z_\sigma))
                       =p(h|n+\varepsilon z_\sigma|).
$$
由 $p'(h)\to m$，用 (2) 取 $\delta=\sqrt h$ 给出 (3) 的上极限至多为将逆阵改成 $(I+A^2/a^2)^{-1}$ 后的系数。令 $a\uparrow1$ 得上界。

## 有限时间的下界

仍先取固定截面，面积 $S$。在实场 $hn$ 中以一步转移的真空向量作两端，真空首值归一为一。在中间 $d$ 步加 $\sqrt{\lambda h}A$ 和横向场 $s w$，端层的附加场只取半权。记相应矩阵元为 $D_{S,d}(s)$。时间偏移对易于未扰动转移，且真空在所有这些转动下不变。因此与[单荷矩阵元 (9)](../../../ising-to-o-n/work/continuity/charge-mass.md#三固定层数的双荷源)相同，
$$
 D_{S,d}(s)=\left\langle
    \exp\left(s\sum_{l=0}^d b_l\sum_y
                 [e^{\mathrm i l\sqrt{\lambda h} A}w]\cdot s_{l,y}
                                  \right)\right\rangle_{hn}.
$$
$b_0=b_d=1/2$，其它 $b_l=1$。可先对实转角作层间换元，再解析延拓。由转移算子范数上界，
$$
     \mathcal P(\sqrt{\lambda h}A,hn+s w)-p(h)
             \ge\limsup_{S\to\infty}\frac1{dS}\log D_{S,d}(s).
$$
此处 $s$ 在实轴。取 $d=\lceil b/\sqrt h\rceil$，$b>0$ 暂固定。转动后的场系数模至多为常数 $C_b$，且始终垂直于 $n$。由[球面锥管](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)，在 $|s|<c_b h$ 无零点。先在有限时间周期上使用再取极限即可，因场的支撑有限。对数的实部上界为 $C_b d S h$，由逐构形取模。反向所有横轴使它是偶函数。由圆盘系数估计在 $s=h^{5/4}$ 截到二次，余项除以 $d S$ 后为 $O_b(s^4/h^3)=O_b(h^2)$。

二次系数先按固定 $h,d$ 送截面积趋于无穷，由[正场的一致指数尾](../../../ising-to-o-n/work/ising-ii/positive.md#加权旋转)即可逐项收敛。记 $w_j$ 为各转动平面上的投影，余下部分也列作一项，令 $u_j=0$。除以 $d S$ 后的二次项为
$$
      \frac{s^2}2\sum_j |w_j|^2\sum_{x\in\mathbb Z^3}
            T_h(x)e^{u_j\sqrt{\lambda h}\,x_1}
              \frac1d\sum_{l:\,0\le l,l+x_1\le d} b_l b_{l+x_1}.
$$
转动内积先给双曲余弦，位移反射后可改写如上。最后一个权与一之差至多为 $C(1+|x_1|)/d$。由[平面谱及原子](pole.md#一次涨落修正看见最慢模)，这一差所付的整个二次项至多为 $C h^{3/2}/b$，因为 $\|A\|$ 与一保持固定距离，指数矩可带任意固定多项式权。去掉该权后，
$$
       h\sum_x T_h(x)e^{u_j\sqrt{\lambda h} x_1}
                                      \longrightarrow\frac{m}{1-u_j^2}
$$
见[真实质量内的偏移和](tangent.md#小于真实质量时的横向场)。先送 $h\downarrow0$ 再送 $b\to\infty$，给出 (3) 的下界。所有步骤允许在 $\|A\|<1$ 内紧集及有界 $w$ 上取变化的参数，故有所述一致性。
