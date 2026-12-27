# 终点薄壳吸收直连桥的二次修正

**研究推导，待复核。** 在[直连桥的二次型](extra.md)的三维最近邻球面、任意固定有限 $N\ge3$、偶周期磁化率端点原温度周期极限和 W 下工作。内尺度 $r$ 为 $3/2<\rho<2$ 的宽二荷纪录。使用两根弱外腿的常数形状及磁平方和，保留直接桥的全部两次时间。这里去掉[双臂终点壳](../overlap/shell.md#上界)中的直连稀疏假设。

## 记号与结论

记 $d\ell(i)$ 为格点计数乘 $r^{-3}$。在两座互离内盒取 $i,j$，内窗 $f,l$ 与这两盒保持正距。用[两枚终窗](../overlap/shell.md#先分开同臂的终窗)的实际双臂表 $\Pi(f,l)$、$m$、$b$ 及相同定标。外端可相同。令
$$
     W_{ij}(f,l)=\frac4{mb^2}
           \left[\int T^1_{i\to j}\,d\Pi(f,l)
                      +\int T^2_{i\to j}\,d\Pi(l,f)\right],
       \qquad
     W^*_{ij}(f,l)=W_{ij}(f,l)+\tfrac12 B_{ij}(f,l),
$$
$B$ 为[有界代表 (4)](extra.md#直接桥与末图的两种系数)的极化。$C_i$ 是[独立平面窗 (5)](extra.md#给两份平面窗加独立的第三色窗)的一对磁腿系数，$C(x)$ 表其任一局部弱星极限。$L(l)=\int l,\ p_y(f)=(\mathcal G*f)(y)$。有
$$
 \begin{aligned}
     W^*_{ij}(f,l)\,d\ell(i)d\ell(j)&\longrightarrow
         2\alpha C(x)\mathcal G(x-y)p_y(f)L(l)\,dx\,dy ,
               &&x=i/r,\ y=j/r,                                  \tag{1}\\
     \boxed{\qquad C(x)&\le4\alpha\quad\text{几乎处处},\qquad
                                  \alpha=1/\sqrt2 .\qquad}          \tag{2}
 \end{aligned}
$$
(1) 在分离区域按弱收敛使用。原 $W$ 仍从物理正表读取；不需给 $W^*$ 配置一条新的路径。

## 先用同一磁窗

设 $L(f)=1$，同一窗上 $u,v,y$ 为磁源标量。用[转动第二枚标签](../overlap/ordered.md#旋转第二枚二荷)的记号，角参数记作 $\epsilon$。无弱端及单弱端的 $P_0,P_1$ 不含直连项，该文 (4) 之前的计算不变。仍写
$$
   R=v+\epsilon^2u+\mathrm i\sqrt2\epsilon y,\quad
   z=p_i p_j uR,\qquad
   P(z)=K_*+4\alpha^2 c z+\alpha^2 z^2,
$$
其中 $c=\mathcal G(x-y), K_*=c^2$，$p_i=p_i(f),p_j=p_j(f)$。双弱端 $P_2$ 正是[第三色两次插入](extra.md)的 $M_2$。各式先在该页的联合聚点上计算。令 $J$ 为双臂末图上的闭圈读数，$H_{ij}$ 为双臂末图上另开内桥并顺序标记 $i,j$ 的读数，定义及常数见[有序内桥 (1)](../overlap/ordered.md#结论)。置
$$
                      J^*=J-B_{ij}(f,f)/4 .
$$
则
$$
 \begin{aligned}
 P_2={}&v^2[J^*+H_{ij}z/(p_i p_j)+\alpha^2z^2]\\
       &+vR\,W^*_{ij}(f,f)
          +Q_j(f)R^2(A_i+C_i p_i uv)
               +\epsilon^2 S(u,v,R,\epsilon) .                     \tag{3}
 \end{aligned}
$$
$S$ 为多项式，系数在所取聚点有界，不要求在全部位置上统一。

说明改动。按[同窗上的全部次数](extra.md#同一窗上的全部次数)，多出的直接桥两次标记与直接桥只经 $i$ 的修正合计
$$
        \epsilon^2 L_0+
        B_{ij}(f,f)
           \left[\epsilon^2 uv-
               \frac{(R-v-\epsilon^2u)^2}{4}+\frac{R^2}{4}\right].
$$
除去含 $\epsilon^2$ 的多项式，恰余 $B_{ij}(f,f)(2Rv-v^2)/4$，即 (3) 中两处替换。只经 $j$ 时另有 $\epsilon^4u^2$，不影响主项。闭圈的额外源对全部消去，$uvR^2$ 的系数由该页 (8) 读 $uv$ 给出 $C_i p_i Q_j(f)$，此处 $L_{ij}$ 的二次及以后系数都已消失。因此其余接合按[两枚弱端的实场平移](../overlap/ordered.md#两枚弱端与一次实场平移)不变。

在 $\Re(P_2\overline{P_1})\ge0$ 取 $\Im z>0$，$v=\pm\mathrm i$，按该页先令 $\epsilon\to0$ 使 $R\to \mathrm i\delta/p_j,\ u=z/(\mathrm i\delta p_i)$，再送 $\delta$ 到零。得到
$$
      \Re\left(v[J^*+H_{ij}z/(p_i p_j)+\alpha^2 z^2]
                                          \overline{P(z)}\right)\ge0 .
$$
比值为实常数，最高次定为一，故 $J^*=K_*,\ H_{ij}=4\alpha^2 c p_i p_j$。在 (3) 取 $\epsilon=0$ 得[同窗展开 (2)](../overlap/ordered.md#结论)，其中仅须把 $W_{ij}(f,f)$ 换成 $W^*_{ij}(f,f)$。这些读数现有逐点界，故均可按位置一次绝对误差积分。

对任意离 $i$ 和终窗有正距的非负光滑钟 $\phi$，再按[一侧热源的两个极点](../overlap/center.md#两枚正外腿)取极限，得
$$
       \int\phi(y_j)W^*_{ij}(f,f)d\ell(j)
               \simeq 2\alpha C_i\int\phi(y_j)
                                  \mathcal G(x-y_j)p_j(f)d\ell(j).
                                                                    \tag{4}
$$
为明确没有另用稀疏性，所引证明未插、插一枚外腿的前两节都只用无弱端、单弱端表。两枚外腿在不放热源时读 $A_i,C_i$ 及全接源项，放一枚热源时读上面刚得的 $\epsilon=0$ 展开。放更多热源的未定最高纯次项由相邻商上界。于是该页 (7) 中 $e_2$ 恰换成 $\gamma$ 乘 (4) 两边的差，在 $v=\mathrm i T$ 的两个相反留数分母上先后消掉 $e_4,e_2$，即得 (4)。复原 $L(f)$ 时右边另乘 $L(f)$。

## 两个终窗

在[独立第三色的计算](extra.md#给两份平面窗加独立的第三色窗)取 $u=0$，$v$ 为任意窗，$R=v+\mathrm i\sqrt2\epsilon y c$。则在同一聚点，
$$
 \begin{aligned}
    M_1&= A_i p_j(R)+U_{ij}(v),\\
    M_2&=\epsilon^2 L_0+A_i Q_j(R)
                  +W^*_{ij}(R,v)+J^*(v,v).                         \tag{5}
 \end{aligned}
$$
$U_{ij}$ 是一份在非负窗上非负的实线性读数，$J^*$ 用同窗的极化。在 (5) 中 $Q_j(R)=\alpha p_j(R)^2$ 取双线性。第一行按总荷只有一次项，$j$ 腿去源时由[第三色一次式](../overlap/azimuth.md#结论)恢复普通行，另一项是 $j$ 接 $i$、一臂到源的配法。第二行的常数及纯 $v^2$ 项由 (3) 或逐接合直接读出，注意只要 $u=y=0$，(3) 的余项只剩 $\epsilon^2 L_0$。关于 $y$ 的次数至多二，二次项由[独立窗 (8)](extra.md#同一窗上的全部次数)给出。一次项只可能为
$$
           \mathrm i\sqrt2\epsilon y
                   [2D_{ij,0}(c,v)+W_{ij}(c,v)] .
$$
确实一枚 $j$ 腿去第三色，另一枚去 $v$ 或接 $i$。代入 $D_{ij,0}=A_i Q_j+B_{ij}/4$ 的极化即为 (5)。上述多项式对 $c$ 的恒等式由非负窗极化延至实窗，此时实 $y$ 的锥管符号也仍成立。

现在在聚点内令 $\epsilon\downarrow0$，以任意实窗 $f,l$ 取
$$
        v=\delta F+\mathrm i l,\qquad
        c=f-l,\qquad y=1/(\sqrt2\epsilon),\qquad
                         R=\delta F+\mathrm i f ,
$$
$F$ 为共同正包络。因 $L_0$ 逐聚点有限，它在此处消失。若 $A_i p_j(f)+U_{ij}(l)=0$，用 $\Re(M_2\overline{M_1})\ge0$ 再送 $\delta\downarrow0$，得
$$
                A_i Q_j(f)+W^*_{ij}(f,l)+J^*(l,l)\le0 .
$$
在该仿射面任给 $l$ 可只给 $f$ 添任意 $\ker p_j$ 方向，故 $W^*_{ij}(\cdot,l)$ 正比于 $p_j$。当 $l$ 非负非零时，以 $l$ 自己定比例，结合 (4) 及两窗普通行的一致收敛即得 (1)。对有号 $l$ 线性延拓。

## 终点壳上的费用

按[保留真实终点](../overlap/shell.md#把真实终点留在测度中)的实际测度，只读 $W$，不用 $W^*$。先说明可忽略的差。在任一分离区域上对试窗 $f,l\ge0$，取 $B_{ij}(f,l)$ 的弱星极限 $B(x,y;f,l)$。对任意所需可数窗族可同时取。由 (3) 所用的[非负二次型](extra.md#同一窗上的全部次数)，此极限仍为半正定型。由 (1) 及实际表 $W_{ij}(f,f)\ge0$，
$$
             0\le B(x,y;f,f)
                      \le 4\alpha C(x)\mathcal G(x-y)p_y(f)L(f).
$$
故固定 $L(l)=1$ 且支撑离测量区有正距离时，
$$
          |B(x,y;f,l)|\lesssim
                           \mathcal G(x-y)\sqrt{p_y(f)L(f)} .        \tag{6}
$$
常数在内紧区统一，来自 $C$ 的统一界和 $p_y(l)$ 的上界。此限制可对支撑随 $x,y$ 变动的连续非负测试核使用，只须保持终窗到两个位置的固定间隙。确实先在分离的三个小盒上用正分割一致逼近，误差以常数倍罩窗支付，实际表用正性和 (6)，参考表直接积分。对角抽取的可数族可预先包括所有近似窗、罩窗及它们的和。最后放开 $x,y$ 的间隙时，物理表由[双臂分格](../overlap/limb.md#分格)控制对角，参考和 (6) 由 $\mathcal G$ 的局部可积性控制。这里终点到每个标记仍有每次测试固定的正间隙。

固定非负光滑 $\psi$ 在内盒，$l$ 在另一座有正间隙的盒。按所引终点测度，在第一臂去 $\psi$、第二臂去 $l$ 的表上读第一臂，交换两个终窗后再读第二臂，两项加和除以 $2m$。记 $\mathbb E_r$ 为此未归一积分，$a$ 为所读臂终点的内坐标，$\tau$ 为其实际时间除以 $r^3 b$。则 $\mathbb E_r1\to\int\psi$，一访密度仍为该文 (6) 的第一行，由[单对磁响应 (6)](../blocktilt/rank.md#扣掉直配后的两臂一访)给出。两访的参考密度为
$$
        \frac\alpha4 C(x)\psi(a)
                  \mathcal G(x-y)\mathcal G(y-a)\,dx\,dy\,da .      \tag{7}
$$
按 $x$ 先 $y$ 后。额外误差是以含 $\psi$ 的终点测试窗作 $f$ 的 $-B(x,y;f,l)/16$，由 $W$ 的定义及 (1) 直接换算。

取[终点薄壳 (7)](../overlap/shell.md#终点附近的薄壳)的非负概率密度 $\varphi_s$ 和一列 $s\downarrow0$，$I_s=\int\varphi_s\mathcal G\to\infty$，且 $s^{-3}\int_{|z|\le4s}\mathcal G(z)\,dz\lesssim I_s$。在壳支撑上 $\mathcal G\lesssim I_s$，由径向不增及后式。令
$$
                    Z_s=\frac{\int\varphi_s(x-a)\tau(dx)}
                                      {\alpha I_s}.
$$
用 (6) 对先标半径 $t$、再标半径 $s$ 的项，取
$f(a)=\psi(a)\varphi_t(x-a)\varphi_s(y-a)$。则 $p_y(f)\lesssim I_s L(f)$。所以该次序对 $\mathbb E_r Z_t Z_s$ 的误差上极限至多
$$
     \frac{C}{I_t\sqrt{I_s}}\iint
             \mathcal G(x-y)L(f)\,dxdy
                           \lesssim \frac{C}{\sqrt{I_s}}
                              \quad(0<s\le t).
$$
末步将 $x$ 先积，用 $\|\varphi_t\|_\infty\lesssim t^{-3}$ 和 $|x-y|\le4t$。反序同理至多 $C\sqrt{I_t}/I_s$。特别同壳二次矩有界，固定外壳 $t$ 后内壳趋零两项误差都消失。

因此该文的壳平均完全适用。具体取共同子列，记 $m_t=\lim_r\mathbb E_r Z_t$，则
$$
     m_t\to M=\frac1{4\alpha}\int C(x)\psi(x)\,dx,\qquad
       \lim_{s\downarrow0}\lim_r\mathbb E_r Z_t Z_s=m_t .
$$
后式的主项按 (7) 先积内壳作为近似恒等核，反序为 $O_t(1/I_s)$。选子壳使交叉误差可求和，对前 $n$ 个 $Z_s$ 取平均，先送格距再送 $n$ 到无穷，一次及二次矩均趋于 $M$。Cauchy 给 $M^2\le M\int\psi$，即 (2)。
