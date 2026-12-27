# 两根分离时在反读估计中保留磁窗二荷

**研究推导，待复核。** 用[旧点响应的无权变化](variation.md#两根之间的积分)的 $N=3,4$、周期端点极限及宽二荷纪录。各根在同一固定倍数盒中，$\rho$ 取纪录所用的指数。写
$$
     s=1\vee|i-y|_\infty,\quad
     B_s=\max_{1\le l\le s}(l/s)^\rho b_l,\quad
     g=g_R,\quad b=b_R,\quad k=K(i,y).
$$
保留该文 $J(i,y)$，$i\ne y$。有
$$
 \boxed{\quad
    J(i,y)\lesssim_\epsilon
       R^\epsilon (k\sqrt g)^{3/4}
            [b(k+g B_s+g b)]^{1/5}
            [G(i,y)b\sqrt g]^{1/20}+R^{-10}.
       \quad}                                                       \tag{1}
$$
$R^{-10}$ 可换任意负幂。关键只在两份场指数上取小参数，固定阶取回同号腿。

## 取回实际的同号腿

沿用[余图角平面](variation.md#在余图的角平面加场)的 $A,L,C_j$。对 $0<t\le1$，与该文 (2) 同样有
$$
               LA\le t^{-5/4} A^{3/4} C_3(5t)^{1/5}
                                                  C_{-2}(5t)^{1/20}.
$$
因为带场的一枚正腿及 $2i-y$ 两项的未归一矩都至少为 $t$ 乘所用零场插入。令 $t=R^{-\epsilon/4}$，逆预算费用仍按该页吸收在小幂中。$A$ 的积分不变。

给 $C_3(5t)$ 接回旧桥，保留上界 $\langle z_i^4\bar z_y^2 e^{5t(z_F+\bar z_F)}\rangle$。取任给 $M$，只需展开到足够大的固定阶。确实每一标签的坐标模至多一，$F$ 的实轴矩有固定次高斯上界，Taylor 余项绝对均值至多 $C_n t^n$，$n$ 可依赖 $\epsilon,M$。这里模至多一指两个真点的腿。类似地给 $C_{-2}(5t)$ 接回平面外的旧桥，使用两块格条件后，只需展开
$$
               G(i,y)\,\langle \bar z_i^2\bar z_y
                                          e^{5t(z_F+\bar z_F)}\rangle .
$$
常数已吸收。两个余项都可取 $O(R^{-M})$。

第一份指数的各项保留
$\langle z_i^4 \bar z_y^2 z_F^n\bar z_F^{n+2}\rangle$。由[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)逐个从 $z_F$ 与真空抽对，伙伴只能为 $y,F$。抽到 $F$ 的费用 $G(F,F)\lesssim1$，抽到 $y$ 的费用 $G(y,F)\lesssim\sqrt g$。于是只须估计
$$
       g^{j/2}\left\langle z_i^4
                    \bar z_y^{\,2-j}\bar z_F^{\,2+j}\right\rangle,
                    \qquad 0\le j\le2 .
$$
再将两枚 $\bar z_F$ [共同抽出](../../xy-cft/endpoint/groups.md#共同交换)，两伙伴都只能是 $i$。由[一枚磁窗 (3)](../offdiagonal/window.md#把窗当作单腿)，这两枚付 $C b$，剩余二荷依次至多 $k,C\sqrt g B_s,C b$。所以三项之和至多 $C b(k+g B_s+g b)$。第二份指数同样抽去多余的 $F$ 对后，只须估计
$\langle\bar z_i^2\bar z_y z_F^3\rangle\lesssim b\sqrt g$，先抽 $y$ 即可。这证明 (1)。

## 一个环带上的负幂范围

当 $s\asymp R$，$B_s\lesssim b$、$k\lesssim b^2$、$b\lesssim g$，于是
$$
             J(i,y)\lesssim_\epsilon
                         R^\epsilon b^{39/20}g^{13/20}+R^{-10}.
$$
取真起点 $y$，终窗 $0\le f\le F$ 且 $G(y,f)\gtrsim\sqrt g$。在真实普通桥上
$$
 \boxed{\qquad
   \mathbb E_{y,f}\int_{cR\le|I_t-y|\le CR}
      \left|\frac d{dt}\frac{G_{q_t}(y,f)}{G(y,f)}\right|dt
      \lesssim_\epsilon R^{3+\epsilon} b_R^{39/20}g_R^{-7/20}
                    +R^{-5}.
          \qquad}                                                  \tag{2}
$$
证明按[起点变化 (3)](variation.md#两种用途)。若沿该列
$R^3 b_R=R^{p_0+o(1)}$、$R^3 g_R=R^{x_0+o(1)}$，右端主幂为
$(39p_0-7x_0-36)/20+\epsilon$。特别 $p_0=9/8<x_0$ 时存在严格负幂。$p_0=x_0=9/8$ 时仍只有任给小幂。

上式控制的是旧起点响应在整条真路经过该远环带时的总变差。对首达点的反向对数变化，[反读 (4)](variation.md#两种用途)也可用 (1)，但逐个入口直接求和还有额外的层面计数。此处未把 (2) 写成首达点自身的上界。
