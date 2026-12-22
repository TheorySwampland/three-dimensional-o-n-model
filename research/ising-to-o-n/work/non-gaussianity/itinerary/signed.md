# 有号纵场的实际路径也没有瞬时偏移

**研究推导，待复核。** 取 $N\ge3$、W、[可积纪录](../longitudinal/variance.md)上的牛顿平台和固定实光滑紧支 $f$，只要求 $p=G*f>0$ 在全空间。物理场为 $t X_f$，用[有号换端](../longitudinal/signed.md)的单位和取限次序。$X,Y,Z$ 是三个正交实轴，含 $\sqrt2$。写 $s,I_s$ 为定标时间及停留位置，$T$ 为全程定标时长，记
$$
     L_{a,b}(w)=\int_a^b w(I_r)\,dr,\quad
     U_s(w)=L_{0,s}(w),\quad V_s(w)=L_{s,T}(w),\quad L(w)=L_{0,T}(w).
$$
下文的 $\simeq$ 均指绝对误差先取热力学、格距上极限，再送 $t\to\infty$ 为零。无需在格距极限以前有统一误差率。

## 只用一份软势的预测平方

给 $Z$ 轴施加[单轴删圈](../twoplane/tilt.md#历史的正核)，势为 $w_R(i)=w(i/R)/m_R$，其中 $w$ 光滑非负紧支。记删后物理平均连同删量的期望为 $\mathcal E_w$，删后仍带原纵场。令
$$
        h_w=f+\alpha w p,\qquad
        H_Z=t^{-1}D_{XZ}(w)-\alpha Z_{wp},\quad
        D_{XZ}(w)=\sum_i w_R(i)X_i Z_i,\quad
        F_w(g,h)=\int e^{-L(w)}d\mu_{gh}^t .
$$
则
$$
                 \boxed{\quad \mathcal E_w H_Z^2\simeq0 .\quad}     \tag{1}
$$
这里专取预测窗等于后段软势。事实上有限图直接有
$$
 \begin{aligned}
   \mathcal E_w H_Z^2
      &= F_w(h_w,h_w)-F_0(f,f)-2\alpha F_0(wp,f)
                              +\int L(w)d\mu^t_{ff}+\mathcal R_t ,\\
    0&\le \mathcal R_t\le
                       t^{-2}\langle D_{YZ}(w)^2\rangle_{1,t}.
 \end{aligned}                                                       \tag{2}
$$
所有有号端仅按端点权线性读，余图一直带相同的实纵场。展开平方，两枚 $Z$ 标签之间的路付势，两端都是普通磁端时得 $\alpha^2 F_w(wp,wp)$。交叉项用
$\int w(I_s)e^{-U_s(w)}ds=1-e^{-L(w)}$。
两根 $X$ 分别接纵源时用
$$
       \int_{s<r} w(I_s) w(I_r)e^{-L_{s,r}(w)}\,ds\,dr
                                            =L(w)-1+e^{-L(w)} .
$$
两根各有编号，只有一份这个次序。二者互连的闭圈留 $t^{-2}$，放开其 $Z$ 路的衰减后可把这条 $X$ 路染成 $Y$，给 (2) 余项。切口单位及同点情形见[一对纵横切口](../longitudinal/both.md#一对纵横切口)。

由[有号负轴方程 (4)](../longitudinal/resolvent.md#原图上的定量估计)，$F_w(h_w,h_w)\simeq G(h_w,f)$，首端可有号。另有 $F_0(g,h)\simeq G(g,h)$，
$\int L(w)d\mu^t_{ff}\simeq\alpha\int w p^2$，这两个读数在横向磁链中不随固定纵场改变，闭圈的上界同理。代回得 (1)。此处只用一阶时钟及指定终窗的负轴公式，不用实际轨迹的识别。

## 任意硬前势和一个正的新终窗

给 $Y$ 轴另施加任意非负格点势 $v$，可随图及场改变，记
$$
             W_s(v)=\exp\{-v T_{<s}\},
$$
$T_{<s}$ 是原单位的前段停留表。对固定非负光滑紧支 $g,\phi$，有
$$
 \boxed{\quad
   \int d\mu^t_{gf}\int_0^T W_s(v)\phi(I_s)\,ds
     \ \simeq\
   \int d\mu^t_{g h_w}\int_0^T W_s(v)\phi(I_s)e^{-V_s(w)}\,ds .
          \quad}                                                    \tag{3}
$$
误差对 $v$ 一致。先给 $Z$ 删圈，再给 $Y$ 删圈。后一轴的正核在有其它轴势时不变，因为其余轴的高斯行列式不参与该轴的配分比，或用[未动的其它分量](../twoplane/tilt.md#横向分量逐点不动)直接条件化。因此 $X,Z$ 的联合边缘仍为第一步以后所得，(1) 继续成立。在这份两轴平均下，$Y_g D_{YZ}(\phi)$ 的二阶矩至多为无势时的相同读数，横向配对各项非负，逐路径只多两种不超过一的衰减。横向磁链给统一上界。故与 $H_Z$ 的乘积均值趋零。

其中 $D_{XZ}$ 的 $X$ 腿接纵源，$Y$ 一直用到 $\phi$ 的切口，$Z$ 从该处到 $w$ 的切口。于是
$$
 \begin{aligned}
   &\int d\mu^t_{gf}\int_0^T W_s(v)\phi(I_s)
                   \left(\int_s^T w(I_r)e^{-L_{s,r}(w)}dr\right)ds\\
   &\qquad \simeq
        \alpha\int d\mu^t_{g,wp}\int_0^T W_s(v)\phi(I_s)e^{-V_s(w)}ds .
 \end{aligned}
$$
内括号恰为 $1-e^{-V_s(w)}$，移项即得 (3)。无穷前势在每张图取单调极限，整份纵场不变，有号端可用固定非负包络控制。

给定实际所需的普通终窗 $h\ge0$，选 $w$ 使 $h_w\ge h$ 且 $h_w\ge0$。因为 $p$ 在任一固定紧集上有正下界，在 $f,h$ 的支撑上取充分大的常数平台，再向外截断即可。取另一非负光滑紧支窗 $\psi$，将 (3) 分别用于 $w$ 和 $w+\epsilon\psi$。两份左侧完全相同，从右侧作一次差商，得
$$
 \boxed{\begin{aligned}
       &\int d\mu^t_{g h_w}\int_0^T
             W_s(v)\phi(I_s)e^{-V_s(w)} V_s(\psi)\,ds\\
       &\qquad\simeq
          \alpha\int d\mu^t_{g,p\psi}\int_0^T
             W_s(v)\phi(I_s)e^{-V_s(w)}\,ds .
 \end{aligned}}                                                      \tag{4}
$$
先固定 $\epsilon>0$ 取上述全部极限，再令 $\epsilon\downarrow0$。余项由
$C\epsilon$ 乘至多三次的紧区时间矩控制，统一于 $v$，用[有号场下的局部高矩](../longitudinal/signed.md#指定圈与主路的绝对矩)。式 (4) 两边的桥均非负，已经消去了端窗 $f$ 的变号。

## 在正桥上排除提前碰盒

设 $B$ 是有内部的固定闭直角长方体，$u\ge0$ 光滑，盒内严格正，盒外零。$J_s(B)$ 表 $s$ 以前真实格步命中 $B_R$，$E$ 是离盒有正距的紧集。则对任意 $g,h\ge0$ 如上，
$$
 \boxed{\quad
    \lim_{\lambda\to\infty}\limsup_{t\to\infty}\limsup_R
       \int d\mu^t_{gh}\int_0^T
                  \mathbf1_E(I_s)J_s(B)e^{-\lambda U_s(u)}\,ds=0 .
        \quad}                                                      \tag{5}
$$
后段同样成立。这里及下文 $\limsup_R$ 已含热力学上极限。

具体在 (4) 中取两前势之差使 $W_s$ 变成 $J_s(B)e^{-\lambda U_s(u)}$。对充分小的固定 $\delta$，用[小盒对 (3)](../steep/split.md#切口以前的实走集合)中的有限窗 $\phi_j,\psi_j$，使 $\sum_j\phi_j(x)\psi_j(y)$ 覆盖 $x\in E,\ |x-y|\le\delta$，两族重叠数有界，且各窗直径 $O(\delta)$、均与 $B$ 有共同正距。右边的 $e^{-V_s(w)}$ 可以放大为一。由[正势纵场](../longitudinal/positive.md#横向矩阵的抽取)，每个固定 $g,p\psi_j$ 桥均有全程硬命中低尾、切口后占用律和可见轨迹连续性。确切地，硬命中低尾由[整桥硬命中 (2)–(4)](../polar/range.md#大场下的下界)的同一论证给出，其中固定纵场的预测只用实指数及纵横高斯独立。

按上述低尾，可先略去已命中而全程 $u$ 时间小于 $\epsilon$ 的部分，费用最后随 $\epsilon\downarrow0$ 趋零。其余若 $U_s(u)<\epsilon/2$，则 $V_s(u)\ge\epsilon/2$。因此在 $\lambda\to\infty$ 后，(4) 右侧至多付参考桥切口后必须再到 $B$ 的质量。在切口位置 $x$，后侧从 $x$ 到 $p\psi_j$ 且再到 $B$ 的质量至多 $\sup_{z\in B}G*(p\psi_j)(z)=O(\delta^3)$。首侧给 $\alpha(G*g)(x)$，故求和的费用仍是 $O(\delta^3)$。固定 $\delta$ 后才送各极限，窗数可依赖 $\delta$。

于是把 (5) 左侧的桥换成 $g,h_w$、另乘
$$
              e^{-V_s(w)}
                   \int_s^T\mathbf1_{\{|I_r-I_s|\le\delta\}}dr
$$
后，上极限是 $O(\delta^3)$。由[近处的正时间](../steep/split.md#近处的正时间)的同一对角论证，这迫使不乘这项的极限为零。具体若存在非零的加权切口聚点，其时空边缘由无权可见轨迹的时间控制，故位于 $s<T$，可见轨迹为任取 $1/3<\theta<1/2$ 的 Hölder 连续曲线。对正质量子集可同时要求 $T-s$ 有正下界、Hölder 常数和 $V_s(w)$ 有有限上界。近处时间用连续下包络传到极限，至少给 $c\delta^{1/\theta}$，与上界矛盾。所乘的软势因子在这个子集有严格正下界。最后用 $h\le h_w$ 即得 (5)。

## 全程一致紧性

有号纵场的可见轨迹与两侧占用联合律由[正势纵场](../longitudinal/positive.md)给出。此时 (5) 及其反读版本就是[一致轨迹](../steep/path.md#时间和空间的联合闭集)的两份输入。故在任一实走图聚点，几乎所有切口的两侧实走闭像分别包含于对应可见段的闭像。两段交集不碰任何有理坐标平面的论证只用切口两侧参考占用律，它适用于任意端窗，给定切点时两臂分别按 $g,h$ 加权。[排除纤维偏移](../steep/path.md#排除每根纤维的偏移)于是原样给出
$$
    \lim_{\eta\downarrow0}\limsup_{t\to\infty}\limsup_R
          \mu^t_{gh}\{\sup_{|s-r|\le\eta}|X_R(s)-X_R(r)|>b\}=0
                             \qquad (b>0).
$$
至此只用可见轨迹及其两段占用律，没有预设整条连续曲线的布朗顺序。
