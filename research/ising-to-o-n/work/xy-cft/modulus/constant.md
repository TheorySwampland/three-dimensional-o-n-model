# 小半径的有界平均与磁角空间的底层

**条件定理，研究推导待复核。** 在三维自由 XY 于 $\beta_\chi$ 取 [W](../normalization.md)。采用外楔交、[磁一次嵌入](../atlas/causal.md)及[质量方程](../atlas/pencil.md)，置
$$
    d=\Delta-\tfrac12,\quad \nu=1-d,\quad
    \mathfrak a_z=z^2+z B_{\rm a}+C,\qquad
    H=\mathsf M^2/4,\quad Q=R^2 .
$$
$\mathcal D=\operatorname{Dom}\sqrt C$，$u(z)$ 为磁一次的解析向量。把 $u(z)$ 在 $\Im z>0$ 的复线性张成于 $\mathcal D$ 图范数中的闭包记作 $\mathcal D_{\rm m}$。令 $v=Jg$，$g(r)=c_d e^{-r^2}$ 在 $r^{2d-1}dr$ 中归一。以下不需要反向支撑、整锥标准性、角群或热步损耗。

## 结论

令
$$
           N(t)=e^{dt}\|e^{-e^{2t}Q}v\|\qquad(t\ge0).
$$
只要求存在一列区间 $[b_n,b_n+L_n]\subset[0,\infty)$，$L_n\to\infty$，满足
$$
              \sup_n\frac1{L_n}\int_{b_n}^{b_n+L_n} N(t)dt<\infty . \tag{1}
$$
在 (1) 下有一个实向量 $a\in\mathcal D_{\rm m}$，满足
$$
  \boxed{\begin{aligned}
      \mathfrak a_{i\nu}(\xi,a)&=0\qquad(\xi\in\mathcal D),\\
      \langle u(id),a\rangle&=1,\qquad
             C[a]=\nu^2\|a\|^2,\qquad B_{\rm a}[a]=0 .
 \end{aligned}}                                                      \tag{2}
$$
若 $B_{\rm a}(\xi,a)=0$ 对 $\xi\in\mathcal D_{\rm m}$ 成立，便有全阶磁共形。特别以下两个条件中任一个配合 (1) 都足够。
$$
    C[\xi]\ge\nu^2\|\xi\|^2\quad(\xi\in\mathcal D_{\rm m}),\qquad
       \text{或}\qquad
    C[\xi]\le\nu^2\|\xi\|^2\quad(\xi\in\mathcal D_{\rm m}).
                                                                    \tag{3}
$$
无需所选磁角空间约化整个算子笔。若满足 (1) 且不共形，则在同一磁角空间上，$C$ 的 Rayleigh 商一定既有严格小于 $\nu^2$ 的值，又有严格大于 $\nu^2$ 的值。这个结论不从单一对角读数 $B_{\rm a}[a]=0$ 推出整个一次项消失。

