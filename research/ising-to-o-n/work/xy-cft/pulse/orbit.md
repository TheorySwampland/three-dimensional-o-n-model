# 在保球群的不变事件上仍然逃逸

**研究推导，待复核。** 三维临界自由 XY，取固定伸缩不动磁聚点 $P$。假设存在[仿射子球的共同入口律](../pairball/affine.md#结论)里的非平凡三次底荷和 $h\ge0$，对所有空间平移、正时间热步均不变，$\langle h,v\rangle=1$。这里 $v$ 是严格正单位底态。本页从[整角的逃逸 (1)](../pairball/vanish.md#归一密度的逃逸)推出只看一族**保球群不变事件**时同样逃逸。这个群包含真实平面上的平移、转动、伸缩及加镜像的圆反演。单靠角记录的位置、尺度或朝向越来越偏，不能实现这样的逃逸。

## 结论

用[保球测度 (1)](../fixed/weight.md#积分与保测变换)的坐标和[入口律 (2)](../pairball/affine.md#结论)，写
$$
 \begin{aligned}
      d\rho&=W^2\,dq,\qquad u=v/W,\qquad d\mu=u^2\,d\rho,\\
      h_a&=a^{-3}L_{1/a}h,\qquad
          \xi_a=64 e^{-C}h_a,\qquad
              p_a=\xi_a/W,\qquad F_a=p_a/u .
 \end{aligned}
$$
$v,\xi_a$ 在原图读取，除以 $W$ 后在 $\rho$ 图读取。空间仅取该荷支撑。$\rho$ 总质量无限，$u\,d\rho$、$p_a\,d\rho$、$\mu$ 和 $F_a\,d\mu$ 都是概率。记 $\mathsf G=SO_0(3,1)$，作用为 $\rho$ 图的保测复合 $U_g$，$\mathcal I$ 是对所有 $g\in\mathsf G$ 均不变的事件域，按测度代数理解。

令 $\sigma=(u\,d\rho)|_{\mathcal I}$，以 $m_a$ 表 $(p_a\,d\rho)|_{\mathcal I}$ 相对 $\sigma$ 的密度，则
$$
        \boxed{\qquad
            \int m_a\,d\sigma=1,\qquad
               \int (1\wedge m_a)\,d\sigma\longrightarrow0
                                   \quad(a\to\infty).
              \qquad}                                                \tag{1}
$$
因 $u>0$，参照律也可换成任意固定正规概率。于是有不变事件 $E_a$ 使 $p_a\,d\rho$ 在其上质量趋一，而每个固定正规概率在其上质量趋零。可取 $E_a=\{m_a>1\}$。这并未将 $p_a$ 等同于 $F_a$ 在 $\mu$ 上的密度读数。

## 先作紧旋转平均

记 $\mathsf K=SO(3)$ 为球心的稳定子，积分取概率 Haar 测度。写
$$
          \bar F_b=\int_\mathsf K U_k F_b\,dk .
$$
$u$ 在 $\mathsf K$ 下不动，故 $\mathsf K$ 在 $\mu$ 上保测。由[同心子球](../pairball/affine.md#用正底权变换)，在 $\rho$ 图中读取 $D$ 时，
$$
            P_s F_b=F_{b e^{-s}},\qquad
            P_s f=u^{-1}e^{-s(D-3)}(u f),\qquad s>0 .
$$
$P_s$ 保正、保常数、对 $\mu$ 自伴，同 $\mathsf K$ 交换，有正谱隙 $\gamma$。断言
$$
               \int (1\wedge\bar F_b)\,d\mu\longrightarrow0
                                             \quad(b\to\infty).      \tag{2}
$$
不能只对每个 $k$ 应用整角逃逸再取平均，因为截断在平均的外面。

若沿一列 $b\to\infty$ 有左边趋于 $m>0$，给定任一有界非负概率密度 $\varphi$ 于 $\mathsf K$，置
$$
 \begin{aligned}
        F_b^\varphi&=\int\varphi(k) U_k F_b\,dk,\\
        f_b^\varphi&=F_b^\varphi \min(1,1/\bar F_b).
 \end{aligned}
$$
在 $\bar F_b=0$ 处乘子取一。则 $0\le f_b^\varphi\le\|\varphi\|_\infty$，且因为截幅因子不变，
$$
          \int f_b^\varphi\,d\mu=\int (1\wedge\bar F_b)\,d\mu
$$
同 $\varphi$ 无关。对于任一固定 $A>0$，
$$
       F_A^\varphi\ge P_{\log(b/A)} f_b^\varphi
                       \longrightarrow m\quad\text{于 }L^2(\mu).
$$
这里收敛指右端，用到谱隙及对固定 $\varphi$ 的共同二阶上界。故 $F_A^\varphi\ge m$ 几乎处处。再令 $\varphi$ 支撑缩向恒等元，$F_A^\varphi\to F_A$ 于一阶，因为有界截幅后可用旋转强连续。得 $F_A\ge m$ 对每个 $A$ 成立，同[整角逃逸](../pairball/vanish.md)矛盾。

这也证明 (2) 适用于以任一固定尺度混合后的 $h$。确实若 $\lambda$ 是 $(0,\infty)$ 上的概率，把 $h$ 换为 $\int h_l\,d\lambda(l)$，由正换序仍满足全部假设，由此所得 $F_A$ 为 $\int F_{Al}\,d\lambda(l)$。

## 在不变事件上计算密度

给 $\mathsf G$ 选 Haar 归一，使 $g^{-1}0=z\in B$ 的像是
$$
                  \frac{d^3 z}{\kappa(1-|z|^2)^3},
                    \qquad \kappa=4\pi/3
$$
且正交部分用 $\mathsf K$ 的概率。这里 $B$ 是三维欧氏单位球，该体积元由[保球群变换 (2)](../fixed/weight.md#积分与保测变换)的雅可比立得。逆变换不改变 Haar，因保球群幺模。记 $\ell_g=1-|g^{-1}0|^2$，由 $U_{g^{-1}}u=\ell_g^3 u_{g^{-1}0}$，$u_z=e^{z\cdot P}v/W$，得
$$
 \begin{aligned}
          \int_{\mathsf G} U_{g^{-1}}u\,dg
            &=\kappa^{-1}\int_B u_z\,d^3z=1,\\
          \int u\,U_g p_a\,d\rho&=\ell_g^3,\qquad
                             \int_{\mathsf G}\ell_g^3\,dg=1 .
 \end{aligned}                                                       \tag{3}
$$
第二行使用 $\int u_z p_a\,d\rho=1$ 对每个 $z$ 成立。于是可取
$$
                    m_a=\int_{\mathsf G} U_g p_a\,dg .              \tag{4}
$$
确实右边不变，在 $u\,d\rho$ 下一阶可积，对任一不变非负有界 $f$，其与 $f$ 的配对等于 $\int f p_a\,d\rho$，只须把作用移到 $u$ 并用 (3)。以上积分可先取紧群段的正积分再递增。这些群并不要求在每个角样本上同时选好轨道，强连续的二阶作用给一阶连续作用及所用非负函数的可测积分。

## 一次远距离热步怎样搬动全群平均

给 $0<s<1$，将 $g^{-1}$ 作用到 $B_s(0)$，得到欧氏球 $B_{r}(z')$。定义 $k=k(g,s)$ 为保球变换使
$$
                 g^{-1}(sw)=z'+r k(w)
                                      \quad(w\in B).
$$
当 $s\downarrow0$，在保球群内有
$$
              r/s\to\ell_g,\qquad
             k(g,s)\to R_g=\ell_g^{-1}Dg^{-1}(0)\in\mathsf K .
$$
确实原点的导数为伸缩乘正交矩阵，$z'=g^{-1}0+O_g(s^2)$，上述归一映射在紧内按一阶导数收敛。按[子球算子的分解](../fixed/weight.md#任意子球及推进)，有
$$
                   U_{g^{-1}}s^D=J_{z',r}U_k .
$$
以下在 $\rho$ 图中均用对应的共轭算子。取伴随后用[任一子球的入口式 (2)](../pairball/affine.md#结论)，得精确公式
$$
        \boxed{\qquad
         P_{-\log s}\!\left(\frac{U_g p_b}{u}\right)
                   =(r/s)^3\,\frac{U_{k^{-1}}p_{br}}{u}.
                 \qquad}                                           \tag{5}
$$
有界算子式先对二阶向量验证，非负输入用递增极限。

现固定 $A$，取 $s=A/b$。每个固定 $g$ 的右边在 $b\to\infty$ 时于 $L^1(\mu)$ 收敛到 $\ell_g^3 U_{R_g^{-1}} F_{A\ell_g}$。给出连续性的细节。$p_t$ 关于 $t>0$ 在 $L^1(\rho)$ 连续，因为在任意紧段可选更大 $t_0$，用 $(t/t_0)^{D-3}p_{t_0}$。$e^{-xD}$ 在此图是一阶收缩，由[子球常数上盖](../fixed/weight.md#任意子球及推进)及对偶得到。它在一阶强连续，可先对非负同时一、二阶的输入取 $x\downarrow0$，二阶收敛和积分上界给一阶收敛，再用稠密性。保球作用在一阶强连续同理。由此右边在 $\mu$ 下依概率收敛。它的积分及极限函数的积分都恰为 $\ell_g^3$，前者由 (3) 和保积分性，后者由旋转保测。故有一阶收敛。

这个范数上盖对 $dg$ 可积。把 (5) 对整个 $\mathsf G$ 积分，得
$$
       P_{\log(b/A)}(m_b/u)
                  \longrightarrow
           \kappa^{-1}\int_B \bar F_{A(1-|z|^2)}\,d^3z
                           \quad\text{于 }L^1(\mu).                \tag{6}
$$
给定 $g^{-1}0=z$，$R_g$ 是概率 Haar 旋转，因为给 $g^{-1}$ 右乘任意旋转保留 $z$。因子 $\ell_g^3$ 正好消去双曲体积元的权。由 (2) 的固定尺度混合版本，(6) 右边随 $A\to\infty$ 依 $\mu$ 概率趋零。

若 (1) 不成立，沿一列 $b\to\infty$，$m_b$ 在某个固定正阈值以上的 $\sigma$ 概率有正下界。比较 $u\,d\rho$ 和 $\mu=u^2d\rho$，由 $0<u<\infty$ 几乎处处，故可再抽一列使 $\int(1\wedge(m_b/u))\,d\mu\to m>0$。在 (6) 左边先对输入取与一的最小值，只能变小。这时由二阶谱隙，其极限为常数 $m$，所以 (6) 右边对所有 $A$ 都至少为 $m$，矛盾。

## 可检验的必要条件

因此若此荷下 $\mathcal I$ 对 $\rho$ 仅有有限个原子且无其它部分，便不存在非负、非零、正底矩有限的上述 $h$。更一般地，(1) 要求任何给定有限批正质量原子的并，在 $p_a\,d\rho$ 下的概率都趋零。若沿某列 $a\to\infty$，$m_a$ 在 $\sigma$ 下有共同可积尾，或者 $\int m_a^{1+\epsilon}d\sigma$ 只在该列有共同上界，亦给矛盾。

这里没有证明不变事件域有限，也没有从普通真空角律的遍历性质断定 $\mathcal I$ 在非平凡物理荷上平凡。$\rho$ 是非磁支撑上的无限测度。即使轨道内可从角记录抽取一个等变双曲位置，那一份位置信息也不会出现在本页的不变事件里。
