# 正场同号二点在所有中间宽度的定标

**研究推导，待复核。** 取三维临界自由 XY，假设[非零全格距极限](../normalization.md)。写 $g_r=G(0,re_1)$ 为复二点，$a_r=\sqrt{g_r}$，$b_r$ 为二荷二点平方根，$d_r=b_r/g_r$。对 $x,y$ 设 $l=1\vee|x-y|_\infty$。令 $M(x,y)=\langle z_x z_y\rangle_h$。

## 结论

1. 全格齐次正场，$m$ 为磁化。只要 $m\le\epsilon_0 a_s$，对 $l\le s$ 有
$$
              M(x,y)\le C m^2 d_s/d_l .                            \tag{1}
$$
2. 对[任意外场](face.md)的有限子图，$w=W_{\lfloor R/2\rfloor}\le\epsilon_0 a_s$，$s\le R/20$，$x,y\in Q_{\lfloor R/8\rfloor}$。对 $l\le s$ 有
$$
              M(x,y)\le C w^2 d_s/d_l .                            \tag{2}
$$
3. 在 $Q_R$ 外全正固定，或者全格齐次场 $h\ge c_1/(R^3 a_R)$ 时，同一内盒上有
$$
              M(x,y)\ge c g_R d_R/d_l .                            \tag{3}
$$
若再有标准柱曲率一致有界，取正固定边界或 $h\asymp 1/(R^3 a_R)$，则 $M(x,y)\asymp g_R d_R/d_l$，从同点直到宏观间距。常数与两个点的选择无关。

## 一个局部比较

先在全格任一非负场中计算。把全部场接到共同自由点 $\star$，写 $G_h(x,z)=\langle z_x\bar z_z\rangle_h$，$m_x=G_h(x,\star)$，$H_{ij}(x)=\langle z_x^2\bar z_i\bar z_j\rangle_h$。假设 $l$ 充分大，$x+Q_{8l}$ 中磁化均与 $m_*>0$ 可比，且 $m_*\lesssim a_l$。则
$$
             M(x,y)\lesssim [M(x,x)+M(y,y)]/d_l .                  \tag{4}
$$
这是[单段裂腿 (4)](../pole/split.md#二荷纪录处的一段)的变式，远点均改为 $\star$。该处的一访分母在此由两枚普通近腿的三点下界产生。

在 $E_0=x+4l e_1+Q_l$ 取点。对 $u=x,y$ 分别写 $W_z=H_{\star z}(u)$。若 $z,z'\in E_0$ 且 $|z-z'|_\infty\ge\delta l$，则
$$
     c_\delta g_l b_l m_*
            \le H_{zz'}(u)m_u
            \le W_z G_h(u,z')+ W_{z'}G_h(u,z).
$$
第一步先用 Ginibre 撤场，再用[分离三点下界](../../embedding/association/harmonic-bridge.md#结论)，第二步用[同号三角](../../large-charge/collisionlimit.md#两条格点比较)。又 $G_h(u,z)\le G_0(u,z)+m_um_z\lesssim g_l$，所以不满足 $W_z\ge c'_\delta m_* b_l$ 的点集直径至多 $\delta l$。取 $\delta$ 充分小，对两种 $u$ 同时保留，所得 $E$ 仍有 $|E|\gtrsim l^3$。

令 $F_{zt}=C(\star+z-u-t)$ 为增广图上的磁矩。普通 Wick 给
$$
     F_{zt}\le C m_* (G_0(z,t)+g_l),\qquad
            \sum_{t\in E}F_{zt}\lesssim m_* g_l |E| .
$$
对[任意背景开迹](../../switch/background.md#定理)取背景 $\star-u$，从 $\star$ 至 $u$。核心核的分子依次为 $M(u,u),M(u,z),W_z,F_{zt}$，分母统一为 $m_u$。在每个访问点 $z\in E$ 计权 $1/W_z$，用一访、二访及 Cauchy 得
$$
  \left(\sum_{z\in E}M(u,z)\right)^2
       \le 4 M(u,u)\sum_{z,t\in E}M(u,z)F_{zt}/W_z
       \le C M(u,u)\frac{|E|}{d_l}\sum_{z\in E} M(u,z).
$$
这些式子在有限盒中先作，固定各点后送穷竭。最后对
$M(x,y)m_z\le M(x,z)m_y+M(y,z)m_x$ 作 $E$ 平均即得 (4)。有界宽度直接用[邻点换位](../../embedding/energy.md#有界电荷的局部换位)。

## 让磁化局部可比

对齐次场，直接将[层内同点二荷](planar.md#从一枚真实场腿消去二荷上界的对数)代入 (4) 得 (1)。对 (2) 可先增边增场至[六个半空间](face.md#半空间之和)的全格场 $H$。只需考虑 $l\le s/100$，其它 $l$ 用 $M(x,y)\le m_xm_y$ 即可。

在距 $x$ 可比于 $s$ 的位置加一枚边长 $\lfloor s/5\rfloor$ 的均匀概率窗 $f$，取中心 $x+s e_1$。新场为 $H'=H+t f$，$t=w/g_s$。由正场磁化次可加和横向核上界，在 $x+Q_{8l}$ 及 $f$ 窗内磁化至多 $w+C t g_s\le Cw$。因 $\epsilon_0$ 足够小，横向核在两窗间至少 $c g_s$。故 Ward 公式给 $x+Q_{8l}$ 中的新磁化至少 $c t g_s=c w$。

现在只须控制添加小窗后 $u=x,y$ 的同点二荷。以 $B_u$ 表示[指定两腿的切口量](face.md#通过一个中间端换位)，按端点选择并逐路撤场，
$$
   \langle z_u^2\rangle_{H'}
    = B_u^{H'}(H',H')
    \le B_u^{H}(H,H)+2t B_u^{H}(H,f)+t^2 B_u^0(f,f).
$$
由[半空间和的单腿及双腿上界](face.md#半空间之和)，三项依次至多
$$
             C w^2 d_s,\qquad C t w b_s,\qquad C t^2 g_s b_s .
$$
故新同点二荷仍至多 $C w^2 d_s$。用 (4) 再由 Ginibre 返回原图即得 (2)。

## 外部的两枚软腿

为证 (3)，取足够大固定 $L$，在距内点分别约 $L R$、$L^2 R$ 的外部两枚边长 $R$ 立方体放入场 $t(f+f')$，$f,f'$ 为均匀概率，$t=c_2/a_R$，$c_2>0$ 充分小，使此场逐点不超过所给齐次场或正固定边界。按[两枚近腿的点态下界](../pole/lattice.md#结论)，两枚外腿 $i,j$ 分别取自两窗时
$$
      \langle z_x z_y\bar z_i\bar z_j\rangle_0
                                  \gtrsim_L g_R b_R/d_l .
$$
将正场分子的展开只保留这组正项，分母由普通 Wick 至多为常数。乘 $t^2$ 即得 (3)。最后，若有标准柱曲率界，由[自然半径的双边比较](natural.md#去掉对数)有 $m,w\asymp a_R$，故 (1)、(2) 可取 $s$ 为 $R$ 的充分小固定倍数，较大 $l$ 用磁化乘积收尾。