[扇区条件](sector.md#越过临界线)略过临界线即可给 (1)。本文不要求先取得那里用的解析图解。与[小半径的精确首项](../weakform/coefficient.md#相反权重)相比，(1) 不预设平均上盖的常数，另用了 (3) 的一侧条件。实际的小半径及角能量两项仍待证。

## 同一温度族的平均

用真实物理伸缩 $S_t$，置 $v_t=e^{dt}S_t v$。在 $R^{2d-1}dR$ 坐标，$v_t(R)=v(e^{-t}R)$，且
$$
        \|e^{-Q}v_t\|=N(t),\qquad
                   \|H v_t\|=e^{-(2-d)t}\|H v\|.
$$
(1) 先排除 $v$ 的零半径分量，否则 $N(t)$ 至少按 $e^{dt}$ 增长。取 $\varphi\in C_c^\infty(0,1)$ 非负，积分一。令
$$
       w_n=\frac1{L_n}\int
              \varphi\left(\frac{t-b_n}{L_n}\right)v_t\,dt .
$$
则 $\|e^{-Q} w_n\|$ 一致有界，$\|H w_n\|\to0$。在每个有界半径段抽取同一子列的弱极限。对固定实数 $s$，$e^{ds}S_s w_n-w_n$ 在每个该段上的范数趋零，因平移后的权与原权逐点相差 $O_s(L_n^{-2})$，两者支撑仍在原区间内。这就使局部弱极限在对数半径上平移不变，故是 $c_d a$，$a$ 为一枚固定角向量。楔实结构保持嵌入和伸缩，故 $a$ 实。以下均在这条子列上读取。

由[同阈值谱序](../atlas/causal.md#三种半径)，对每个 $l>0$，
$$
       \mathbf1_{r\le l}J^*
              =\mathbf1_{r\le l}J^*\mathbf1_{R\le l} .
$$
另一方面 $J^*v_t(r)=g(e^{-t}r)$。故 $J^* w_n$ 在每个 $r\le l$ 上强趋常数 $c_d$，而右侧可先在 $R\le l$ 取局部弱极限。在该段以 $J^*$ 作用于常角向量 $a$ 得常值 $\langle u(id),a\rangle$。为核对，换成对数半径后输入在左侧是 $e^{dx}a$，用[伴随的左侧指数公式](../atlas/causal.md#有方向的嵌入)即得。于是 $\langle u(id),a\rangle=1$。

## 真实零能方程

给任一离零紧半径段上的实光滑截断 $\psi$，由[径向切开式](../copy/harmonic.md#半径截断的基本式)，
$$
          H[\psi w_n]=\Re\langle H w_n,\psi^2 w_n\rangle
                                  +\tfrac14\|(\partial_R\psi) w_n\|^2 .
$$
所以 $\psi w_n$ 在能量图中有界，局部弱极限 $\psi c_d a$ 在能量图中成立。更具体地，右侧上极限给有界性，任一图弱聚点在原空间的值已确定，因此图弱极限唯一。由[闭形式的紧支表达](../modular/pencil.md#结论)得 $a\in\mathcal D$。若 $\eta$ 是支在该开段的能量测试，取 $\psi$ 在其支撑邻域恒一，则
$$
         H(\eta,\psi w_n)=\langle\eta,H w_n\rangle\to0 .
$$
代入局部极限，在 $x=\log R$ 坐标除去 $e^x$ 后常角向量变成 $c_d e^{-\nu x}a$。按[质量方程的局部测试](../atlas/pencil.md#用实际起始向量取得弱等式)，得到 $\mathfrak a_{i\nu}(\xi,a)=0$ 对所有 $\xi\in\mathcal D$。取 $\xi=a$ 后分别取实部与虚部给 (2) 最后两项。

还须说明 $a$ 在较小的 $\mathcal D_{\rm m}$ 中。在 $dx$ 的对数表示中，$v$ 的正半径分量是
$$
               \frac1{\sqrt{2\pi}}\int e^{itx}
                             u(t)\widehat{e^{d\cdot}g(e^\cdot)}(t)dt .
$$
这是 $\mathcal D_{\rm m}$ 中的绝对收敛积分。确实在[实边的图范数](../atlas/pencil.md#实边值和图范数)中 $u(t)$ 是内部向量的图极限，$C[u(t)]\le C_0(1+t^2)$，高斯的 Fourier 变换指数衰减。因而对每个 $n$，将 $w_n$ 乘紧支于离零开段的标量测试并对 $x$ 积分，所得角向量都在 $\mathcal D_{\rm m}$。

这份角积分从局部能量图到 $\mathcal D$ 连续。事实上对对数坐标紧支的 $\psi w_n$ 除去 $e^x$ 后用 Fourier 表示，因
$\sqrt{C[\xi]}\le\sqrt{\mathfrak a_t[\xi]}+|t|\|\xi\|$
由[形式三角界](../modular/pencil.md#频率纤维)得到，乘上光滑标量测试的快降 Fourier 变换后用 Cauchy 即可。故取图弱极限仍在闭子空间 $\mathcal D_{\rm m}$。选一份使极限为 $a$ 的标量测试，给出所需归属。

## 一枚配对的竖直周期

若有 (3) 中任一侧，按 (2) 对应的非负差形式在 $a$ 上取零，故 $C(\xi,a)=\nu^2\langle \xi,a\rangle$ 对任意 $\xi\in\mathcal D_{\rm m}$ 成立。再用 (2) 得 $B_{\rm a}(\xi,a)=0$。若起初给的就是后一式，(2) 也给同一 $C$ 配对。

令 $h(z)=\langle a,u(z)\rangle$。在[虚移方程 (2)](../atlas/pencil.md#结论)取第一槽 $a$，由于 $u(z)\in\mathcal D_{\rm m}$，有
$$
               ((z+i)^2+\nu^2)\big(h(z)-h(z+2i)\big)=0
                                           \qquad(\Im z>0).
$$
故 $h$ 有竖直周期 $2i$，可延为有界整函数，由 (2) 得 $h\equiv1$。在上节的实边 Fourier 表示中代入，得到
$$
            \langle a,v(R)\rangle=g(R),\qquad
            \langle a,w_n(R)\rangle
                    =\frac1{L_n}\int
              \varphi\left(\frac{t-b_n}{L_n}\right)g(e^{-t}R)\,dt .
$$
后者局部强趋 $c_d$，而由定义也局部弱趋 $c_d\|a\|^2$。故 $\|a\|=1$，由 (2) 有 $\|u(id)\|=1$。用[解析嵌入的内点取等](../atlas/lower.md#达到下极限)和[内外一次谱序](../atlas/causal.md#质量差与零半径)，得到全阶磁共形。
