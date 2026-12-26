# 有界光面切口等于外楔构造

**研究推导，待复核。** 三维自由 XY，$\beta_\chi$，任一[方差单位磁场聚点](../normalization.md)。不需要 W。用[真实近光图的约化](reduction.md)、[局部条件信息上盖](../selection/chart.md#三种试验)及[外楔交的光面群](../action/horizon.md#结论)。下面只需有界折线的四切分，不必先恢复[非平行基线的测度](tomography.md)。

## 结论

记 $\mathcal N$ 为[紧内双锥的楔交组成的网](../pulserow/join.md#时空中的同一代数)。用 $u=x+t,v=x-t$，即将[外楔光面群](../action/horizon.md)的 $v$ 变号。写
$$
 W_h=\left\{u>0,\quad
               v>\sup_z\left(h(z)-\frac{(y-z)^2}{u}\right)\right\},
 \qquad \mathcal B_h=\mathcal N(W_h).
$$
$\mathcal A_h=U_h(1)M(W_0)U_h(-1)$ 为所引光面群的代数，$U_h(s)=e^{-isP_h}$，对连续有界函数用[共同测度](../action/moment.md#无穷远不留权)延拓。则
$$
 \boxed{\qquad
      \mathcal B_h=\mathcal A_h,\qquad
      \Delta_{\mathcal B_h}^{-it/(2\pi)}=U_h(1-e^{-t})V_0(t)
                    \quad (h\text{ 有界连续}).\qquad}                \tag{1}
$$
对一致连续的有界函数，任一[两层试验](envelope.md#两份实空间)先取两次极限再穷竭后，其实图在磁空间上严格约化，读到的恰是 (1) 的模群。尤其[未经平均的响应](tomography.md#结论)在零基线上给出的正算子值测度各值彼此交换。这里的交换没有声称该测度取投影值。

## 在同一张类空平面上取并

若 $h=\min_{j\le k}\ell_j$ 是有限多条仿射线的最小值，$\ell_j(y)=a_j+b_jy$，则
$$
                     \mathcal B_h=\bigvee_j M(W_{\ell_j}).          \tag{2}
$$
右边包含于左边由区域包含及楔上 $\mathcal N=M$ 即得。反向固定紧含于 $W_h$ 的任一闭双锥 $K$。取常数 $C$ 使 $v_*+C$ 在 $K$ 上严格为正。用类空平面
$$
                         \Sigma_\delta=\{u=\delta(v+C)\},
                                      \qquad \delta>0
$$
且使 $\delta$ 充分小，令 $K$ 完全在该面的未来。其在该面上的闭因果影子紧，任一点 $(u,v,y)$ 对某个 $(u_*,v_*,y_*)\in K$ 满足
$$
 0<u\le u_*,\qquad v\ge v_*,\qquad
                   (y-y_*)^2\le (u_*-u)(v-v_*).
$$
由 $K$ 的严格余量，存在 $m>0$ 一致使
$$
                  v\ge v_*+(y-y_*)^2/u_*\ge h(y)+m.
$$
故影子全部在 $\bigcup_j W_{\ell_j}$ 内。事实上在 $v$ 充分大时，由 $|y|\le C_K(1+\sqrt{|v|})$ 及 $u\le\max_K u_*$，有 $v>\ell_j(y)+b_j^2u/4$ 对全部 $j$ 成立。在其余部分取 $\delta$ 充分小，$b_j^2u/4<m$，使用达到 $h(y)$ 的一条线即可。

置 $P_j=\Sigma_\delta\cap W_{\ell_j}$，$P=\bigcup_j P_j$。影子严格在 $P$ 内，故 $K\subset\operatorname{dev}_{\Sigma_\delta}P$。由[平面开覆盖与发展 (3)、(7)](../pulserow/join.md#时空中的同一代数)，
$$
    \widehat M(K)\subset\mathcal N(\operatorname{dev}_{\Sigma_\delta} P)
       =\bigvee_j\mathcal N(\operatorname{dev}_{\Sigma_\delta}P_j)
       \subset\bigvee_j M(W_{\ell_j}).
$$
最后一个包含也可逐只紧内盘验证，盘的闭发展仍在同一楔中。取全部 $K$ 即得 (2)。同一论证适用于有限个 Lipschitz 函数的最小值，只须用
$\sup_z(f(z)-(z-y)^2/u)\le f(y)+\operatorname{Lip}(f)^2u/4$。

任意有限连续折线 $h$ 可写成 $\max_i\min_j\ell_{ij}$。事实上可写成两份凸折线之差，再分别取仿射线的最大值。因此 (2) 和[外楔群的交并公式](../action/horizon.md#取交与取并)给
$$
      \boxed{\qquad \mathcal B_h\subset
             \bigcap_i\bigvee_j M(W_{\ell_{ij}})=\mathcal A_h .
                        \qquad}                                     \tag{3}
$$
这里允许无界折线。没有将多张楔的交直接认成其几何内部生成的代数。

## 模形式差的四项式

先令 $h$ 是两端取同一常数的有界有限折线。以 $k_0,k_{\mathcal A_h},k_{\mathcal B_h}$ 记相应的 $-(2\pi)^{-1}\log\Delta$ 形式，$p=P_1$。因 $\mathcal B_h$ 是[两个实包络的共同值](reduction.md#结论)所对应的代数，按[每个聚点的谱序](envelope.md#每个聚点上的谱序)及[光面群 (2)](../action/horizon.md#结论)，
$$
      k_0-k_{\mathcal B_h}=p A_h,\qquad
      k_0-k_{\mathcal A_h}=P_h,\qquad
      d(h):=k_{\mathcal A_h}-k_{\mathcal B_h}=p A_h-P_h .
$$
$A_h$ 仅在此处指该实包络给出的有界横向算子。取平移和推进光滑向量读等式，再将差延拓到 $\operatorname{Dom}\sqrt p$。由 (3) 和图预解式的单调性得
$$
    0\le d(h)\le (\sup h-\inf h)p,\qquad d(h+c)=d(h)
                            \quad(c\text{ 常数}).                    \tag{4}
$$
确实两项 $p A_h,P_h$ 都在 $(\inf h)p$ 和 $(\sup h)p$ 之间，对加常数都增加 $cp$。两项均随一致范数连续，按 $p$ 权的形式读取。

若 $f,g$ 为同类非负折线，支撑有正距，且至少一项紧支，则
$$
          d(h+f)+d(h+g)=d(h)+d(h+f+g).                               \tag{5}
$$
展开后，$P$ 项由外楔的群线性相消。对其余项，按[共同方向](../selection/chart.md#矩形和共同方向)选一份两层试验，使这四份真实切分在每个固定正整数外框的条件信息趋零。用[四模形式比较](../modular/chart.md#磁压缩上的标量恒等式)。这里该比较所用的公共内、外双锥分别取在全部剖面上、下界以外，局部实现由[整圆盘单位速度](../cofinal/speed.md#磁双锥的强实现)逐个固定 $N$ 取得。外楔上盖、局部循环稠密性和递增外框比较都在同一源场进行，按[变换格距](envelope.md#格距变化的酉)把不同的物理格距极限撤回。所引证明中原先用于选列的 W 和压强均值由本段的共同方向取代。最后用[实图约化 (2)](reduction.md#结论)认出 $k_{\mathcal B}$，得 (5)。不同四项式允许使用不同的试验，因为两边已完全由同一磁场决定。

取同类任意两折线 $r,s$。以 $h=r\wedge s$ 为背景，加上
$$
              f=(r-s-\epsilon)_+,\qquad
              g=(s-r-\epsilon)_+ .
$$
两者有正支撑间距，且至少一项紧支。令 $\epsilon\downarrow0$，由 (5) 和一致连续性，
$$
              d(r)+d(s)=d(r\vee s)+d(r\wedge s).                      \tag{6}
$$

## 每一步把振幅减半

对 $h$ 令 $a=\sup h+\inf h$，$h'=h\wedge(a-h)$。由 (4)、(6)，
$$
       d(h)+d(-h)
        =d(h)+d(a-h)=d(h')+d(a-h')=d(h')+d(-h').
$$
而 $\inf h\le h'\le a/2$，所以振幅至多为原先的一半。迭代后按 (4) 两项之和必为零。每一项均非负，故 $d(h)=0$。

对 (3) 中的包含，两张图预解式之差非负。在光滑向量上的积分等于 $2\pi d(h)$，见[模读数与虚幂](../equality/compression.md#压缩的模读数与虚幂)。故由连续性和稠密性各正参数的差都为零。于是两代数有相同模群，且 $\mathcal B_h$ 在 $\mathcal A_h$ 的模群下不变。保真空条件期望在真空向量上作用为向 $\overline{\mathcal B_h\Omega}$ 的正交投影。因 $\mathcal B_h$ 已循环，且 $\Omega$ 分离 $\mathcal A_h$，两代数相等。这证明 (1) 对两端取同一常数的有限折线成立。

## 其余有界连续函数

对紧支连续改变常数的函数，先用同类折线一致逼近，上下各平移其误差。$\mathcal A$ 和 $\mathcal B$ 对加常数均由同一强连续平移共轭，按包含即得 (1)。

对一般有界连续 $h$，取常数 $M>\sup h$ 和连续紧支窗 $0\le w_n\uparrow1$，在 $[-n,n]$ 上恒一。则 $h_n=M-w_n(M-h)\downarrow h$，在任一紧段上最终相等。由平方惩罚及一致有界，$W_h$ 的每只紧内闭双锥最终都在 $W_{h_n}$ 内。故
$$
          \mathcal B_h=\bigvee_n \mathcal B_{h_n}
                          =\bigvee_n\mathcal A_{h_n}=\mathcal A_h .
$$
最后一项用[共同测度](../action/moment.md#无穷远不留权)，$U_{h_n}(1)$ 和伴随分别强收敛到 $U_h(1)$ 和伴随，各代数递增且包含于 $\mathcal A_h$。模群公式由保真空共轭直接得到。

因此在 $p>0$ 的共同谱中，$p^{-1}P_h$ 就是[未平均的测度](tomography.md#结论)在 $h$ 上的积分，先看连续紧支函数即可。唯一性给正算子值测度在所有 Borel 集上的识别。证毕。
